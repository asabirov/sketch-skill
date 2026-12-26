import json
import pathlib
import re
import subprocess
import unittest

ROOT = pathlib.Path(__file__).parents[1]
BEFORE_CATEGORY_MOVES = "408e608"
PLATFORMS = ("mobile app", "desktop app", "web", "all")
PLATFORM_VALUE = "|".join(PLATFORMS)


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def noun(count, singular, plural):
    return f"{count} {singular}" if count == 1 else f"{count} {plural}"


def names(root, marker):
    """Return the sorted category/name of each folder in a root that holds a record."""
    return sorted(f"{p.parent.parent.name}/{p.parent.name}" for p in (ROOT / root).glob(f"*/*/{marker}"))


def categories(listed):
    return sorted({name.split("/")[0] for name in listed})


def record_platform(root, marker, name):
    """Return the Platforms value of one record folder."""
    text = (ROOT / root / name / marker).read_text(encoding="utf-8")
    if marker == "sketch.html":
        return re.search(r"<!--\s*Platforms:\s*(.+?)-->", text).group(1).strip()
    return re.search(r"(?m)^Platforms:\s*(.+)$", text).group(1).strip()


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

    def test_library_rows_hold_each_pattern_best_for_line(self):
        index = read("docs/library.md")
        for pattern in self.patterns:
            with self.subTest(pattern=pattern):
                row = re.search(
                    rf"^\| \[`{re.escape(pattern)}`\]\(\.\./patterns/{re.escape(pattern)}/\) \| (.+) \| ({PLATFORM_VALUE}) \|$",
                    index, re.M,
                )
                self.assertIsNotNone(row, "no library row")
                record = (ROOT / "patterns" / pattern / "pattern.md").read_text(encoding="utf-8")
                best_for = re.search(r"(?m)^Best for:\s*(.*)$", record)
                self.assertIsNotNone(best_for, "no Best for line")
                self.assertEqual(row.group(1), best_for.group(1))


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


class PrototypeIndexTest(unittest.TestCase):
    def setUp(self):
        self.prototypes = names("prototypes", "prototype.md")
        self.categories = categories(self.prototypes)

    def test_index_lists_each_prototype(self):
        listed = sorted(re.findall(r"\]\(\.\./prototypes/([\w-]+/[\w-]+)/\)", read("docs/prototypes.md")))
        self.assertEqual(listed, self.prototypes)

    def test_counts_match(self):
        prototypes = noun(len(self.prototypes), "prototype", "prototypes")
        categories = noun(len(self.categories), "category", "categories")
        sentence = f"The library has {prototypes} in {categories}."
        for doc in ("docs/prototypes.md", "README.md"):
            with self.subTest(doc=doc):
                self.assertIn(sentence, read(doc))

    def test_index_names_each_side_of_each_prototype(self):
        index = read("docs/prototypes.md")
        for prototype in self.prototypes:
            for page in sorted((ROOT / "prototypes" / prototype).glob("*.html")):
                with self.subTest(prototype=prototype, side=page.name):
                    self.assertIn(f"`prototypes/{prototype}/{page.name}`", index)


class PlatformIndexTest(unittest.TestCase):
    """A record whose index shows no platform, or a different one, fails here.

    Each library row in docs/library.md holds a Platforms cell. Each entry in
    docs/templates.md and each row in docs/prototypes.md shows the platform of
    its record, which must match the record's Platforms line.
    """

    def setUp(self):
        self.patterns = names("patterns", "pattern.md")
        self.templates = names("templates", "sketch.html")
        self.prototypes = names("prototypes", "prototype.md")

    def test_library_rows_show_each_pattern_platform(self):
        index = read("docs/library.md")
        for pattern in self.patterns:
            match = re.search(
                rf"^\| \[`{re.escape(pattern)}`\]\(\.\./patterns/{re.escape(pattern)}/\) \| .* \| ({PLATFORM_VALUE}) \|$",
                index, re.M,
            )
            with self.subTest(pattern=pattern):
                self.assertIsNotNone(match, "no Platforms cell in the library row")
                self.assertEqual(match.group(1), record_platform("patterns", "pattern.md", pattern))

    def test_template_index_shows_each_template_platform(self):
        index = read("docs/templates.md")
        for template in self.templates:
            match = re.search(
                rf"Platforms: ({PLATFORM_VALUE})<br><a href=\"\.\./templates/{re.escape(template)}/sketch\.html\"",
                index,
            )
            with self.subTest(template=template):
                self.assertIsNotNone(match, "no platform shown for the template")
                self.assertEqual(match.group(1), record_platform("templates", "sketch.html", template))

    def test_prototype_rows_show_each_prototype_platform(self):
        index = read("docs/prototypes.md")
        for prototype in self.prototypes:
            match = re.search(
                rf"^\| \[`{re.escape(prototype)}`\]\(\.\./prototypes/{re.escape(prototype)}/\) \| .* \| ({PLATFORM_VALUE}) \|$",
                index, re.M,
            )
            with self.subTest(prototype=prototype):
                self.assertIsNotNone(match, "no Platforms cell in the prototype row")
                self.assertEqual(match.group(1), record_platform("prototypes", "prototype.md", prototype))


class EveryRecordIsIndexedTest(unittest.TestCase):
    """A record in any of the 3 roots is missing from its index when this test fails.

    A root is a folder with {category}/{name}/ folders. A record is one such
    folder that holds a file, so a folder with no pattern.md, no sketch.html
    or no prototype.md still counts and fails here.
    """

    INDEX = {
        "patterns": ("docs/library.md", "../patterns/{name}/"),
        "templates": ("docs/templates.md", "../templates/{name}/sketch.html"),
        "prototypes": ("docs/prototypes.md", "../prototypes/{name}/"),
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


class OneCategoryListTest(unittest.TestCase):
    """The category folders of patterns are the only category list.

    A template or a prototype that sits in a category with no pattern folder
    fails here, so templates and prototypes use only the pattern categories.
    """

    def categories(self, root):
        return sorted(p.name for p in (ROOT / root).iterdir() if p.is_dir())

    def test_template_categories_are_pattern_categories(self):
        pattern_categories = set(self.categories("patterns"))
        for name in self.categories("templates"):
            with self.subTest(root="templates", category=name):
                self.assertIn(name, pattern_categories)

    def test_prototype_categories_are_pattern_categories(self):
        pattern_categories = set(self.categories("patterns"))
        for name in self.categories("prototypes"):
            with self.subTest(root="prototypes", category=name):
                self.assertIn(name, pattern_categories)


class NameMapTest(unittest.TestCase):
    def folders_at(self, commit):
        result = subprocess.run(
            ["git", "-C", str(ROOT), "ls-tree", "-r", "--name-only", commit, "--", "templates", "prototypes"],
            capture_output=True,
            text=True,
        )
        if result.returncode != 0:
            self.skipTest(f"git history of {commit} is not available here")
        return sorted({"/".join(path.split("/")[:3]) for path in result.stdout.splitlines()})

    def test_each_moved_record_folder_maps_to_its_current_folder(self):
        name_map = json.loads(read("scripts/name_map.json"))
        for old in self.folders_at(BEFORE_CATEGORY_MOVES):
            if (ROOT / old).is_dir():
                continue
            with self.subTest(record=old):
                new = name_map["paths"].get(old)
                self.assertIsNotNone(new)
                self.assertTrue((ROOT / new).is_dir())
                root, _, name = old.partition("/")
                if root == "templates":
                    self.assertEqual(f"templates/{name_map['templates'].get(name)}", new)


if __name__ == "__main__":
    unittest.main()
