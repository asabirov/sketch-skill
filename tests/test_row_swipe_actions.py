import json
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).parents[1]
PATTERN = ROOT / "patterns" / "data" / "row-swipe-actions"
STATES = (
    "rest",
    "revealed",
    "action-menu",
    "revealed-end",
    "full-swipe",
    "deleted",
    "pointer",
    "touch",
    "touch-revealed",
    "empty",
    "error",
    "narrow-screen",
    "slow-network",
    "focus",
    "undone",
)
FILL_TIME = "160ms"
FILL_EASE = "cubic-bezier(0.2, 0.8, 0.2, 1)"


class RowSwipeActionsTests(unittest.TestCase):
    def setUp(self):
        self.html = (PATTERN / "sketch.html").read_text(encoding="utf-8")
        self.record = (PATTERN / "pattern.md").read_text(encoding="utf-8")
        self.transitions = json.loads((PATTERN / "transitions.json").read_text(encoding="utf-8"))

    def test_the_sketch_and_the_record_show_each_state(self):
        html_states = re.findall(r'<section[^>]*\bdata-state="([^"]+)"', self.html)
        self.assertEqual(sorted(html_states), sorted(STATES))
        states_text = self.record.split("## States", 1)[1].split("## Transitions", 1)[0]
        record_states = re.findall(r"^- `([^`]+)`", states_text, re.M)
        self.assertEqual(sorted(record_states), sorted(STATES))

    def test_the_first_action_grows_with_the_recorded_timing(self):
        self.assertIn(f"--fill-time: {FILL_TIME};", self.html)
        self.assertIn(f"--fill-ease: {FILL_EASE};", self.html)
        self.assertIn("160 ms", self.record)
        self.assertIn(FILL_EASE, self.record)
        for prop, element in (
            ("flex-grow", "the other actions"),
            ("opacity", "the other actions"),
            ("left", "the icon and the word of the first action"),
            ("transform", "the icon and the word of the first action"),
        ):
            with self.subTest(property=prop):
                entry = next(
                    (
                        item
                        for item in self.transitions
                        if item["label"] == "full-swipe"
                        and item["property"] == prop
                        and item["element"] == element
                    ),
                    None,
                )
                self.assertIsNotNone(entry)
                self.assertEqual(entry["duration"], 160)
                self.assertEqual(entry["easing"], FILL_EASE)
                self.assertEqual(entry["measurement"], "estimated")

    def test_no_action_disappears_in_one_frame(self):
        self.assertNotIn(".swipe-row.full .act:not(.first) { display: none; }", self.html)
        self.assertIn("transition: flex-grow var(--fill-time) var(--fill-ease)", self.html)


if __name__ == "__main__":
    unittest.main()
