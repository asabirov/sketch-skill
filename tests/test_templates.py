import pathlib
import re
import unittest


ROOT = pathlib.Path(__file__).parents[1]
TEMPLATES = ROOT / "templates"
PATTERNS = ROOT / "patterns"
FLOWS = ROOT / "flows"


class TemplateListTests(unittest.TestCase):
    def test_gallery_lists_every_template(self):
        gallery = (ROOT / "assets" / "sketch-pages.html").read_text(encoding="utf-8")
        for page in sorted(TEMPLATES.glob("*/*/sketch.html")):
            with self.subTest(page=str(page.parent.relative_to(TEMPLATES))):
                self.assertIn(f"['{page.parent.parent.name}-{page.parent.name}',", gallery)

    def test_gallery_lists_every_pattern(self):
        gallery = (ROOT / "assets" / "sketch-pages.html").read_text(encoding="utf-8")
        for page in sorted(PATTERNS.glob("*/*/pattern.md")):
            name = f"{page.parent.parent.name}/{page.parent.name}"
            with self.subTest(pattern=name):
                self.assertIn(f"['{name}',", gallery)

    def test_gallery_lists_every_side_of_every_flow(self):
        gallery = (ROOT / "assets" / "sketch-pages.html").read_text(encoding="utf-8")
        for flow in sorted(FLOWS.glob("*/*/flow.md")):
            name = f"{flow.parent.parent.name}/{flow.parent.name}"
            with self.subTest(flow=name):
                self.assertIn(f"['{name}',", gallery)
                for side in sorted(flow.parent.glob("*.html")):
                    self.assertIn(f"['{side.stem}',", gallery)

    def test_render_orders_every_category(self):
        render = (ROOT / "docs" / "render.py").read_text(encoding="utf-8")
        order = re.findall(r'"([a-z-]+)"', re.search(r"CATEGORY_ORDER = \[(.*?)\]", render, re.S).group(1))
        self.assertEqual(sorted(order), sorted(p.name for p in TEMPLATES.iterdir() if p.is_dir()))


class ChartTemplateTests(unittest.TestCase):
    def test_each_chart_has_a_rule_page(self):
        for page in sorted((TEMPLATES / "chart").glob("*/sketch.html")):
            with self.subTest(page=page.parent.name):
                self.assertTrue((ROOT / "references" / "charts" / f"{page.parent.name}.md").is_file())

    def test_no_chart_scrolls(self):
        for page in sorted((TEMPLATES / "chart").glob("*/sketch.html")):
            with self.subTest(page=page.parent.name):
                self.assertNotRegex(page.read_text(encoding="utf-8"), r"overflow(-x)?\s*:\s*(auto|scroll)")


if __name__ == "__main__":
    unittest.main()
