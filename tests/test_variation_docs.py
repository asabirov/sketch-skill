import importlib.util
import pathlib
import re
import unittest


ROOT = pathlib.Path(__file__).parents[1]
PATTERNS = ROOT / "patterns"
SCRIPT = ROOT / "scripts" / "check_library.py"

FILE_RE = re.compile(r"File:\s*(sketch[a-z0-9.-]*\.html)")


def load_module():
    spec = importlib.util.spec_from_file_location("check_library", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def variation_section(md_text):
    """Return the text of the ## Variations section."""
    m = re.search(r"^## Variations\s*$", md_text, re.M)
    if not m:
        return ""
    rest = md_text[m.end():]
    n = re.search(r"^## ", rest, re.M)
    return rest[:n.start()] if n else rest


class VariationDocsTest(unittest.TestCase):
    """Each variation names the file that draws it.

    A state-owning variation has a File line in its Variations section, and
    the named file exists and holds the states of that variation.
    """

    def setUp(self):
        self.module = load_module()

    def test_each_state_owning_variation_names_its_file(self):
        missing = []
        for pattern_md in sorted(PATTERNS.glob("*/*/pattern.md")):
            pattern = pattern_md.parent
            text = pattern_md.read_text(encoding="utf-8")
            names = self.module.variation_names(text)
            section = variation_section(text)
            named = set(FILE_RE.findall(section))
            sketch_states = {}
            for path in sorted(pattern.glob("sketch*.html")):
                sketch_states[path.name] = self.module.state_ids(path.read_text(encoding="utf-8"))
            for name in names:
                owns_state = any(
                    self.module.owns(name, state)
                    for states in sketch_states.values() for state in states)
                if not owns_state:
                    continue
                has_base = any(
                    not any(self.module.owns(n, state) for n in names)
                    for states in sketch_states.values() for state in states)
                expected = "sketch.html" if (name == names[0] and not has_base) else f"sketch-{name}.html"
                if expected not in named:
                    missing.append(f"{pattern.relative_to(PATTERNS)}: {name} names no {expected}")
        self.assertEqual(missing, [])

    def test_each_named_file_exists(self):
        offenders = []
        for pattern_md in sorted(PATTERNS.glob("*/*/pattern.md")):
            pattern = pattern_md.parent
            section = variation_section(pattern_md.read_text(encoding="utf-8"))
            for filename in sorted(set(FILE_RE.findall(section))):
                if not (pattern / filename).is_file():
                    offenders.append(f"{pattern.relative_to(PATTERNS)}: {filename}")
        self.assertEqual(offenders, [])

    def test_each_variation_sketch_file_is_named(self):
        offenders = []
        for pattern_md in sorted(PATTERNS.glob("*/*/pattern.md")):
            pattern = pattern_md.parent
            section = variation_section(pattern_md.read_text(encoding="utf-8"))
            named = set(FILE_RE.findall(section))
            for path in sorted(pattern.glob("sketch-*.html")):
                if path.name not in named:
                    offenders.append(f"{pattern.relative_to(PATTERNS)}: {path.name} is not named")
        self.assertEqual(offenders, [])


if __name__ == "__main__":
    unittest.main()
