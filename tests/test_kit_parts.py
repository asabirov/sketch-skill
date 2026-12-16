import collections
import pathlib
import re
import unittest
import tempfile
from unittest.mock import patch

ROOT = pathlib.Path(__file__).parents[1]
ROOTS = ("patterns", "templates", "prototypes")
NEW_COMPONENT_RE = re.compile(r"New component:\s*([^\s.*]+)")


def record_files():
    for root in ROOTS:
        yield from sorted((ROOT / root).rglob("*.html"))


def kit_classes():
    css = (ROOT / "assets" / "sketch.css").read_text(encoding="utf-8")
    return sorted(set(re.findall(r"\.(sketch-[A-Za-z0-9_-]+)", css)))


class MovedComponentsLeftNoRecordTest(unittest.TestCase):

    def setUp(self):
        self.kit = set(kit_classes())

    def remaining_components(self):
        found = collections.defaultdict(set)
        for path in record_files():
            text = path.read_text(encoding="utf-8")
            if "data-sketch-kit" in text:
                continue
            for m in re.finditer(r"<style\b([^>]*)>(.*?)</style\s*>", text, re.DOTALL):
                for name in NEW_COMPONENT_RE.findall(m.group(2)):
                    found[name].add(str(path.parent.relative_to(ROOT)))
        return found

    def test_no_remaining_component_names_a_kit_class(self):
        for name, files in self.remaining_components().items():
            with self.subTest(class_=name):
                self.assertNotIn(name, self.kit, f"{name} is in the kit but {sorted(files)[0]} still defines it")

    def test_no_remaining_component_spans_three_records(self):
        for name, files in self.remaining_components().items():
            with self.subTest(class_=name):
                self.assertLess(len(files), 3, f"{name} still lives in {len(files)} records: {files}")


class ComponentDiscoveryTest(unittest.TestCase):
    def test_nested_records_reject_kit_and_shared_components(self):
        with tempfile.TemporaryDirectory() as folder:
            root = pathlib.Path(folder)
            (root / "assets").mkdir()
            (root / "assets/sketch.css").write_text(".sketch-button { color: black; }")
            for index, name in enumerate(ROOTS):
                record = root / name / "category" / "record"
                record.mkdir(parents=True)
                component = "sketch-button" if index == 0 else "sketch-local"
                (record / "sketch.html").write_text(
                    f"<style>/* New component: {component}. */</style>"
                )
            with patch(__name__ + ".ROOT", root):
                check = MovedComponentsLeftNoRecordTest()
                check.setUp()
                self.assertEqual(len(list(record_files())), 3)
                with self.assertRaises(AssertionError):
                    check.test_no_remaining_component_names_a_kit_class()
                first = root / "patterns/category/record/sketch.html"
                first.write_text("<style>/* New component: sketch-local. */</style>")
                with self.assertRaises(AssertionError):
                    check.test_no_remaining_component_spans_three_records()
                first.unlink()
                check.test_no_remaining_component_names_a_kit_class()
                check.test_no_remaining_component_spans_three_records()


if __name__ == "__main__":
    unittest.main()
