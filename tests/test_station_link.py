"""Tests for Shareable Station Links (v2.8.0).

Pins the ?voice= contract between the copy control, the one-shot applier,
the persona allowlist, and the 2.8.0 release version pins.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

from agent_voice_call import __version__

REPO = Path(__file__).resolve().parent.parent
HTML = (REPO / "public" / "index.html").read_text()
JS = (REPO / "public" / "call_app.js").read_text()


class TestStationLinkWiring(unittest.TestCase):
    def test_share_button_present(self):
        self.assertIn('id="btnShareStation"', HTML)
        self.assertIn('aria-label="Copy shareable station link"', HTML)

    def test_oneshot_applier(self):
        self.assertIn("function applyVoiceFromURL()", JS)
        self.assertIn("function copyStationLink()", JS)
        self.assertIn("__voiceLinkConsumed", JS)
        self.assertIn("applyVoiceFromURL();", JS)

    def test_voice_allowlisted_not_freeform(self):
        self.assertIn("!voicesList.includes(v)", JS)
        self.assertIn("encodeURIComponent(currentVoice)", JS)

    def test_no_new_innerhtml(self):
        # The single pre-existing occurrence is the "ZERO innerHTML" code
        # comment; station-link code must add none.
        self.assertEqual(JS.count("innerHTML"), 1)

    def test_version_pinned(self):
        self.assertEqual(__version__, "2.8.0")
        self.assertIn("Agent Voice Call v2.8.0", HTML)
        pyproject = (REPO / "pyproject.toml").read_text()
        self.assertRegex(pyproject, re.compile(r'^version = "2\.8\.0"$', re.M))


if __name__ == "__main__":
    unittest.main()
