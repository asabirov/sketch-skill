import pathlib
import unittest

ROOT = pathlib.Path(__file__).parents[1]
PAGER = ROOT / "patterns" / "data" / "table-pager"


class TablePagerTest(unittest.TestCase):
    def test_sketch_draws_no_end_line(self):
        sketch = (PAGER / "sketch.html").read_text(encoding="utf-8")
        self.assertNotIn("End of the list", sketch)
        self.assertNotIn("ledger_end", sketch)
        self.assertNotIn("tfoot", sketch)

    def test_record_does_not_name_the_end_line(self):
        record = (PAGER / "pattern.md").read_text(encoding="utf-8")
        self.assertNotIn("End of the list", record)
        self.assertNotIn("end line", record)

    def test_changelog_describes_the_current_pager(self):
        changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        line = next(line for line in changelog.splitlines() if "data/table-pager" in line)
        self.assertIn("total", line)
        self.assertIn("Previous page", line)
        self.assertIn("Next page", line)
        self.assertIn("First page", line)
        self.assertIn("Last page", line)
        self.assertNotIn("range", line)
        self.assertNotIn("end line", line)


if __name__ == "__main__":
    unittest.main()
