"""Unit tests for the call debrief digest.

100% Python Standard Library — Zero External Dependencies.
"""

from __future__ import annotations

import unittest

from agent_voice_call.call_engine import debrief_digest


def _d(**kw):
    base = {"duration_sec": 60.0, "total_turns": 4, "user_words": 40, "voice": "azoth"}
    base.update(kw)
    return base


class TestDebriefDigest(unittest.TestCase):
    def test_totals_and_top_voice(self):
        out = debrief_digest([_d(), _d(duration_sec=30.0, total_turns=2, user_words=10, voice="ghostbyte"), _d(voice="ghostbyte")])
        self.assertEqual(out["call_count"], 3)
        self.assertAlmostEqual(out["talk_seconds"], 150.0)
        self.assertEqual(out["total_turns"], 10)
        self.assertEqual(out["total_words"], 90)
        self.assertEqual(out["top_voice"], "ghostbyte")
        self.assertEqual(out["top_voice_calls"], 2)

    def test_empty_is_zeroed(self):
        out = debrief_digest([])
        self.assertEqual(out["call_count"], 0)
        self.assertEqual(out["talk_seconds"], 0.0)
        self.assertEqual(out["top_voice"], "—")

    def test_garbage_never_raises(self):
        for bad in (None, "x", 42, [None, 7, "junk"]):
            out = debrief_digest(bad)
            self.assertEqual(out["call_count"], 0 if not isinstance(bad, list) else 0)

    def test_malformed_fields_degrade(self):
        out = debrief_digest([{"duration_sec": "long"}, {"total_turns": None, "voice": None}])
        self.assertEqual(out["call_count"], 2)
        self.assertEqual(out["talk_seconds"], 0.0)
        self.assertEqual(out["top_voice"], "azoth")

    def test_negative_values_clamp(self):
        out = debrief_digest([_d(duration_sec=-30, total_turns=-2, user_words=-5)])
        self.assertEqual(out["talk_seconds"], 0.0)
        self.assertEqual(out["total_turns"], 0)
        self.assertEqual(out["total_words"], 0)


if __name__ == "__main__":
    unittest.main()
