import pathlib
import re
import unittest


ROOT = pathlib.Path(__file__).parents[1]
CATALOG = ROOT / "patterns" / "data" / "catalog"

# Each chrome variation of the catalog has its own file, except the first,
# which stays in sketch.html. A file keeps its own chrome template plus the
# shared layers and the shared base states. The owner removed the variation
# base, so view-tabs is the first layout.
FILES = {
    "view-tabs": "sketch.html",
    "display-panel": "sketch-display-panel.html",
    "side-list": "sketch-side-list.html",
}

CHROME = list(FILES)
LAYERS = ["layer_views", "layer_filter", "layer_sort", "layer_record", "part_order"]
STATES = ["card-view", "table-view", "board-view", "view-list", "filter-open",
          "filtered", "sort-open", "record-open", "no-match"]


class CatalogVariationTests(unittest.TestCase):
    def test_each_chrome_variation_has_its_own_file_and_template(self):
        for variation, filename in FILES.items():
            with self.subTest(variation=variation):
                text = (CATALOG / filename).read_text(encoding="utf-8")
                html_tag = re.search(r"<html\b[^>]*>", text).group(0)
                self.assertIn(f'data-variation="{variation}"', html_tag)
                self.assertIn(f'id="chrome_{variation}"', text)
                for other in CHROME:
                    if other != variation:
                        self.assertNotIn(f'id="chrome_{other}"', text)
                # The load call keeps the file's own variation.
                self.assertIn("set_variation(document.documentElement.dataset.variation);", text)

    def test_each_chrome_file_keeps_the_shared_layers_and_states(self):
        for filename in FILES.values():
            with self.subTest(filename=filename):
                text = (CATALOG / filename).read_text(encoding="utf-8")
                for layer in LAYERS:
                    self.assertIn(f'id="{layer}"', text)
                for state in STATES:
                    self.assertIn(f'data-state="{state}"', text)


if __name__ == "__main__":
    unittest.main()
