import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def noun(count, singular, plural):
    return f"{count} {singular}" if count == 1 else f"{count} {plural}"


def names(root, marker):
    """Return the sorted category/name of each folder in a root that holds a record."""
    return sorted(f"{p.parent.parent.name}/{p.parent.name}" for p in (ROOT / root).glob(f"*/*/{marker}"))


def categories(listed):
    return sorted({name.split("/")[0] for name in listed})


class PatternIndexTest(unittest.TestCase):
    def setUp(self):
        self.patterns = names("patterns", "pattern.md")
        self.categories = categories(self.patterns)

    def test_index_lists_each_pattern(self):
        listed = sorted(re.findall(r"\]\(\.\./patterns/([\w-]+/[\w-]+)/\)", read("docs/library.md")))
        self.assertEqual(listed, self.patterns)

    def test_counts_match(self):
        sentence = f"The library has {len(self.patterns)} patterns in {len(self.categories)} categories."
        for doc in ("docs/library.md", "README.md"):
            with self.subTest(doc=doc):
                self.assertIn(sentence, read(doc))

    def test_readme_counts_each_category(self):
        section = read("README.md").split("## Pattern library", 1)[1].split("\n## ", 1)[0]
        rows = dict(re.findall(r"^\| ([A-Z][\w -]*) \| (\d+) \|", section, re.M))
        expected = {c.capitalize(): str(sum(1 for p in self.patterns if p.startswith(f"{c}/"))) for c in self.categories}
        self.assertEqual(rows, expected)


class TemplateIndexTest(unittest.TestCase):
    def setUp(self):
        self.templates = names("templates", "sketch.html")
        self.categories = categories(self.templates)

    def test_index_lists_each_template(self):
        listed = sorted(re.findall(r'href="\.\./templates/([\w-]+/[\w-]+)/sketch\.html"', read("docs/templates.md")))
        self.assertEqual(listed, self.templates)

    def test_counts_match(self):
        total = len(self.templates)
        self.assertIn(f"The skill has {total} page templates in {len(self.categories)} categories.", read("docs/templates.md"))
        self.assertIn(f"the {total} categorized templates", read("SKILL.md"))
        self.assertIn(f"one of its {total} templates", read("README.md"))

    def test_readme_counts_each_category(self):
        section = read("README.md").split("## Template categories", 1)[1].split("\n## ", 1)[0]
        rows = [(label, int(count)) for label, count in re.findall(r"^\| ([A-Z][\w -]*) \| (\d+) \|", section, re.M)]
        expected = {c: sum(1 for t in self.templates if t.startswith(f"{c}/")) for c in self.categories}
        self.assertEqual({label.lower().replace(" ", "-"): count for label, count in rows}, expected)


class FlowIndexTest(unittest.TestCase):
    def setUp(self):
        self.flows = names("flows", "flow.md")
        self.categories = categories(self.flows)

    def test_index_lists_each_flow(self):
        listed = sorted(re.findall(r"\]\(\.\./flows/([\w-]+/[\w-]+)/\)", read("docs/flows.md")))
        self.assertEqual(listed, self.flows)

    def test_counts_match(self):
        flows = noun(len(self.flows), "flow", "flows")
        categories = noun(len(self.categories), "category", "categories")
        sentence = f"The library has {flows} in {categories}."
        for doc in ("docs/flows.md", "README.md"):
            with self.subTest(doc=doc):
                self.assertIn(sentence, read(doc))

    def test_index_names_each_side_of_each_flow(self):
        index = read("docs/flows.md")
        for flow in self.flows:
            for page in sorted((ROOT / "flows" / flow).glob("*.html")):
                with self.subTest(flow=flow, side=page.name):
                    self.assertIn(f"`flows/{flow}/{page.name}`", index)


class EveryRecordIsIndexedTest(unittest.TestCase):
    """A record in any of the 3 roots is missing from its index when this test fails.

    A root is a folder with {category}/{name}/ folders. A record is one such
    folder that holds a file, so a folder with no pattern.md, no sketch.html
    or no flow.md still counts and fails here.
    """

    INDEX = {
        "patterns": ("docs/library.md", "../patterns/{name}/"),
        "templates": ("docs/templates.md", "../templates/{name}/sketch.html"),
        "flows": ("docs/flows.md", "../flows/{name}/"),
    }

    def test_each_record_folder_is_in_its_index(self):
        for root, (index, link) in self.INDEX.items():
            text = read(index)
            folders = sorted(
                f"{p.parent.name}/{p.name}"
                for p in (ROOT / root).glob("*/*")
                if p.is_dir()
            )
            self.assertTrue(folders, f"{root} has no record")
            for name in folders:
                with self.subTest(root=root, record=name):
                    self.assertIn(link.format(name=name), text)

    def test_each_root_has_category_folders_only(self):
        for root in self.INDEX:
            for entry in sorted((ROOT / root).iterdir()):
                with self.subTest(root=root, entry=entry.name):
                    self.assertTrue(entry.is_dir())


if __name__ == "__main__":
    unittest.main()
