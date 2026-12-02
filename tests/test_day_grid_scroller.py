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
        for state in ("newest", "oldest", "focused", "short", "tooltip"):
            with self.subTest(state=state):
                self.assertIn(f'data-state="{state}"', sketch)
                self.assertIn(f"- `{state}`:", record)

    def test_the_sample_content_fits_any_product_with_a_daily_count(self):
        sketch = (SCROLLER / "sketch.html").read_text(encoding="utf-8")
        self.assertIn('<header class="sketch-bar"><strong>App</strong></header>', sketch)
        self.assertIn("<h1>Activity</h1>", sketch)
        self.assertIn("events in the last ${weeks} weeks", sketch)
        self.assertNotIn("issue", sketch.lower())

    def test_a_click_opens_the_tooltip_and_escape_or_a_press_outside_closes_it(self):
        sketch = (SCROLLER / "sketch.html").read_text(encoding="utf-8")
        self.assertIn('data-state="tooltip" data-weeks="52" data-opens="tooltip"', sketch)
        self.assertIn("if (section.dataset.opens === 'tooltip') open_tip(last);", sketch)
        # A button gets a click from a tap, Enter and Space, and focus stays on the day.
        self.assertIn("cell.addEventListener('click', () => { focus_cell(cell); open_tip(cell); });", sketch)
        self.assertIn("if (tip_cell && !event.target.closest?.('.day_cell')) close_tip();", sketch)
        self.assertIn("if (tip_cell && event.key === 'Escape') close_tip();", sketch)
        # The live region says the text once, and the drawn tooltip is not read again.
        self.assertIn('<div class="day_tip" aria-hidden="true" hidden></div>', sketch)
        self.assertIn('<p class="day_said" aria-live="polite"></p>', sketch)
        self.assertIn("said.textContent = tip.textContent;", sketch)

    def test_the_tooltip_stays_inside_the_block_and_points_at_its_day(self):
        sketch = (SCROLLER / "sketch.html").read_text(encoding="utf-8")
        frame = re.search(r"\.day_frame \{([^}]*)\}", sketch)[1]
        self.assertIn("position: relative;", frame)
        self.assertIn("max-width: 100%;", frame)
        self.assertIn("const left = Math.min(area.width - tip.offsetWidth, Math.max(0, middle - area.left - tip.offsetWidth / 2));", sketch)
        self.assertIn("const below = day.top + 4 - area.top < tip.offsetHeight + arrow / 2;", sketch)
        self.assertIn("Math.min(tip.offsetWidth - arrow, Math.max(arrow, middle - area.left - left))", sketch)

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
        self.assertNotIn("day_readout", sketch)

    def test_no_transition_is_recorded(self):
        self.assertEqual(json.loads((SCROLLER / "transitions.json").read_text(encoding="utf-8")), [])
        self.assertNotIn("transition:", (SCROLLER / "sketch.html").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
