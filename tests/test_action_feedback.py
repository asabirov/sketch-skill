import json
import pathlib
import re
import unittest


ROOT = pathlib.Path(__file__).parents[1]
PATTERN = ROOT / "patterns" / "data" / "action-feedback"
SKETCH = PATTERN / "sketch.html"
TRANSITIONS = PATTERN / "transitions.json"
STATES = (
    "default",
    "completed",
    "empty",
    "error",
    "long-text",
    "slow-network",
    "focus",
    "reduced-motion",
)


class ActionFeedbackSketchTests(unittest.TestCase):
    def setUp(self):
        self.html = SKETCH.read_text(encoding="utf-8")
        self.transitions = json.loads(TRANSITIONS.read_text(encoding="utf-8"))

    def test_the_sketch_shows_every_state_of_the_record(self):
        states = set(re.findall(r'data-state="([a-z][a-z-]*)"', self.html))
        self.assertEqual(states, set(STATES))
        self.assertEqual({record["label"] for record in self.transitions}, {"completed"})

    def test_the_pending_mark_uses_the_kit_spin_loop(self):
        self.assertIn('class="act-mark sketch-spin"><i data-glyph="turn"></i>', self.html)
        self.assertEqual(
            {record["animation"]: record["duration"] for record in self.transitions},
            {"sketch-spin": 800, "label-fade": 150},
        )
        self.assertEqual(
            {record["easing"] for record in self.transitions},
            {"linear", "ease-out"},
        )

    def test_the_words_fade_with_the_custom_motion_and_stop_for_reduced_motion(self):
        self.assertIn("@keyframes label-fade", self.html)
        self.assertIn("animation: label-fade 150ms ease-out both", self.html)
        self.assertIn("[data-sketch] .calm .act-mark { animation: none; }", self.html)
        self.assertRegex(
            self.html,
            r"@media \(prefers-reduced-motion: no-preference\) \{\s*\[data-sketch\] \.feedback:not\(\.calm\) \.fresh \{ animation: label-fade",
        )


if __name__ == "__main__":
    unittest.main()
