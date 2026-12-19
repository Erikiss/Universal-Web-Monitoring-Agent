"""Offline regressions for the RSI web watch: no network, SMTP or real secrets."""
import json
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import Mock

import rsi_watch as r

NOW = datetime(2026, 12, 19, 7, tzinfo=timezone.utc)


def hit(url="https://example.org/post", title="OpenAI targets an automated AI researcher by 2028",
        snippet="The lab says its systems will soon do AI research"):
    return {"url": url, "title": title, "snippet": snippet, "google_date": ""}


class RelevanceTests(unittest.TestCase):
    def test_topic_terms_match(self):
        for title in ("Anthropic on recursive self-improvement risks", "AI R&D automation is near",
                      "Automating AI research at Google DeepMind", "The intelligence explosion, explained",
                      "Self-improving AI agents from Sakana", "OpenAI wants an automated alignment researcher",
                      "Rekursive Selbstverbesserung von KI: Wann kommt sie?", "Selbstverbessernde KI bei Meta"):
            with self.subTest(title=title):
                self.assertEqual(r.classify(hit(title=title, snippet=""))[0], "match")

    def test_unrelated_and_query_only_results_do_not_match(self):
        self.assertEqual(r.classify(hit(title="RSI indicator for stock trading", snippet=""))[0], "unclear")
        self.assertEqual(r.classify(hit(title="OpenAI releases a new model", snippet="faster chat"))[0], "unclear")
        self.assertEqual(r.classify(hit(title="Self-improving systems for personal growth",
                                        snippet="self-help habits"))[0], "excluded")

    def test_tags_mark_labs_blogs_and_forecasts(self):
        tags = r.tags("Anthropic and OpenAI timelines for RSI", "https://someone.substack.com/p/x")
        self.assertEqual(tags, ["OpenAI", "Anthropic", "Blog", "Prognose"])
        self.assertIn("Paper", r.tags("", "https://arxiv.org/abs/2601.00001"))


class CollectAndDeliverTests(unittest.TestCase):
    def client(self, *pages, top=2):
        client = Mock()
        client.top_pages = top
        client.pages = Mock(side_effect=lambda q: iter(pages))
        return client

    def test_only_top_pages_are_read_and_matches_are_queued_once(self):
        a = hit(url="https://a.example/1")
        b = hit(url="https://b.example/2", title="Unrelated cooking news", snippet="")
        c = hit(url="https://c.example/3")
        state, report = r.collect(self.client([a, b], [a], [c], top=2), r.new_state(NOW - timedelta(days=1)), NOW)
        self.assertEqual(sorted(state["pending"]), ["https://a.example/1"])
        self.assertEqual(report["new_count"], 1)
        self.assertEqual(len(report["queries"]), len(r.QUERIES))
        self.assertEqual(state["last_success_at"], r.stamp(NOW))

    def test_search_failure_keeps_hits_and_watermark(self):
        client = Mock(top_pages=2)

        def pages(query):
            yield [hit()]
            raise r.SearchFailure("Such-API: HTTP 500")
        client.pages = Mock(side_effect=pages)
        old = r.new_state(NOW - timedelta(days=1))
        state, report = r.collect(client, old, NOW)
        self.assertIsNone(state["last_success_at"])
        self.assertEqual(len(state["pending"]), 1)
        self.assertTrue(report["errors"])

    def test_outage_widens_lookback(self):
        old = r.new_state(NOW - timedelta(days=10))
        self.assertTrue(all(q["tbs"] == "qdr:d12" for q in r.search_plan(old, NOW)))

    def test_one_digest_mail_and_no_redelivery(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "state.json"
            items = [hit(url=f"https://x.example/{i}") for i in range(40)]
            state, _ = r.collect(self.client(items, top=1), r.new_state(NOW), NOW)
            r.save_json(path, state)
            sender = Mock()
            self.assertEqual(r.deliver_pending(path, NOW, sender), 1)
            sender.assert_called_once()
            saved = json.loads(path.read_text())
            self.assertEqual(len(saved["delivered"]), 40)
            self.assertEqual(r.deliver_pending(path, NOW, sender), 0)
            state2, report = r.collect(self.client(items, top=1), saved, NOW + timedelta(days=1))
            self.assertEqual(report["new_count"], 0)

    def test_digest_stays_within_pushover_limit_and_labs_first(self):
        items = [{**hit(url=f"https://x.example/{i}", title="Blog " * 30), "tags": [], "first_seen_at": "a"}
                 for i in range(30)]
        items.append({**hit(url="https://openai.com/x"), "tags": ["OpenAI"], "first_seen_at": "b"})
        body = r.render_digest(items)
        self.assertLessEqual(len(body), r.DIGEST_MAX_CHARS)
        self.assertIn("1. [OpenAI]", body)
        self.assertIn("Weitere Treffer im Prüfbericht", body)

    def test_smtp_failure_keeps_queue(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "state.json"
            state, _ = r.collect(self.client([hit()], top=1), r.new_state(NOW), NOW)
            r.save_json(path, state)
            with self.assertRaises(RuntimeError):
                r.deliver_pending(path, NOW, Mock(side_effect=RuntimeError("smtp")))
            self.assertEqual(len(json.loads(path.read_text())["pending"]), 1)

    def test_corrupt_state_is_not_reset(self):
        with self.assertRaises(ValueError):
            r.validate_state({"schema_version": 2})

    def test_report_renders(self):
        state, report = r.collect(self.client([hit()], top=1), r.new_state(NOW), NOW)
        text = r.render_report(report)
        self.assertIn("Sammelmeldung", text)
        self.assertIn("google.com/search", text)


if __name__ == "__main__":
    unittest.main()
