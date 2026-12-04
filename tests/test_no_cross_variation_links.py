import importlib.util
import pathlib
import re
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


STYLE = re.compile(r"<style\b[^>]*>.*?</style\s*>", re.DOTALL)
SCRIPT_BLOCK = re.compile(r"<script\b[^>]*>(.*?)</script\s*>", re.DOTALL)
TEMPLATE = re.compile(r'<template\s+id="([^"]+)">(.*?)</template\s*>', re.DOTALL)
SCREEN = re.compile(r'data-screen="([a-z0-9_-]+)"')
TEMPLATE_REF = re.compile(r'data-template="([a-z0-9_-]+)"')

# A navigation target is a state id that the control or the script moves the
# address to.
NAV_ATTRS = (
    re.compile(r'data-go="([a-z0-9-]+)"'),
    re.compile(r'data-back="([a-z0-9-]+)"'),
    re.compile(r'data-swipe-(?:back|rest)="([a-z0-9-]+)"'),
    re.compile(r'href="#([a-z0-9-]+)"'),
)
NAV_HASH = re.compile(r"location\.hash\s*=\s*['\"`]([a-z0-9-]+)['\"`]")


def targets_of(text):
    """Return the navigation targets that the rendered HTML of one sketch
    file can reach.

    Only the templates that a section references are rendered. The other
    templates sit in the file as shared copies and never show, so a link
    inside them is not a way anywhere.
    """
    without_style = STYLE.sub("", text)
    rendered = set(SCREEN.findall(without_style)) | set(TEMPLATE_REF.findall(without_style))
    targets = []
    for name, body in TEMPLATE.findall(text):
        if name not in rendered:
            continue
        for rx in NAV_ATTRS:
            targets.extend(match.group(1) for match in rx.finditer(body))
        targets.extend(match.group(1) for match in NAV_HASH.finditer(body))
    without_templates = TEMPLATE.sub("", text)
    without_scripts = SCRIPT_BLOCK.sub("", without_templates)
    for rx in NAV_ATTRS:
        targets.extend(match.group(1) for match in rx.finditer(without_scripts))
    for match in SCRIPT_BLOCK.finditer(text):
        targets.extend(part.group(1) for part in NAV_HASH.finditer(match.group(1)))
    return targets


def cross_variation_links(root):
    """Return a finding for each way from a state of a file to a state of
    another variation of the same pattern.

    A way is a rendered link, a back target or a static hash in a script. A
    target is a state of another variation when the id sits in the pattern but
    not in the file that holds the way.
    """
    module = load_module()
    findings = []
    for pattern_md in sorted(root.glob("*/*/pattern.md")):
        names = module.variation_names(pattern_md.read_text(encoding="utf-8"))
        if not names:
            continue
        directory = pattern_md.parent
        states_of = {}
        for path in sorted(directory.glob("sketch*.html")):
            states_of[path.name] = module.state_ids(path.read_text(encoding="utf-8"))
        pattern_states = set().union(*states_of.values()) if states_of else set()
        rel = str(directory.relative_to(root))
        for name, states in sorted(states_of.items()):
            for target in targets_of((directory / name).read_text(encoding="utf-8")):
                if target in pattern_states and target not in states:
                    findings.append(f"{rel}: {name} links to {target}")
    return findings


class NoCrossVariationLinksTest(unittest.TestCase):
    """A variation file has no way to a state of another variation."""

    def test_no_rendered_link_reaches_another_variation(self):
        self.assertEqual([], cross_variation_links(PATTERNS))

    def test_a_rendered_link_to_another_variation_is_flagged(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            pattern = root / "data" / "empty-state"
            pattern.mkdir(parents=True)
            (pattern / "pattern.md").write_text(
                "## Variations\n\n- `plain`: one form. States: `plain`.\n\n"
                "- `create-row`: another form. States: `create-row`.\n", encoding="utf-8")
            (pattern / "sketch.html").write_text(
                '<body><section data-state="plain"><a href="#create-row">go</a></section></body>',
                encoding="utf-8")
            (pattern / "sketch-create-row.html").write_text(
                '<body><section data-state="create-row"></section></body>', encoding="utf-8")
            findings = cross_variation_links(root)
        self.assertTrue(any("sketch.html links to create-row" in finding for finding in findings))

    def test_a_link_in_an_unreferenced_template_is_not_flagged(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            pattern = root / "data" / "empty-state"
            pattern.mkdir(parents=True)
            (pattern / "pattern.md").write_text(
                "## Variations\n\n- `plain`: one form. States: `plain`.\n\n"
                "- `create-row`: another form. States: `create-row`.\n", encoding="utf-8")
            (pattern / "sketch.html").write_text(
                '<body><section data-state="plain"></section>'
                '<template id="dead"><a href="#create-row">go</a></template></body>',
                encoding="utf-8")
            (pattern / "sketch-create-row.html").write_text(
                '<body><section data-state="create-row"></section></body>', encoding="utf-8")
            findings = cross_variation_links(root)
        self.assertEqual([], findings)


if __name__ == "__main__":
    unittest.main()
