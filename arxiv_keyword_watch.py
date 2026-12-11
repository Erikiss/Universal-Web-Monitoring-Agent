"""Daily arXiv watch for fixed phrases (default: weight-space programming).

For every phrase in arxiv_keyword_terms.json the newest arXiv submissions that
mention it are fetched; a paper is kept only when the phrase really occurs in
its title or abstract (spaces and hyphens are interchangeable). Every kept
paper is stored once in seen_arxiv_keywords.json, which the research ledger
reads. No e-mail is sent.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import time
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

import requests

ARXIV_API = "https://export.arxiv.org/api/query"
TERMS_FILE = Path("arxiv_keyword_terms.json")
STATE_FILE = Path("seen_arxiv_keywords.json")
MAX_RESULTS = int(os.getenv("ARXIV_KEYWORD_MAX_RESULTS", "100"))
DELAY_SECONDS = float(os.getenv("ARXIV_DELAY_SECONDS", "3"))
MAX_RETRIES = int(os.getenv("MAX_RETRIES", "5"))
USER_AGENT = "Universal-Web-Monitoring-Agent/1.0"
ATOM = {"atom": "http://www.w3.org/2005/Atom"}
SUMMARY_MAX = 600


def pattern_for(term: str) -> re.Pattern:
    words = [re.escape(w) for w in re.split(r"[\s-]+", term.strip()) if w]
    if not words:
        raise ValueError("empty search term")
    return re.compile(r"(?<![a-z0-9])" + r"[\s-]+".join(words), re.I)


def parse_feed(xml_bytes: bytes) -> list[dict]:
    papers = []
    for entry in ET.fromstring(xml_bytes).findall("atom:entry", ATOM):
        url = entry.findtext("atom:id", default="", namespaces=ATOM).strip()
        if not url:
            continue
        papers.append({
            "url": re.sub(r"v\d+$", "", url.replace("http://", "https://")),
            "title": " ".join(entry.findtext("atom:title", default="", namespaces=ATOM).split()),
            "summary": " ".join(entry.findtext("atom:summary", default="", namespaces=ATOM).split()),
            "published": entry.findtext("atom:published", default="", namespaces=ATOM).strip()[:10],
            "authors": [n for n in (a.findtext("atom:name", default="", namespaces=ATOM).strip()
                                    for a in entry.findall("atom:author", ATOM)) if n],
        })
    return papers


def matches(paper: dict, pattern: re.Pattern) -> bool:
    return bool(pattern.search(paper["title"]) or pattern.search(paper["summary"]))


def fetch(session: requests.Session, term: str) -> list[dict]:
    params = {"search_query": 'all:"{}"'.format(term.replace('"', " ")), "sortBy": "submittedDate",
              "sortOrder": "descending", "max_results": MAX_RESULTS}
    last = None
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            resp = session.get(ARXIV_API, params=params, timeout=60)
            resp.raise_for_status()
            return parse_feed(resp.content)
        except (requests.RequestException, ET.ParseError) as error:
            last = error
            time.sleep(min(2 ** attempt * 3, 60))
    raise RuntimeError(f"arXiv API failed for {term!r}: {last}")


def merge(state: dict, term: str, papers: list[dict], today: str) -> int:
    pattern, new = pattern_for(term), 0
    for paper in papers:
        if paper["url"] in state or not matches(paper, pattern):
            continue
        state[paper["url"]] = {"first_seen": today, "term": term, "title": paper["title"],
                               "published": paper["published"], "authors": paper["authors"][:5],
                               "summary": paper["summary"][:SUMMARY_MAX]}
        new += 1
    return new


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true", help="search without saving state")
    args = parser.parse_args()
    terms = json.loads(TERMS_FILE.read_text(encoding="utf-8"))
    state = json.loads(STATE_FILE.read_text(encoding="utf-8")) if STATE_FILE.exists() else {}
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    session = requests.Session()
    session.headers["User-Agent"] = USER_AGENT
    for index, term in enumerate(terms):
        if index:
            time.sleep(DELAY_SECONDS)
        new = merge(state, term, fetch(session, term), today)
        print(f"{term}: {new} new", flush=True)
    if not args.dry_run:
        STATE_FILE.write_text(json.dumps(state, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
                              encoding="utf-8")


if __name__ == "__main__":
    main()
