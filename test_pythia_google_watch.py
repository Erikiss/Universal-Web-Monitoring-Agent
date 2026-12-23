"""Offline behavioral regressions: no network, SMTP delivery, or real secrets."""
import copy
import io
import json
import os
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import Mock, patch

import requests

import pythia_google_watch as p

NOW = datetime(2026, 10, 17, 12, tzinfo=timezone.utc)
QUERY = {"q": "pythia", "tbs": "qdr:d"}


def hit(url="https://example.org/paper", title="Probing Pythia-1.4B", snippet="New research"):
    return {"url": url, "title": title, "snippet": snippet, "google_date": "1 hour ago"}


def response(items=None, next_start=None, **extra):
    data = {"search_metadata": {"status": "Success"},
            "search_parameters": {"engine": "google", **QUERY},
            "organic_results": [{"link": x["url"], "title": x["title"], "snippet": x["snippet"]}
                                for x in (items if items is not None else [hit()])],
            "search_information": {"total_results": 1}}
    if next_start is not None:
        data["serpapi_pagination"] = {"next": f"https://serpapi.com/search.json?start={next_start}"}
    data.update(extra)
    return data


def client_for(*pages, max_pages=10):
    client = p.GoogleSearch("fake-test-key", max_pages=max_pages)
    client.request = Mock(side_effect=pages)
    return client


def static_client(items):
    """Client stub: every search ends after one page holding these items."""
    client = Mock(remaining=20, daily_pages=10, used=3, budget=30)
    client.pages.side_effect = lambda query, start=0: iter([(items, None)])
    return client


class FakeGoogle:
    """In-memory result lists behind the real client: ten rows per page."""
    def __init__(self, web=(), model=()):
        self.web, self.model = list(web), list(model)
        self.calls, self.fail = [], {}
        self.headers = {}

    def get(self, url, params, timeout):
        daily, focused = params["tbs"] == "qdr:d", params["q"] == p.FOCUSED_QUERY
        name = "daily" if daily else "model" if focused else "web"
        start = params["start"]
        self.calls.append((name, start, params["tbs"]))
        failure = self.fail.get((name, start)) or self.fail.get(name)
        if isinstance(failure, int):
            return Mock(status_code=failure)
        rows = self.model if focused else self.web
        page = rows[start:start + 10]
        data = response(page, start + 10 if start + 10 < len(rows) else None,
                        search_parameters={"engine": "google", "q": params["q"], "tbs": params["tbs"]})
        if not page:
            data["search_information"] = {"total_results": 0}
        if failure == "bad":
            data["organic_results"][0]["link"] = "javascript:alert(1)"
        return Mock(status_code=200, json=lambda: data)

    def starts(self, name):
        return [start for stream, start, _ in self.calls if stream == name]


def hits(prefix, number):
    return [hit(f"https://example.org/{prefix}-{n}") for n in range(number)]


def run(google, state, now, budget=30, max_pages=10):
    google.calls = []
    client = p.GoogleSearch("fake-test-key", max_pages, google, budget)
    return p.collect(client, state, now)


class RelevanceTests(unittest.TestCase):
    def test_model_identity_and_sizes(self):
        for text in ("EleutherAI Pythia", "Pythia-1.4B", "pythia_70m_deduped", "Pythia 12B",
                     "Pythia and GPT-NeoX", "Pythia: A Suite for Analyzing Large Language Models",
                     "Pythia Sprachmodelle", "Pythia mechanistic interpretability"):
            with self.subTest(text=text):
                self.assertEqual(p.classify(hit(title=text))[0], "match")

    def test_physics_is_not_positive_just_because_ml_is_mentioned(self):
        for text in ("PYTHIA 8 particle physics with neural networks", "LLMs improve Pythia event generator",
                     "Pythia CERN machine learning", "Pythia prefetcher reinforcement learning",
                     "Pythia crypto AI oracle", "Pythia robotics language models", "Pythia-8 LLM interface"):
            with self.subTest(text=text):
                self.assertEqual(p.classify(hit(title=text))[0], "excluded")

    def test_explicit_model_evidence_survives_a_physics_application(self):
        self.assertEqual(p.classify(hit(title="EleutherAI Pythia-1B for particle physics"))[0], "match")

    def test_generic_ai_and_unrelated_llm_not_enough(self):
        for text in ("Pythia new AI tool", "Pythia oracle", "New LLM research", "Pythia8.3"):
            self.assertNotEqual(p.classify(hit(title=text))[0], "match")

    def test_query_terms_do_not_turn_ambiguous_result_into_match(self):
        row = hit(title="Pythia", snippet="A new product")
        row["search"] = p.FOCUSED_QUERY
        self.assertEqual(p.classify(row)[0], "unclear")

    def test_model_card_url_is_evidence(self):
        self.assertEqual(p.classify(hit(url="https://huggingface.co/EleutherAI/pythia-410m", title="Model card"))[0], "match")


class SearchTests(unittest.TestCase):
    def test_all_pages_are_consumed(self):
        client = client_for(response(next_start=10), response([hit("https://example.org/second")]))
        pages = list(client.pages(QUERY))
        self.assertEqual([next_start for _, next_start in pages], [10, None])
        self.assertEqual(client.request.call_args.args[1], 10)

    def test_page_is_retained_when_the_next_offset_is_unusable(self):
        iterator = client_for(response(next_start="x")).pages(QUERY)
        items, next_start = next(iterator)
        self.assertEqual((len(items), next_start), (1, None))
        with self.assertRaises(p.SearchFailure):
            next(iterator)

    def test_repeated_page_is_an_error(self):
        iterator = client_for(response(next_start=10), response(next_start=20)).pages(QUERY)
        next(iterator)
        with self.assertRaises(p.SearchFailure):
            next(iterator)

    def test_backward_pagination_is_an_error(self):
        with self.assertRaises(p.SearchFailure):
            list(client_for(response(next_start=0)).pages(QUERY))

    def test_confirmed_empty_is_a_success(self):
        data = response([], search_information={"organic_results_state": "Fully empty", "total_results": 0},
                        error="Google hasn't returned any results for this query.")
        del data["organic_results"]
        self.assertEqual(list(client_for(data).pages(QUERY)), [([], None)])

    def test_malformed_error_or_ignored_time_filter_is_not_no_hits(self):
        samples = [response([], search_information={}), response(error="quota exhausted"),
                   response(search_metadata={"status": "Processing"}),
                   response(search_parameters={"engine": "google", "q": "pythia"}),
                   response([hit(url="javascript:alert(1)")])]
        for data in samples:
            with self.subTest(data=data), self.assertRaises(p.SearchFailure):
                list(client_for(data).pages(QUERY))

    def test_provider_error_cannot_leak_key(self):
        session = Mock()
        session.get.return_value.status_code = 403
        session.get.return_value.text = "Secret fake-test-key"
        client = p.GoogleSearch("fake-test-key", session=session)
        with self.assertRaises(p.SearchFailure) as error:
            client.request(QUERY, 0)
        self.assertNotIn("fake-test-key", str(error.exception))

    @patch.object(p.time, "sleep")
    def test_network_retries_are_bounded_and_sanitized(self, sleep):
        session = Mock()
        session.get.side_effect = requests.ConnectionError("https://host?api_key=fake-test-key")
        client = p.GoogleSearch("fake-test-key", session=session)
        with self.assertRaises(p.SearchFailure) as error:
            client.request(QUERY, 0)
        self.assertEqual(session.get.call_count, 3)
        self.assertNotIn("fake-test-key", str(error.exception))

    def test_requests_stop_before_actions_timeout(self):
        session = Mock()
        client = p.GoogleSearch("fake-test-key", session=session)
        client.deadline = 0
        with self.assertRaises(p.SearchFailure):
            client.request(QUERY, 0)
        session.get.assert_not_called()


class CatchupTests(unittest.TestCase):
    def setUp(self):
        self.state = p.new_state(NOW - timedelta(days=30))
        self.state["last_success_at"] = p.stamp(NOW - timedelta(days=3))

    def test_reported_deadlock_resumes_and_terminates(self):
        # Reported failure: all three searches exceed ten pages on every run.
        google, state, starts = FakeGoogle(hits("web", 250), hits("model", 180)), self.state, []
        for day in range(4):
            state, report = run(google, state, NOW + timedelta(days=day))
            starts.append(google.starts("web"))
            self.assertLessEqual(len(google.calls), 30)
            state = p.validate_state(json.loads(json.dumps(state)))
            if day == 0:
                self.assertEqual(state["last_success_at"], self.state["last_success_at"])
                self.assertEqual(len(report["errors"]), 3)
        self.assertEqual(starts[0][0], 0)
        self.assertEqual(starts[1][0], starts[0][-1])  # one page overlap, not zero
        self.assertEqual(len(state["pending"]), 430)
        self.assertGreaterEqual(p.parse_time(state["last_success_at"]), NOW)

    def test_window_keeps_its_lower_bound_while_a_pass_is_open(self):
        google, state = FakeGoogle(hits("web", 400), hits("model", 5)), self.state
        windows = []
        for day in range(2):
            state, _ = run(google, state, NOW + timedelta(days=day))
            windows.append({tbs for name, _, tbs in google.calls if name == "web"})
        self.assertEqual(windows, [{"qdr:d5"}, {"qdr:d6"}])

    def test_completion_claims_only_the_start_of_the_pass(self):
        google = FakeGoogle(hits("web", 150), [])
        first, _ = run(google, self.state, NOW, budget=15)
        self.assertGreater(first["catchup"]["web"]["pass"]["next_start"], 0)
        # Budget: 5 daily, 1 model, 2 left for the new pass after finishing web.
        first["catchup"]["web"]["pass"]["next_start"] = 90
        later = NOW + timedelta(days=1)
        state, report = run(google, first, later, budget=15)
        self.assertEqual(state["catchup"]["web"]["covered_until"], p.stamp(NOW))
        self.assertEqual(state["last_success_at"], p.stamp(NOW))
        self.assertEqual(state["catchup"]["web"]["pass"]["started_at"], p.stamp(later))
        self.assertTrue(report["errors"])  # still visibly behind
        self.assertIn(("web", 0, "qdr:d3"), google.calls)

    def test_leftover_budget_brings_a_finished_backlog_up_to_date(self):
        google = FakeGoogle(hits("web", 120), hits("model", 5))
        state, _ = run(google, self.state, NOW, budget=18)
        google.web = hits("web", 12) + hits("later", 3) + hits("web", 60)[12:]
        self.assertGreater(state["catchup"]["web"]["pass"]["next_start"], 50)
        state["catchup"]["web"]["pass"]["next_start"] = 60
        later = NOW + timedelta(days=1)
        state, report = run(google, state, later)
        self.assertEqual(report["errors"], [])
        self.assertEqual(state["last_success_at"], p.stamp(later))
        self.assertIn("https://example.org/later-0", state["pending"])

    def test_new_results_above_the_cursor_do_not_hide_older_ones(self):
        google = FakeGoogle(hits("web", 200), [])
        state, _ = run(google, self.state, NOW)
        google.web = hits("fresh", 7) + google.web
        for day in range(1, 4):
            state, _ = run(google, state, NOW + timedelta(days=day))
        self.assertEqual(len(state["pending"]), 207)

    def test_streams_finish_independently(self):
        google = FakeGoogle(hits("web", 400), hits("model", 25))
        state, report = run(google, self.state, NOW)
        self.assertEqual(state["catchup"]["model"], {"covered_until": p.stamp(NOW), "pass": None})
        self.assertEqual(state["last_success_at"], self.state["last_success_at"])
        self.assertEqual(len(google.starts("web")), 17)  # inherits the unused share
        self.assertIn("nächste Position 170", p.render_report(report))

    def test_retries_consume_the_hard_budget(self):
        google = FakeGoogle(hits("web", 400), hits("model", 400))
        google.fail = {"web": 503}
        with patch.object(p.time, "sleep"):
            run(google, self.state, NOW, budget=9)
        self.assertEqual(len(google.calls), 9)

    def test_smallest_budget_still_makes_progress_on_both_streams(self):
        google, state = FakeGoogle(hits("web", 35), hits("model", 35)), self.state
        for hour in range(12):
            state, report = run(google, state, NOW + timedelta(hours=hour), budget=3)
            self.assertLessEqual(len(google.calls), 3)
            self.assertTrue(report["errors"])
        self.assertEqual(len(state["pending"]), 70)
        self.assertGreater(p.parse_time(state["last_success_at"]), NOW - timedelta(days=1))

    def test_quota_error_keeps_the_position(self):
        google = FakeGoogle(hits("web", 400), hits("model", 400))
        state, _ = run(google, self.state, NOW)
        google.fail = {"daily": 429, "web": 429, "model": 429}
        for day in range(1, 6):
            after, report = run(google, state, NOW + timedelta(days=day))
            self.assertEqual(after["catchup"]["web"]["pass"]["next_start"],
                             state["catchup"]["web"]["pass"]["next_start"])
            self.assertEqual(len(report["errors"]), 3)
            state = after
        self.assertIn("HTTP 429", report["errors"][0])
        self.assertEqual(state["last_success_at"], self.state["last_success_at"])

    def test_vanished_position_is_not_reported_as_completion(self):
        google = FakeGoogle(hits("web", 300), [])
        state, _ = run(google, self.state, NOW)
        google.web = hits("web", 9)
        state, report = run(google, state, NOW + timedelta(days=1))
        self.assertEqual(state["last_success_at"], self.state["last_success_at"])
        self.assertIn("keine Treffer mehr", " ".join(report["errors"]))
        self.assertEqual(state["catchup"]["web"]["pass"]["next_start"], 0)
        state, report = run(google, state, NOW + timedelta(days=2))
        self.assertEqual(report["errors"], [])

    def test_malformed_page_is_never_skipped_and_restarts_after_three_runs(self):
        google, state = FakeGoogle(hits("web", 60), []), self.state
        google.fail = {("web", 30): "bad"}
        positions = []
        for day in range(4):
            state, report = run(google, state, NOW + timedelta(days=day))
            positions.append(state["catchup"]["web"]["pass"]["next_start"])
            self.assertTrue(report["errors"])
        self.assertEqual(positions, [30, 30, 30, 0])
        google.fail = {}
        state, report = run(google, state, NOW + timedelta(days=5))
        self.assertEqual(report["errors"], [])

    def test_truncated_daily_search_is_only_a_note_when_catchup_is_complete(self):
        google = FakeGoogle(hits("web", 40), [])
        state, report = run(google, self.state, NOW, max_pages=2)
        self.assertEqual(report["errors"], [])
        self.assertEqual(state["last_success_at"], p.stamp(NOW))
        self.assertIn("Seitenlimit erreicht", p.render_report(report))

    def test_failed_daily_search_is_always_an_error(self):
        google = FakeGoogle(hits("web", 5), [])
        google.fail = {"daily": 403}
        _, report = run(google, self.state, NOW)
        self.assertIn("HTTP 403", report["errors"][0])

    def test_known_hits_are_not_queued_again_when_resuming(self):
        google = FakeGoogle(hits("web", 250), [])
        state, first = run(google, self.state, NOW)
        state["delivered"], state["pending"] = state["pending"], {}
        delivered = set(state["delivered"])
        state, second = run(google, state, NOW + timedelta(days=1))
        self.assertFalse(delivered & set(state["pending"]))
        self.assertEqual(first["new_count"] + second["new_count"], 250)

    def test_saved_position_survives_delivery(self):
        google = FakeGoogle(hits("web", 400), [])
        state, _ = run(google, self.state, NOW)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "state.json"
            p.save_json(path, state)
            self.assertEqual(p.deliver_pending(path, NOW, Mock()), 1)
            self.assertEqual(p.load_state(path, NOW)["catchup"], state["catchup"])

    def test_changed_query_or_newer_watermark_discards_the_offset(self):
        google = FakeGoogle(hits("web", 400), hits("model", 400))
        state, _ = run(google, self.state, NOW)
        later = NOW + timedelta(days=2)
        changed = copy.deepcopy(state)
        changed["catchup"]["web"]["pass"]["q"] = "former query"
        run(google, changed, later)
        self.assertEqual(google.starts("web")[0], 0)
        # An older version (after a rollback) advances only last_success_at.
        state["last_success_at"] = p.stamp(NOW + timedelta(days=1))
        run(google, state, later)
        self.assertEqual((google.starts("web")[0], google.starts("model")[0]), (0, 0))

    def test_corrupt_catchup_state_is_rejected(self):
        state, _ = run(FakeGoogle(hits("web", 400), []), self.state, NOW)
        for key, value in (("next_start", -10), ("next_start", True), ("next_start", "90"),
                           ("started_at", "2026-01-01T00:00:00+00:00"), ("q", None)):
            broken = copy.deepcopy(state)
            broken["catchup"]["web"]["pass"][key] = value
            with self.subTest(key=key, value=value), self.assertRaises(ValueError):
                p.validate_state(broken)

    def test_budget_bounds(self):
        self.assertEqual(p.GoogleSearch("fake-test-key", session=Mock()).budget, 30)
        for budget in (0, 2, 301):
            with self.assertRaises(ValueError):
                p.GoogleSearch("fake-test-key", session=Mock(), page_budget=budget)


class StateAndDeliveryTests(unittest.TestCase):
    def test_tracking_and_arxiv_formats_dedupe(self):
        self.assertEqual(p.canonical_url("https://example.org/paper?utm_source=x&key=a#s"), "https://example.org/paper?key=a")
        self.assertEqual(p.canonical_url("https://arxiv.org/pdf/2304.01373v2.pdf"), "https://arxiv.org/abs/2304.01373v2")
        self.assertNotEqual(p.canonical_url("https://example.org/?id=1"), p.canonical_url("https://example.org/?id=2"))

    def test_delays_and_outages_expand_the_lookback(self):
        state = p.new_state(NOW)
        self.assertEqual(p.search_plan(state, NOW)[0]["tbs"], "qdr:d")
        self.assertEqual(p.search_plan(state, NOW)[1]["tbs"], "qdr:d3")
        state["last_success_at"] = p.stamp(NOW - timedelta(days=10, hours=1))
        self.assertEqual(p.search_plan(state, NOW)[1]["tbs"], "qdr:d13")

    def test_future_watermark_is_not_silently_accepted(self):
        state = p.new_state(NOW + timedelta(days=1))
        with self.assertRaises(ValueError):
            p.search_plan(state, NOW)

    def test_partial_search_keeps_hits_without_advancing_watermark(self):
        old = p.new_state(NOW - timedelta(days=5))
        old["last_success_at"] = old["started_at"]
        original = copy.deepcopy(old)
        def pages(query, start=0):
            yield [hit()], 10
            raise p.SourceUnavailable("HTTP 503")
        client = static_client([])
        client.pages.side_effect = pages
        state, report = p.collect(client, old, NOW)
        self.assertEqual(old, original)
        self.assertEqual(state["last_success_at"], old["last_success_at"])
        self.assertEqual(len(state["pending"]), 1)
        self.assertEqual(len(report["errors"]), 3)

    def test_repeat_queries_and_future_runs_do_not_redeliver(self):
        client = static_client([hit()])
        state, report = p.collect(client, p.new_state(NOW), NOW)
        self.assertEqual(report["new_count"], 1)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "state.json"
            p.save_json(path, state)
            sender = Mock()
            self.assertEqual(p.deliver_pending(path, NOW, sender), 1)
            self.assertEqual(p.deliver_pending(path, NOW, sender), 0)
            state = p.load_state(path, NOW)
            again, _ = p.collect(client, state, NOW + timedelta(days=1))
            self.assertFalse(again["pending"])
            sender.assert_called_once()

    def test_smtp_failure_keeps_unsent_queue_even_if_source_disappears(self):
        state = p.new_state(NOW)
        for name in ("one", "two"):
            item = hit("https://example.org/" + name)
            state["pending"][item["url"]] = {**item, "first_seen_at": p.stamp(NOW)}
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "state.json"
            p.save_json(path, state)
            sender = Mock(side_effect=SystemExit("SMTP failure"))
            with self.assertRaises(SystemExit):
                p.deliver_pending(path, NOW, sender)
            sender.assert_called_once()
            saved = p.load_state(path, NOW)
            self.assertEqual(saved, state)
            client = static_client([])
            later, report = p.collect(client, saved, NOW + timedelta(days=7))
            self.assertEqual(later["pending"], saved["pending"])
            rendered = p.render_report(report)
            for url in saved["pending"]:
                self.assertIn(url, rendered)
            p.save_json(path, later)
            retry_sender = Mock()
            self.assertEqual(p.deliver_pending(path, NOW + timedelta(days=7), retry_sender), 1)
            self.assertEqual(p.deliver_pending(path, NOW + timedelta(days=7), retry_sender), 0)
            retry_sender.assert_called_once()
            self.assertEqual(set(p.load_state(path, NOW)["delivered"]), set(state["pending"]))

    def test_five_hits_send_one_email_and_preserve_existing_history(self):
        state = p.new_state(NOW)
        previous = hit("https://example.org/old")
        state["delivered"][previous["url"]] = {**previous, "delivered_at": p.stamp(NOW)}
        for number in range(5):
            item = hit(f"https://example.org/paper-{number}", f"Pythia result {number}")
            state["pending"][item["url"]] = {**item, "first_seen_at": p.stamp(NOW)}
        # Exercise the real mail builder, replacing only the SMTP transport.
        env = {"SMTP_HOST": "smtp.example.org", "SMTP_USERNAME": "sender@example.org",
               "SMTP_PASSWORD": "fake-test-password", "ALERT_EMAIL_TO": "alerts@example.org"}
        with tempfile.TemporaryDirectory() as directory, patch.dict(os.environ, env, clear=True), \
                patch.object(p.send_alert, "deliver", return_value={}) as smtp:
            path = Path(directory) / "state.json"
            p.save_json(path, state)
            with redirect_stdout(io.StringIO()):
                self.assertEqual(p.deliver_pending(path, NOW), 1)
                self.assertEqual(p.deliver_pending(path, NOW), 0)
            smtp.assert_called_once()
            message = smtp.call_args.args[4]
            self.assertIn("5 Treffer", message["Subject"])
            body = message.get_content()
            self.assertLessEqual(len(body), 1024)
            self.assertIn(p.REPORT_URL, body)
            for url, item in state["pending"].items():
                self.assertIn(url, body)
                self.assertIn(item["title"], body)
            self.assertNotIn(previous["url"], body)
            saved = p.load_state(path, NOW)
            self.assertFalse(saved["pending"])
            self.assertEqual(len(saved["delivered"]), 6)
            self.assertEqual(saved["delivered"][previous["url"]], state["delivered"][previous["url"]])

    def test_large_digest_stays_one_alert_with_complete_report(self):
        client = static_client([hit(f"https://example.org/paper-{n}",
                                    f"Pythia-1.4B result {n}: " + "ü" * 150) for n in range(30)])
        state, report = p.collect(client, p.new_state(NOW), NOW)
        rendered = p.render_report(report)
        bodies = []
        def sender(args):
            bodies.append(Path(args[args.index("--body-file") + 1]).read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "state.json"
            p.save_json(path, state)
            self.assertEqual(p.deliver_pending(path, NOW, sender), 1)
            self.assertEqual(len(bodies), 1)
            self.assertLessEqual(len(bodies[0]), 1024)
            self.assertIn("Weitere Treffer im Prüfbericht:", bodies[0])
            self.assertIn(p.REPORT_URL, bodies[0])
            for line in bodies[0].splitlines():
                if line.startswith("https://example.org/"):
                    self.assertIn(line, state["pending"])
            for url, item in state["pending"].items():
                self.assertIn(url, rendered)
                self.assertIn(item["title"], rendered)
            saved = p.load_state(path, NOW)
            self.assertFalse(saved["pending"])
            self.assertEqual(set(saved["delivered"]), set(state["pending"]))

    def test_unclear_results_are_audited_but_not_marked_delivered(self):
        client = static_client([hit(title="Pythia", snippet="No context")])
        state, report = p.collect(client, p.new_state(NOW), NOW)
        self.assertFalse(state["pending"])
        self.assertFalse(state["delivered"])
        self.assertIn("Unklar", p.render_report(report))

    def test_corrupt_state_is_not_reset(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "state.json"
            for text in ("{", '{"schema_version":99}'):
                path.write_text(text)
                with self.assertRaises((ValueError, KeyError)):
                    p.load_state(path, NOW)
                self.assertEqual(path.read_text(), text)

    def test_missing_key_does_not_create_state(self):
        with tempfile.TemporaryDirectory() as directory, patch.dict(os.environ, {}, clear=True):
            path = Path(directory) / "state.json"
            with redirect_stderr(io.StringIO()):
                self.assertEqual(p.main(["collect", "--state", str(path)]), 1)
            self.assertFalse(path.exists())

    def test_dry_run_has_no_persistent_or_mail_side_effects(self):
        with tempfile.TemporaryDirectory() as directory, patch.dict(os.environ, {}, clear=True), patch.object(p, "GoogleSearch") as factory:
            factory.return_value = static_client([hit()])
            path = Path(directory) / "state.json"
            report = Path(directory) / "report.md"
            archive = Path(directory) / "archive"
            with redirect_stdout(io.StringIO()):
                p.main(["collect", "--state", str(path), "--report", str(report), "--archive", str(archive), "--dry-run"])
                p.main(["deliver", "--state", str(path), "--dry-run"])
            self.assertFalse(list(Path(directory).iterdir()))


if __name__ == "__main__":
    unittest.main()
