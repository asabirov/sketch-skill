import importlib.util
import pathlib
import tempfile
import unittest


ROOT = pathlib.Path(__file__).parents[1]
LIBRARY = ROOT / "library"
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
        self.assertEqual([], self.module.check_variation_files(LIBRARY))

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


if __name__ == "__main__":
    unittest.main()
