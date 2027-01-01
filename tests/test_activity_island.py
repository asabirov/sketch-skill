import json
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).parents[1]
PATTERN = ROOT / "patterns" / "notices" / "activity-island"
RECORD = PATTERN / "pattern.md"
SKETCH = PATTERN / "sketch.html"
TRANSITIONS = PATTERN / "transitions.json"

STATES = (
    "default",
    "compact",
    "timer",
    "music",
    "error",
    "long-text",
    "narrow-screen",
    "focus",
    "reduced-motion",
    "second-activity",
)


class ActivityIslandPatternTest(unittest.TestCase):
    def test_record_and_sketch_hold_each_state(self):
        recorded = re.findall(r"^- `([a-z0-9-]+)`: ", RECORD.read_text(encoding="utf-8"), re.M)
        self.assertEqual(recorded, list(STATES))
        drawn = re.findall(r'<section data-state="([a-z0-9-]+)"', SKETCH.read_text(encoding="utf-8"))
        self.assertEqual(drawn, list(STATES))

    def test_transitions_name_states_and_motions_of_the_sketch(self):
        sketch = SKETCH.read_text(encoding="utf-8")
        records = json.loads(TRANSITIONS.read_text(encoding="utf-8"))
        self.assertEqual({record["label"] for record in records}, {"default", "compact", "timer", "music"})
        motions = {(record["label"], record["animation"], record["delay"]) for record in records}
        for label in ("default", "compact", "timer", "music"):
            self.assertIn((label, "island-size", 0), motions)
            self.assertIn((label, "island-pop", 0), motions)
            self.assertIn((label, "island-show", 0), motions)
        self.assertEqual(
            sorted(record["delay"] for record in records if record["animation"] == "bar-beat"),
            [0, 90, 180, 270],
        )
        for record in records:
            with self.subTest(label=record["label"], animation=record["animation"]):
                self.assertIn(record["label"], STATES)
                self.assertIn(f"@keyframes {record['animation']}", sketch)
                self.assertIn(f"{record['duration']}ms", sketch)
                if record["delay"]:
                    self.assertIn(f"animation-delay: {record['delay']}ms", sketch)
                if record["reduced_motion_duration"]:
                    self.assertIn(f"{record['reduced_motion_duration']}ms", sketch)

    def test_sketch_has_accessible_names_and_reduced_motion(self):
        sketch = SKETCH.read_text(encoding="utf-8")
        self.assertIn('aria-label="Decline"', sketch)
        self.assertIn('aria-label="Accept"', sketch)
        self.assertIn('role="group"', sketch)
        self.assertIn('role="status"', sketch)
        self.assertIn('aria-hidden="true"', sketch)
        self.assertIn("animation: island-fade 150ms", sketch)
        self.assertIn("@media (prefers-reduced-motion: no-preference)", sketch)


if __name__ == "__main__":
    unittest.main()
