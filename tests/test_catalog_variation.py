import pathlib
import re
import unittest


ROOT = pathlib.Path(__file__).parents[1]
CATALOG = ROOT / "library" / "data" / "catalog" / "sketch.html"

# The 4 catalog patterns merged into one folder. One sketch shows all 4
# variations, and the kit's shared switch chooses the active one.
VARIATIONS = ["base", "view-tabs", "display-panel", "side-list"]


class CatalogVariationTests(unittest.TestCase):
    def test_each_catalog_variation_has_a_template(self):
        text = CATALOG.read_text(encoding="utf-8")
        html_tag = re.search(r"<html\b[^>]*>", text).group(0)
        self.assertIn('data-variation="base"', html_tag)
        for variation in VARIATIONS:
            with self.subTest(variation=variation):
                self.assertIn(f'id="chrome_{variation}"', text)
        # The load call keeps the file's own variation, and the kit's shared
        # switch (section 1.3) calls set_variation with the chosen one.
        self.assertIn("set_variation(document.documentElement.dataset.variation);", text)


if __name__ == "__main__":
    unittest.main()
