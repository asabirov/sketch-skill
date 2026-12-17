import importlib.util
import pathlib
import tempfile
import unittest


ROOT = pathlib.Path(__file__).parents[1]
TEMPLATES = ROOT / "templates"
PATTERNS = ROOT / "patterns"
PROTOTYPES = ROOT / "prototypes"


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

    def test_gallery_lists_every_side_of_every_prototype(self):
        gallery = (ROOT / "assets" / "sketch-pages.html").read_text(encoding="utf-8")
        for prototype in sorted(PROTOTYPES.glob("*/*/prototype.md")):
            name = f"{prototype.parent.parent.name}/{prototype.parent.name}"
            with self.subTest(prototype=name):
                self.assertIn(f"['{name}',", gallery)
                for side in sorted(prototype.parent.glob("*.html")):
                    self.assertIn(f"['{side.stem}',", gallery)

    def test_render_indexes_every_category_folder(self):
        spec = importlib.util.spec_from_file_location("render", ROOT / "docs" / "render.py")
        render = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(render)
        with tempfile.TemporaryDirectory() as tmp:
            repo = pathlib.Path(tmp)
            (repo / "docs").mkdir()
            for category in ("zeta", "alpha"):
                page = repo / "templates" / category / "page" / "sketch.html"
                page.parent.mkdir(parents=True)
                page.write_text("<!-- Best for: a test -->\n<!-- Platforms: all -->\n<title>Screen: Variant</title>\n", encoding="utf-8")
            render.REPO = repo
            render.make_templates_md()
            index = (repo / "docs" / "templates.md").read_text(encoding="utf-8")
        self.assertIn("in 2 categories", index)
        self.assertLess(index.index("## Alpha"), index.index("## Zeta"))


class ChartTemplateTests(unittest.TestCase):
    def test_each_chart_has_a_rule_page(self):
        for page in sorted((TEMPLATES / "analytics").glob("chart-*/sketch.html")):
            with self.subTest(page=page.parent.name):
                chart = page.parent.name[len("chart-"):]
                self.assertTrue((ROOT / "references" / "charts" / f"{chart}.md").is_file())

    def test_no_chart_scrolls(self):
        for page in sorted((TEMPLATES / "analytics").glob("chart-*/sketch.html")):
            with self.subTest(page=page.parent.name):
                self.assertNotRegex(page.read_text(encoding="utf-8"), r"overflow(-x)?\s*:\s*(auto|scroll)")


if __name__ == "__main__":
    unittest.main()
