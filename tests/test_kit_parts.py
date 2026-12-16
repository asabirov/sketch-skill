import collections
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).parents[1]
ROOTS = ("patterns", "templates", "prototypes")
NEW_COMPONENT_RE = re.compile(r"New component:\s*([^\s.*]+)")


def record_files():
    for root in ROOTS:
        yield from sorted((ROOT / root).glob("*.html"))


def kit_classes():
    """The distinct .sketch-* classes defined in assets/sketch.css."""
    css = (ROOT / "assets" / "sketch.css").read_text(encoding="utf-8")
    return sorted(set(re.findall(r"\.(sketch-[A-Za-z0-9_-]+)", css)))


class MovedComponentsLeftNoRecordTest(unittest.TestCase):
    """Criterion 5 of #121.

    After the shared components moved into the kit, no record may still name a
    component of the kit in a `New component` block, and no component may stay
    behind in 3 or more records. Each failure names the record and the class.
    """

    def setUp(self):
        self.kit = set(kit_classes())

    def remaining_components(self):
        """Map of class name -> sorted record files that still name it."""
        found = collections.defaultdict(list)
        for path in record_files():
            text = path.read_text(encoding="utf-8")
            # Only the record's own <style> blocks; the inlined kit is not a record copy.
            for m in re.finditer(r"<style\b([^>]*)>(.*?)</style\s*>", text, re.DOTALL):
                if "data-sketch-kit" in m.group(1):
                    continue
                for name in NEW_COMPONENT_RE.findall(m.group(2)):
                    found[name].append(str(path.relative_to(ROOT)))
        return found

    def test_no_remaining_component_names_a_kit_class(self):
        for name, files in self.remaining_components().items():
            with self.subTest(class_=name):
                self.assertNotIn(name, self.kit, f"{name} is in the kit but {files[0]} still defines it")

    def test_no_remaining_component_spans_three_records(self):
        for name, files in self.remaining_components().items():
            with self.subTest(class_=name):
                self.assertLess(len(files), 3, f"{name} still lives in {len(files)} records: {files}")


if __name__ == "__main__":
    unittest.main()
