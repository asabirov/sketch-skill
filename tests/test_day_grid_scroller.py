import json
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).parents[1]
SCROLLER = ROOT / "library" / "content" / "day-grid-scroller"


class DayGridScrollerTest(unittest.TestCase):
    def test_record_lists_each_state_of_the_sketch(self):
        sketch = (SCROLLER / "sketch.html").read_text(encoding="utf-8")
        record = (SCROLLER / "pattern.md").read_text(encoding="utf-8")
        for state in ("newest", "oldest", "focused", "short"):
            with self.subTest(state=state):
                self.assertIn(f'data-state="{state}"', sketch)
                self.assertIn(f"- `{state}`:", record)

    def test_a_scroll_under_a_still_pointer_keeps_the_focused_day(self):
        # A key scrolls the grid under the pointer, and the browser then sends pointerenter.
        sketch = (SCROLLER / "sketch.html").read_text(encoding="utf-8")
        self.assertNotIn("pointerenter", sketch)
        self.assertIn("if (at === pointer) return;", sketch)

    def test_each_day_button_is_a_44_px_target_without_overlap(self):
        sketch = (SCROLLER / "sketch.html").read_text(encoding="utf-8")
        self.assertGreaterEqual(int(re.search(r"--cell: (\d+)px", sketch)[1]), 44)
        grid = re.search(r"\.day_grid \{([^}]*)\}", sketch)[1]
        self.assertIn("repeat(var(--cols), minmax(var(--cell),", grid)
        self.assertIn("repeat(7, var(--cell))", grid)
        self.assertNotIn("gap:", grid)

    def test_the_legend_shows_each_fill_step_and_no_list_follows_the_grid(self):
        sketch = (SCROLLER / "sketch.html").read_text(encoding="utf-8")
        legend = re.search(r'<div class="day_legend" aria-hidden="true">Less(.*?)More</div>', sketch)
        self.assertIsNotNone(legend)
        self.assertIn("level_ink.map((ink, level) =>", legend[1])
        self.assertIn('data-level="${level}" style="--level:${ink}"', legend[1])
        self.assertIn("[data-sketch] .day_cell::before, [data-sketch] .day_key {", sketch)
        self.assertNotIn("<h2>", sketch)
        self.assertNotIn("sketch-list", sketch)

    def test_no_transition_is_recorded(self):
        self.assertEqual(json.loads((SCROLLER / "transitions.json").read_text(encoding="utf-8")), [])
        self.assertNotIn("transition:", (SCROLLER / "sketch.html").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
