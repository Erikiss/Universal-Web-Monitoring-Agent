"""Daily Google web search for recursive self-improvement / automated AI R&D.

Finds news, lab posts, blog posts and essays on AI systems that automate AI
research ("RSI", intelligence explosion), above all at frontier AI companies,
and on forecasts of when that happens. Reuses the SerpApi client, URL
normalization and state helpers of the Pythia Google watch.

The workflow persists collection BEFORE calling deliver, and persists delivery
acknowledgements even on failure. Unlike the Pythia watch, each query reads
only its top result pages: these are broad, ranked topic searches, not a
search that must be read to the end.
"""
from __future__ import annotations

import argparse
import copy
import json
import math
import os
import re
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import unquote, urlencode, urlsplit

import send_alert
from pythia_google_watch import (GoogleSearch, SearchFailure, canonical_url, compact,
                                 parse_time, save_json, stamp)

REPO = "https://github.com/Erikiss/Universal-Web-Monitoring-Agent"
REPORT_URL = REPO + "/blob/main/reports/rsi_watch_latest.md"
DIGEST_MAX_CHARS = 1024
DEFAULT_PAGES = 2

_RSI = r'"recursive self-improvement" OR "recursively self-improving"'
QUERIES = [
    ("RSI bei KI-Laboren", f'({_RSI}) (AI OR OpenAI OR Anthropic OR DeepMind OR LLM)'),
    ("Automatisierte KI-Forschung",
     '"automated AI research" OR "automating AI research" OR "AI R&D automation" OR '
     '"automated AI R&D" OR "automating AI R&D" OR "automated AI researcher" OR '
     '"automated alignment researcher"'),
    ("Intelligenzexplosion", '"intelligence explosion" (AI OR takeoff OR timelines OR forecast)'),
    ("Prognosen/Zeitlinien",
     f'({_RSI} OR "automated AI researcher" OR "intelligence explosion" OR "AI 2027") '
     '(timeline OR forecast OR probability OR "p(doom)" OR Metaculus OR estimate)'),
    ("Selbstverbessernde KI großer Firmen",
     '"self-improving AI" OR "AI that improves itself" OR "AI building AI" '
     '(OpenAI OR Anthropic OR "Google DeepMind" OR Meta OR xAI OR Microsoft)'),
    ("Deutschsprachig",
     '"rekursive Selbstverbesserung" OR "selbstverbessernde KI" OR Intelligenzexplosion OR '
     '"automatisierte KI-Forschung" OR "KI entwickelt KI"'),
]

# Topic evidence. Query terms are NEVER evidence: only title/snippet/URL count.
TOPIC = re.compile(
    r"recursive(?:ly)?[\s-]+self[\s-]*improv\w*|self[\s-]*improving\s+(?:ai|a\.i\.|models?|systems?|agents?|llms?)"
    r"|ai\s+that\s+improves\s+itself|ai\s+(?:building|builds|that\s+builds)\s+(?:better\s+)?ai"
    r"|intelligence[\s-]+explosion|(?:fast|hard)\s+takeoff"
    r"|automat(?:ed|ing|ion\s+of)\s+(?:ai|ml|machine\s+learning|alignment)\s+(?:r\s*&\s*d|r&amp;d|research(?:ers?)?|engineering)"
    r"|(?:ai|ml)\s+r\s*&\s*d\s+automation|automated\s+(?:ai\s+)?(?:alignment\s+)?researchers?"
    r"|ai\s+research(?:er)?\s+automation|ai\s+scientists?\b"
    r"|rekursive\w*\s+selbstverbesserung|selbstverbessernde\w*\s+ki|intelligenzexplosion"
    r"|automatisierte\w*\s+ki[\s-]+forschung|ki\s+entwickelt\s+ki", re.I)
# Every term but "intelligence explosion" needs an AI context in the snippet.
AI_CONTEXT = re.compile(r"\b(?:ai|a\.i\.|ki|llms?|agi|asi|superintelligen\w*|artificial intelligence|"
                        r"künstliche\w* intelligenz|language models?|frontier|openai|anthropic|deepmind)\b", re.I)
# Unrelated meanings of terms like "self-improving systems".
OTHER = re.compile(r"\b(?:relative strength index|repetitive strain|self[\s-]*help|personal growth|"
                   r"stock|trading|crypto\w*|forex)\b", re.I)
LABS = [("OpenAI", r"openai|chatgpt|sam altman|jakub pachocki"),
        ("Anthropic", r"anthropic|claude|dario amodei|jack clark"),
        ("Google DeepMind", r"deepmind|demis hassabis|alphaevolve|gemini"),
        ("Meta", r"\bmeta\b|meta superintelligence|zuckerberg"),
        ("xAI", r"\bxai\b|grok|elon musk"),
        ("Microsoft", r"microsoft"),
        ("Sakana", r"sakana"),
        ("METR", r"\bmetr\b"),
        ("Epoch AI", r"epoch ai|epochai"),
        ("AI Futures Project", r"ai futures project|ai[\s-]*2027|kokotajlo")]
LABS = [(name, re.compile(pattern, re.I)) for name, pattern in LABS]
FORECAST = re.compile(r"\b(?:timelines?|forecast\w*|probabilit\w*|p\s*\(\s*doom\s*\)|metaculus|"
                      r"by 20[23]\d|prognose\w*|wahrscheinlichkeit\w*|too soon|takeoff)\b", re.I)
BLOG_HOSTS = ("substack.com", "lesswrong.com", "alignmentforum.org", "medium.com", "blog",
              "forum.effectivealtruism.org", "astralcodexten", "beehiiv.com", "ghost.io")


def tags(text: str, url: str) -> list[str]:
    result = [name for name, pattern in LABS if pattern.search(text)]
    host = (urlsplit(url).hostname or "").lower()
    if any(marker in host or marker in url.lower() for marker in BLOG_HOSTS):
        result.append("Blog")
    if host.endswith("arxiv.org") or host.endswith("openreview.net"):
        result.append("Paper")
    if FORECAST.search(text):
        result.append("Prognose")
    return result


def classify(item: dict) -> tuple[str, str]:
    text = unquote(compact(" ".join(item.get(k, "") for k in ("title", "snippet", "url"))))
    found = TOPIC.search(text)
    if not found:
        return "unclear", "RSI-/KI-Forschungsautomatisierung im Suchauszug nicht belegt"
    term = compact(found.group(0))
    if not re.search(r"intelligen\w*[\s-]*explosion", term, re.I) and not AI_CONTEXT.search(text):
        if OTHER.search(text):
            return "excluded", "Anderer Zusammenhang (z. B. Trading, Selbsthilfe)"
        return "unclear", "Begriff ohne erkennbaren KI-Kontext"
    return "match", "Thema belegt: " + term


def new_state(now: datetime) -> dict:
    return {"schema_version": 1, "started_at": stamp(now), "last_success_at": None,
            "pending": {}, "delivered": {}}


def validate_state(state: dict) -> dict:
    if not isinstance(state, dict) or state.get("schema_version") != 1:
        raise ValueError("Invalid RSI watch state version; refusing to reset history")
    parse_time(state["started_at"])
    if state.get("last_success_at"):
        parse_time(state["last_success_at"])
    for key in ("pending", "delivered"):
        if not isinstance(state.get(key), dict):
            raise ValueError("Invalid RSI watch outbox/history")
        for url, entry in state[key].items():
            if canonical_url(url) != url or not isinstance(entry, dict) or entry.get("url") != url:
                raise ValueError("Invalid RSI watch history entry")
            if not isinstance(entry.get("title"), str) or not entry["title"]:
                raise ValueError("Missing RSI watch result title")
    if state["pending"].keys() & state["delivered"].keys():
        raise ValueError("RSI watch outbox overlaps delivery history")
    return state


def load_state(path: Path, now: datetime) -> dict:
    return validate_state(json.loads(path.read_text(encoding="utf-8"))) if path.exists() else new_state(now)


def search_plan(state: dict, now: datetime) -> list[dict]:
    since = parse_time(state.get("last_success_at") or state["started_at"])
    if since > now:
        raise ValueError("RSI watch state is ahead of the current clock")
    # Three days normally; after an outage the whole gap plus two days.
    days = max(3, math.ceil((now - since).total_seconds() / 86400) + 2)
    return [{"label": f"{label} ({days} Tage)", "q": q, "tbs": f"qdr:d{days}"} for label, q in QUERIES]


def make_client(api_key: str, pages: int) -> GoogleSearch:
    if not 1 <= pages <= 10:
        raise ValueError("RSI_MAX_PAGES must be between 1 and 10")
    client = GoogleSearch(api_key, max_pages=100)
    client.session.headers["User-Agent"] = "RSIWebWatch/1.0 (+" + REPO + ")"
    client.top_pages = pages
    return client


def collect(client: GoogleSearch, old: dict, now: datetime) -> tuple[dict, dict]:
    state = copy.deepcopy(validate_state(old))
    queries = search_plan(state, now)
    pages = getattr(client, "top_pages", DEFAULT_PAGES)
    audit, errors, count = [], [], 0
    for query in queries:
        try:
            for number, items in enumerate(client.pages(query), 1):
                for item in items:
                    category, reason = classify(item)
                    text = " ".join(item.get(k, "") for k in ("title", "snippet"))
                    row = {**item, "classification": category, "reason": reason,
                           "tags": tags(text, item["url"]), "search": query["label"]}
                    audit.append(row)
                    url = item["url"]
                    if category != "match" or url in state["delivered"] or url in state["pending"]:
                        continue
                    state["pending"][url] = {**item, "reason": reason, "tags": row["tags"],
                                             "first_seen_at": stamp(now)}
                    count += 1
                if number >= pages:
                    break  # top pages only: ranked topic search, not exhaustive
        except SearchFailure as exc:
            errors.append(query["label"] + ": " + str(exc))
    if not errors:
        state["last_success_at"] = stamp(now)
    state["last_attempt_at"] = stamp(now)
    state["last_errors"] = errors
    report = {"checked_at": stamp(now), "queries": queries, "results": audit, "errors": errors,
              "new_count": count, "pending_count": len(state["pending"]),
              "pending_results": copy.deepcopy(list(state["pending"].values())),
              "last_success_at": state["last_success_at"], "pages_per_query": pages}
    return state, report


def _label(row: dict) -> str:
    return f"[{', '.join(row['tags'])}] " if row.get("tags") else ""


def render_report(report: dict) -> str:
    lines = ["# RSI / automatisierte KI-Forschung – tägliche Google-Websuche", "", report["checked_at"], "",
             f"Neu vorgemerkt: {report['new_count']} | Noch zu versenden: {report['pending_count']}",
             f"Letzte vollständig erfolgreiche Suche: {report['last_success_at'] or 'noch keine'}", "",
             "Thema: rekursive Selbstverbesserung (RSI), Automatisierung der KI-Forschung, Intelligenzexplosion "
             "und Prognosen dazu – besonders bei großen KI-Firmen – sowie Blogposts dazu.",
             f"Je Suche werden die ersten {report['pages_per_query']} Ergebnisseiten gelesen (Google-Ranking), "
             "nicht alle Treffer. Titel und Suchauszüge werden heuristisch geprüft.",
             "Markierungen: Firmen/Organisationen, Blog, Paper, Prognose.", ""]
    for query in report["queries"]:
        link = "https://www.google.com/search?" + urlencode({"q": query["q"], "tbs": query["tbs"]})
        lines += [f"- {query['label']}: {link}"]
    if report["errors"]:
        lines += ["", "## Unvollständige Suche", *["- " + e for e in report["errors"]]]
    lines += ["", "## Sammelmeldung – vorgemerkte Treffer dieses Laufs", ""]
    for row in report.get("pending_results", []):
        lines += [_label(row) + compact(row["title"]), row["url"], row.get("snippet", ""),
                  "Erstmals gefunden: " + row["first_seen_at"], ""]
    if not report.get("pending_results"):
        lines += ["Keine vorgemerkten Treffer."]
    for category, heading in (("match", "Themen-Treffer"), ("unclear", "Unklar – zur Nachprüfung"),
                              ("excluded", "Anderer Zusammenhang")):
        rows = {r["url"]: r for r in report["results"] if r["classification"] == category}
        lines += ["", "## " + heading, ""]
        for row in rows.values():
            lines += [_label(row) + compact(row["title"]), row["url"], row["snippet"],
                      "Einordnung: " + row["reason"], ""]
        if not rows:
            lines += ["Keine in den abgerufenen Ergebnisseiten."]
    return "\n".join(lines) + "\n"


def _priority(item: dict) -> tuple:
    # Lab posts and lab-related news first, then blogs/papers, then the rest.
    item_tags = item.get("tags", [])
    lab = any(t not in {"Blog", "Paper", "Prognose"} for t in item_tags)
    return (not lab, "Blog" not in item_tags and "Paper" not in item_tags, item.get("first_seen_at", ""))


def render_digest(items: list[dict]) -> str:
    items = sorted(items, key=_priority)
    body = (f"Neue Treffer zu RSI / automatisierter KI-Forschung: {len(items)}\n\n"
            f"Alle Treffer und Details:\n{REPORT_URL}\n\n")
    shown = 0
    for index, item in enumerate(items, 1):
        entry = f"{index}. {_label(item)}{compact(item['title'])[:110]}\n{item['url']}\n\n"
        remaining = len(items) - index
        suffix = f"Weitere Treffer im Prüfbericht: {remaining}\n" if remaining else ""
        if len(body + entry + suffix) > DIGEST_MAX_CHARS:
            break
        body += entry
        shown = index
    if shown < len(items):
        body += f"Weitere Treffer im Prüfbericht: {len(items) - shown}\n"
    return body


def deliver_pending(path: Path, now: datetime, sender=None) -> int:
    """Send the whole outbox once; return the number of emails (zero or one)."""
    state = load_state(path, now)
    pending = state["pending"]
    if not pending:
        return 0
    sender = sender or send_alert.main
    body = render_digest(list(pending.values()))
    with tempfile.TemporaryDirectory(prefix="rsi-mail-") as directory:
        mail = Path(directory) / "alert.txt"
        mail.write_text(body, encoding="utf-8")
        sender(["--subject", f"[Web-Monitor] RSI / KI-Forschungsautomatisierung | Sammelmeldung ({len(pending)} Treffer)",
                "--body-file", str(mail)])
    for url, item in pending.items():
        state["delivered"][url] = {**item, "delivered_at": stamp(now)}
    state["pending"] = {}
    save_json(path, state)
    return 1


def write_summary(text: str) -> None:
    if os.getenv("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as handle:
            handle.write(text)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["collect", "deliver"])
    parser.add_argument("--state", type=Path, default=Path("seen_rsi_watch.json"))
    parser.add_argument("--report", type=Path, default=Path("reports/rsi_watch_latest.md"))
    parser.add_argument("--archive", type=Path, default=Path("reports/rsi-watch"))
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)
    now = datetime.now(timezone.utc)
    if args.command == "deliver":
        if args.dry_run:
            print("Dry run: no email sent or state changed.")
            return 0
        print(f"RSI watch: {deliver_pending(args.state, now)} email(s) accepted by SMTP.")
        return 0
    old = load_state(args.state, now)
    try:
        client = make_client(os.getenv("SERPAPI_API_KEY") or os.getenv("SERPAPI_KEY", ""),
                             int(os.getenv("RSI_MAX_PAGES") or DEFAULT_PAGES))
    except SearchFailure as exc:
        write_summary("## RSI watch: Einrichtung fehlt\n\n" + str(exc) + "\n\n"
                      "Anleitung: " + REPO + "/blob/main/RSI_WATCH.md\n")
        print(str(exc), file=sys.stderr)
        return 1
    state, report = collect(client, old, now)
    rendered = render_report(report)
    if not args.dry_run:
        save_json(args.state, state)
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(rendered, encoding="utf-8")
        save_json(args.archive / (now.strftime("%Y%m%dT%H%M%S%fZ") + ".json"), report)
    write_summary(rendered)
    if os.getenv("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as handle:
            handle.write(f"error_count={len(report['errors'])}\npending_count={len(state['pending'])}\n")
    print(f"RSI watch: {report['new_count']} new, {len(state['pending'])} pending, "
          f"{len(report['errors'])} search errors; dry_run={args.dry_run}")
    return 0 if os.getenv("GITHUB_OUTPUT") else int(bool(report["errors"]))


if __name__ == "__main__":
    raise SystemExit(main())
