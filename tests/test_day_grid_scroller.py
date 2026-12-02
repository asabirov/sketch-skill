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
        for state in ("newest", "oldest", "focused", "short", "hover"):
            with self.subTest(state=state):
                self.assertIn(f'data-state="{state}"', sketch)
                self.assertIn(f"- `{state}`:", record)

    def test_the_sample_content_fits_any_product_with_a_daily_count(self):
        sketch = (SCROLLER / "sketch.html").read_text(encoding="utf-8")
        self.assertIn('<header class="sketch-bar"><strong>App</strong></header>', sketch)
        self.assertIn("<h1>Activity</h1>", sketch)
        self.assertIn("events in the last ${weeks} weeks", sketch)
        self.assertNotIn("issue", sketch.lower())

    def test_the_hint_is_drawn_only_and_a_day_has_no_action(self):
        sketch = (SCROLLER / "sketch.html").read_text(encoding="utf-8")
        self.assertIn('data-state="hover" data-weeks="52" data-opens="hover"', sketch)
        # A state opens after its focus listener exists, so the state `focused` opens with its hint.
        self.assertLess(sketch.index("grid.addEventListener('focusin'"), sketch.index("if (box.clientWidth > 0) { shown = true; open(); }"))
        # A day is not a button and has no click action.
        self.assertNotIn("addEventListener('click'", sketch)
        self.assertNotIn("<button", sketch)
        self.assertIn('<span class="day_cell" role="img" tabindex="-1"', sketch)
        # The name of the day gives the text to assistive technology, so the drawn hint is hidden.
        self.assertIn('<div class="day_tip" aria-hidden="true" hidden></div>', sketch)
        self.assertNotIn("aria-live", sketch)

    def test_the_block_of_the_hint_is_never_wider_than_the_screen(self):
        sketch = (SCROLLER / "sketch.html").read_text(encoding="utf-8")
        frame = re.search(r"\.day_frame \{([^}]*)\}", sketch)[1]
        self.assertIn("position: relative;", frame)
        self.assertIn("max-width: 100%;", frame)

    def test_each_day_is_a_44_px_target_without_overlap(self):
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
        self.assertNotIn("day_readout", sketch)

    def test_no_transition_is_recorded(self):
        self.assertEqual(json.loads((SCROLLER / "transitions.json").read_text(encoding="utf-8")), [])
        self.assertNotIn("transition:", (SCROLLER / "sketch.html").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
