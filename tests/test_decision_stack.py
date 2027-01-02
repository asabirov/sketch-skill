import json
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).parents[1]
PATTERN = ROOT / "patterns" / "data" / "decision-stack"
STATES = ("default", "undone", "empty", "error", "long-text", "slow-network", "focus", "last-card")


class DecisionStackTest(unittest.TestCase):
    def setUp(self):
        self.sketch = (PATTERN / "sketch.html").read_text(encoding="utf-8")
        self.record = (PATTERN / "pattern.md").read_text(encoding="utf-8")

    def test_record_lists_each_state_of_the_sketch(self):
        drawn = set(re.findall(r'<section data-state="([a-z-]+)"', self.sketch))
        listed = set(re.findall(r"^- `([a-z-]+)`:", self.record, re.MULTILINE))
        self.assertEqual(drawn, set(STATES))
        self.assertEqual(listed, drawn)

    def test_each_recorded_transition_matches_the_sketch_motion(self):
        transitions = json.loads((PATTERN / "transitions.json").read_text(encoding="utf-8"))
        drawn = set(re.findall(r'<section data-state="([a-z-]+)"', self.sketch))
        self.assertTrue(transitions)
        for entry in transitions:
            with self.subTest(animation=entry["animation"], label=entry["label"]):
                self.assertIn(entry["label"], drawn)
                motion = f"animation: {entry['animation']} {entry['duration']}ms"
                self.assertIn(motion, self.sketch)
                self.assertGreater(entry["duration"], 0)

    def test_reduced_motion_fades_the_decided_card_before_the_next_card(self):
        self.assertIn("matchMedia('(prefers-reduced-motion: reduce)')", self.sketch)
        self.assertIn("still ? 'fading' : 'flying'", self.sketch)
        self.assertIn("animation: card-fade 150ms ease-out both", self.sketch)
        self.assertIn("@media (prefers-reduced-motion: reduce)", self.sketch)

    def test_drag_and_keys_use_the_same_two_answers_and_undo(self):
        self.assertIn("const keep_px = 100;", self.sketch)
        self.assertIn("event.key === 'ArrowLeft' ? 'skip' : 'keep'", self.sketch)
        self.assertIn("const back = event.key === 'Backspace'", self.sketch)
        self.assertIn("data-answer-button=\"skip\"", self.sketch)
        self.assertIn("data-answer-button=\"keep\"", self.sketch)
        self.assertIn("data-undo", self.sketch)

    def test_the_three_buttons_stay_in_one_row_at_320_px(self):
        self.assertRegex(
            self.sketch,
            r"@media \(max-width: 339px\) \{\s*\[data-sketch\] \.deck-actions \{ gap: 4px; \}\s*"
            r"\[data-sketch\] \.deck-actions \.sketch-button \{ padding-inline: 12px; \}",
        )


if __name__ == "__main__":
    unittest.main()
