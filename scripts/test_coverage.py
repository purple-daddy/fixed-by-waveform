#!/usr/bin/env python3
"""Tests for the episode-coverage guard (run: python3 -m unittest scripts/test_coverage.py -v). Offline: DNS is patched."""
import datetime
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import audit_weekly as A  # noqa: E402

EP = {"title": "Is Motorola ACTUALLY Back?", "date": "2026-12-11",
      "transcript_url": "https://podscripts.co/podcasts/waveform-the-mkbhd-podcast/is-motorola-actually-back", "segment_found": True}
TODAY = datetime.date(2026, 12, 17)


def ep(date, **kw):
    return dict(EP, date=date, **kw)


class Coverage(unittest.TestCase):
    def setUp(self):
        p = mock.patch.object(A, "public_https", lambda u: u.startswith("https://"))   # no DNS in tests
        p.start()
        self.addCleanup(p.stop)

    def check(self, eps, since="2026-10-23", today=TODAY):
        return A.require_coverage({"episodes": eps}, since, today)

    def test_no_episodes_listed_is_a_failed_run(self):
        with self.assertRaises(RuntimeError):
            A.require_coverage({}, "2026-10-23", TODAY)
        with self.assertRaises(RuntimeError):
            self.check([])

    def test_bad_rows_are_dropped_then_fail(self):
        with self.assertRaises(RuntimeError):
            self.check([ep("2026-02-30"), "a string row", ["a", "list"], dict(EP, transcript_url="http://x.example")])

    def test_future_dated_episode_does_not_count(self):
        # A fabricated 2027 episode must not defeat the stale-lookback rule.
        with self.assertRaises(RuntimeError):
            self.check([ep("2027-01-01")], since="2026-10-01")

    def test_transcript_host_must_be_a_transcript_site(self):
        bad = dict(EP, transcript_url="https://example.com/is-motorola-actually-back")
        with self.assertRaises(RuntimeError):
            self.check([bad], since="2026-10-01")

    def test_eight_days_is_allowed_nine_is_not(self):
        # lookback of exactly 8 days with no new episode passes; 9 days fails.
        self.assertEqual(len(self.check([ep("2026-10-01")], since="2026-12-09")), 1)
        with self.assertRaises(RuntimeError):
            self.check([ep("2026-10-01")], since="2026-12-08")

    def test_recent_episode_passes_on_a_long_gap(self):
        got = self.check([EP])
        self.assertEqual(got[0]["date"], "2026-12-11")
        self.assertEqual(got[0]["segment_found"], True)

    def test_parse_answer_keeps_checked(self):
        ans = A.parse_answer('{"new_items": [], "checked": {"episodes": [{"title": "t", "date": "2026-12-11"}]}}')
        self.assertEqual(ans["checked"]["episodes"][0]["date"], "2026-12-11")
        self.assertEqual(A.parse_answer('{"new_items": []}')["checked"], {})

    def test_prompt_says_the_quote_must_show_the_gripe(self):
        self.assertIn("the quote must show the gripe itself", A.PROMPT)

    def test_prompt_demands_the_episode_list(self):
        p = A.build_prompt([], "2026-10-23", TODAY)
        self.assertIn("checked.episodes", p)
        self.assertIn("failed run", p)


if __name__ == "__main__":
    unittest.main()
