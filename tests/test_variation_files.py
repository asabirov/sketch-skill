import importlib.util
import pathlib
import tempfile
import unittest


ROOT = pathlib.Path(__file__).parents[1]
PATTERNS = ROOT / "patterns"
SCRIPT = ROOT / "scripts" / "check_library.py"


def load_module():
    spec = importlib.util.spec_from_file_location("check_library", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class VariationFilesTest(unittest.TestCase):
    """Each state-owning variation has its own sketch file, and a file holds
    only the states of its variation."""

    def setUp(self):
        self.module = load_module()

    def test_library_variation_files_are_consistent(self):
        self.assertEqual([], self.module.check_variation_files(PATTERNS))

    def test_a_file_naming_no_variation_is_flagged(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            pattern = root / "data" / "empty-state"
            pattern.mkdir(parents=True)
            (pattern / "pattern.md").write_text(
                "## Variations\n\n- `plain`: one form. States: `plain`.\n\n"
                "- `create-row`: another form. States: `create-row`.\n", encoding="utf-8")
            (pattern / "sketch.html").write_text(
                '<body><section data-state="plain"></section></body>', encoding="utf-8")
            (pattern / "sketch-ghost.html").write_text(
                '<body><section data-state="ghost"></section></body>', encoding="utf-8")
            findings = self.module.check_variation_files(root)
        self.assertTrue(any("names no variation" in finding for finding in findings))

    def test_a_state_in_two_files_is_flagged(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            pattern = root / "data" / "empty-state"
            pattern.mkdir(parents=True)
            (pattern / "pattern.md").write_text(
                "## Variations\n\n- `plain`: one form. States: `plain`.\n\n"
                "- `create-row`: another form. States: `create-row`.\n", encoding="utf-8")
            (pattern / "sketch.html").write_text(
                '<body><section data-state="plain"></section></body>', encoding="utf-8")
            (pattern / "sketch-create-row.html").write_text(
                '<body><section data-state="plain"></section></body>', encoding="utf-8")
            findings = self.module.check_variation_files(root)
        self.assertTrue(any("is in both" in finding for finding in findings))

    def test_a_state_of_another_variation_is_flagged(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            pattern = root / "data" / "empty-state"
            pattern.mkdir(parents=True)
            (pattern / "pattern.md").write_text(
                "## Variations\n\n- `plain`: one form. States: `plain`.\n\n"
                "- `create-row`: another form. States: `create-row`.\n", encoding="utf-8")
            (pattern / "sketch.html").write_text(
                '<body><section data-state="plain"></section></body>', encoding="utf-8")
            (pattern / "sketch-create-row.html").write_text(
                '<body><section data-state="plain"></section></body>', encoding="utf-8")
            findings = self.module.check_variation_files(root)
        self.assertTrue(any("holds state" in finding for finding in findings))

    def test_a_required_file_that_is_deleted_is_flagged(self):
        # The record requires a file even when its states are gone. A deleted
        # file must fail the check.
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            pattern = root / "data" / "empty-state"
            pattern.mkdir(parents=True)
            (pattern / "pattern.md").write_text(
                "## Variations\n\n- `plain`: one form. States: `plain`. File: sketch.html.\n\n"
                "- `filtered`: another form. States: `filtered`. File: sketch-filtered.html.\n",
                encoding="utf-8")
            (pattern / "sketch.html").write_text(
                '<body><section data-state="plain"></section></body>', encoding="utf-8")
            findings = self.module.check_variation_files(root)
        self.assertTrue(any("which is missing" in finding for finding in findings))

    def test_a_variation_without_a_file_line_is_flagged(self):
        # A recorded variation with no File line names no file. The checker
        # must not pass it, even when no stray file hints at the gap.
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            pattern = root / "data" / "empty-state"
            pattern.mkdir(parents=True)
            (pattern / "pattern.md").write_text(
                "## Variations\n\n- `plain`: one form. States: `plain`. File: sketch.html.\n\n"
                "- `grouped`: another form. States: `grouped`.\n", encoding="utf-8")
            (pattern / "sketch.html").write_text(
                '<body><section data-state="plain"></section></body>', encoding="utf-8")
            findings = self.module.check_variation_files(root)
        self.assertTrue(any("has no File line" in finding for finding in findings))

    def test_an_extra_file_without_variations_is_flagged(self):
        # A pattern with no Variations section has one sketch.html only.
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            pattern = root / "data" / "sample"
            pattern.mkdir(parents=True)
            (pattern / "pattern.md").write_text(
                "## Notes\n\nA pattern with no variations.\n", encoding="utf-8")
            (pattern / "sketch.html").write_text(
                '<body><section data-state="sample"></section></body>', encoding="utf-8")
            (pattern / "sketch-extra.html").write_text(
                '<body><section data-state="extra"></section></body>', encoding="utf-8")
            findings = self.module.check_variation_files(root)
        self.assertTrue(any("no variations" in finding for finding in findings))


if __name__ == "__main__":
    unittest.main()
