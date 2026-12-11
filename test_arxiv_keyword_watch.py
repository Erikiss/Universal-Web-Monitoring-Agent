import unittest

import arxiv_keyword_watch as w

FEED = b"""<feed xmlns="http://www.w3.org/2005/Atom">
<entry><id>http://arxiv.org/abs/2612.00001v2</id><title>Can Weight-Space
 Programming Misalign LLMs?</title><summary>An agent edits weights.</summary>
<published>2026-12-09T10:00:00Z</published><author><name>A. One</name></author></entry>
<entry><id>http://arxiv.org/abs/2612.00002v1</id><title>Unrelated</title>
<summary>We program in a weight space of ideas.</summary><published>2026-12-08T10:00:00Z</published></entry>
<entry><id>http://arxiv.org/abs/2612.00003v1</id><title>Repair</title>
<summary>We use weight space programming here.</summary><published>2026-12-07T10:00:00Z</published></entry>
</feed>"""


class KeywordWatch(unittest.TestCase):
    def test_parse_strips_version_and_whitespace(self):
        papers = w.parse_feed(FEED)
        self.assertEqual(papers[0]["url"], "https://arxiv.org/abs/2612.00001")
        self.assertEqual(papers[0]["title"], "Can Weight-Space Programming Misalign LLMs?")
        self.assertEqual(papers[0]["published"], "2026-12-09")
        self.assertEqual(papers[0]["authors"], ["A. One"])

    def test_phrase_must_occur_hyphen_or_space(self):
        state = {}
        new = w.merge(state, "weight-space programming", w.parse_feed(FEED), "2026-12-11")
        self.assertEqual(new, 2)
        self.assertEqual(sorted(state), ["https://arxiv.org/abs/2612.00001", "https://arxiv.org/abs/2612.00003"])
        self.assertEqual(state["https://arxiv.org/abs/2612.00001"]["first_seen"], "2026-12-11")

    def test_known_paper_keeps_first_seen(self):
        state = {}
        w.merge(state, "weight-space programming", w.parse_feed(FEED), "2026-12-11")
        self.assertEqual(w.merge(state, "weight-space programming", w.parse_feed(FEED), "2026-12-12"), 0)
        self.assertEqual(state["https://arxiv.org/abs/2612.00003"]["first_seen"], "2026-12-11")

    def test_no_match_inside_a_longer_word(self):
        self.assertIsNone(w.pattern_for("weight space").search("lightweight space"))

    def test_empty_term_is_refused(self):
        with self.assertRaises(ValueError):
            w.pattern_for(" - ")


if __name__ == "__main__":
    unittest.main()
