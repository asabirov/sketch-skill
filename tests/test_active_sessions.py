import json
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).parents[1]
PATTERN = ROOT / "patterns" / "settings" / "active-sessions"
STATES = (
    "one-session",
    "many-sessions",
    "session-details",
    "revoke-confirm",
    "revoked",
    "revoke-all-confirm",
    "all-revoked",
    "error",
    "long-name",
)


class ActiveSessionsTest(unittest.TestCase):
    def setUp(self):
        self.sketch = (PATTERN / "sketch.html").read_text(encoding="utf-8")
        self.record = (PATTERN / "pattern.md").read_text(encoding="utf-8")
        self.transitions = json.loads((PATTERN / "transitions.json").read_text(encoding="utf-8"))

    def test_record_lists_each_state_of_the_sketch(self):
        drawn = set(re.findall(r'<section[^>]*\bdata-state="([a-z-]+)"', self.sketch))
        listed = set(re.findall(r"^- `([a-z-]+)`:", self.record, re.MULTILINE))
        self.assertEqual(drawn, set(STATES))
        self.assertEqual(listed, drawn)

    def test_each_transition_matches_a_state_and_a_kit_speed(self):
        self.assertTrue(self.transitions)
        for entry in self.transitions:
            with self.subTest(property=entry["property"], label=entry["label"]):
                self.assertIn(entry["label"], STATES)
                self.assertEqual(entry["measurement"], "estimated")
                self.assertIn(entry["duration"], (100, 120))
                self.assertIn(entry["property"], ("opacity", "rotate", "translate"))
                self.assertEqual(entry["delay"], 0)
                self.assertIsNone(entry["animation"])

    def test_the_cards_sit_on_one_light_tone_and_scrollers_hide_their_bar(self):
        self.assertIn("--sc-tone: color-mix(in srgb, var(--sketch-ink) 3%, var(--sketch-page))", self.sketch)
        self.assertIn(".sc_scroller { overflow-y: auto; scrollbar-width: none; }", self.sketch)
        self.assertIn(".sc_scroller::-webkit-scrollbar { display: none; }", self.sketch)
        self.assertIn(".sketch-dialog { scrollbar-width: none; }", self.sketch)
        self.assertIn(".sketch-dialog::-webkit-scrollbar { display: none; }", self.sketch)

    def test_the_sketch_has_the_controls_of_each_state(self):
        for state in STATES:
            with self.subTest(state=state):
                self.assertIn(f'data-state="{state}"', self.sketch)
        self.assertIn('data-go="session-details">Show all', self.sketch)
        self.assertIn('data-go="many-sessions">Show less', self.sketch)
        self.assertIn('data-sketch-open="one_session-details"', self.sketch)
        self.assertIn('data-sketch-open="all_session-details"', self.sketch)
        self.assertIn('data-none="all-revoked"', self.sketch)
        self.assertIn('data-toast="Session revoked (sample)"', self.sketch)
        self.assertIn('data-toast="All other sessions revoked (sample)"', self.sketch)
        self.assertIn('role="alert">Error: The session was not revoked.', self.sketch)
        self.assertIn('data-go="revoked">Try again', self.sketch)

    def test_public_files_have_no_source_line_or_address(self):
        for name in ("pattern.md", "sketch.html", "transitions.json"):
            text = (PATTERN / name).read_text(encoding="utf-8")
            for line in text.splitlines():
                self.assertFalse(re.match(r"\s*Source:", line, re.IGNORECASE), f"{name}: {line}")
            self.assertNotRegex(text, r"https?://|www\.", name)


if __name__ == "__main__":
    unittest.main()
