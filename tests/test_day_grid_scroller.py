import json
import pathlib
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

    def test_no_transition_is_recorded(self):
        self.assertEqual(json.loads((SCROLLER / "transitions.json").read_text(encoding="utf-8")), [])
        self.assertNotIn("transition:", (SCROLLER / "sketch.html").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
