import json
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).parents[1]
PATTERN = ROOT / "patterns" / "data" / "hold-to-confirm"
SKETCH = PATTERN / "sketch.html"
TRANSITIONS = PATTERN / "transitions.json"
RECORD = PATTERN / "pattern.md"

STATES = (
    "default",
    "holding",
    "completed",
    "cancelled",
    "error",
    "slow-network",
    "focus",
    "reduced-motion",
)


class HoldToConfirmTests(unittest.TestCase):
    def setUp(self):
        self.html = SKETCH.read_text(encoding="utf-8")
        self.record = RECORD.read_text(encoding="utf-8")
        self.transitions = json.loads(TRANSITIONS.read_text(encoding="utf-8"))

    def test_the_sketch_has_each_state_of_the_issue_and_the_record(self):
        states = set(re.findall(r'data-state="([a-z0-9-]+)"', self.html))
        self.assertEqual(states, set(STATES))
        for state in STATES:
            with self.subTest(state=state):
                self.assertIn(f"`{state}`", self.record)

    def test_the_hold_and_rewind_match_the_transition_record(self):
        by_label = {entry["label"]: entry for entry in self.transitions}
        self.assertEqual(set(by_label), {"holding", "cancelled"})
        hold = by_label["holding"]
        self.assertEqual(
            (hold["animation"], hold["duration"], hold["delay"], hold["easing"]),
            ("hold-fill", 1200, 0, "linear"),
        )
        rewind = by_label["cancelled"]
        self.assertEqual(
            (rewind["animation"], rewind["duration"], rewind["delay"], rewind["easing"]),
            ("hold-rewind", 260, 0, "cubic-bezier(0.165, 0.84, 0.44, 1)"),
        )
        self.assertIn("animation: hold-fill 1200ms linear both;", self.html)
        self.assertIn(
            "animation: hold-rewind 260ms cubic-bezier(0.165, 0.84, 0.44, 1) both;",
            self.html,
        )

    def test_the_hold_moves_use_the_recorded_durations_and_kit_spring(self):
        self.assertIn(
            "animation: label-morph 320ms var(--sketch-motion-spring-easing) both;",
            self.html,
        )
        self.assertIn(
            "@media (prefers-reduced-motion: no-preference) {\n"
            "    [data-sketch] .hold.fresh:not(.calm) :is(.hold-face, .hold-words) { animation: label-fade 150ms ease-out both; }\n"
            "    [data-sketch] .hold-button { transition: transform 120ms cubic-bezier(0.23, 1, 0.32, 1); }\n",
            self.html,
        )
        self.assertIn(
            ".hold:not(.calm) .hold-button.pressed { transform: scale(0.97); }",
            self.html,
        )

    def test_the_interaction_uses_the_recorded_hold_time_and_leave_distance(self):
        self.assertIn("const hold_ms = 1200;", self.html)
        self.assertIn("const leave = 24;", self.html)
        self.assertIn("event.key !== ' ' && event.key !== 'Enter'", self.html)
        self.assertIn('aria-describedby="hold-hint"', self.html)
        self.assertIn('role="status"', self.html)


if __name__ == "__main__":
    unittest.main()
