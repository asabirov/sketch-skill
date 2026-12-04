import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).parents[1]
PATTERNS = ROOT / "patterns"


def positive_parts(text):
    """Return the set of part names that data-part shows in text.

    A token with a leading "!" is a negative part, so it is left out.
    """
    parts = set()
    for value in re.findall(r'data-part="([^"]*)"', text):
        for token in value.split():
            if not token.startswith("!"):
                parts.add(token)
    return parts


class TemplatePartsTest(unittest.TestCase):
    """A state's data-show names the parts that its template must draw.

    A variation prefixes the parts that it redraws. A state that keeps the
    base name shows nothing, because the variation's template has no such
    part.
    """

    def test_every_shown_part_is_in_the_screen_template(self):
        missing = []
        for sketch in sorted(PATTERNS.glob("*/*/sketch.html")):
            text = sketch.read_text(encoding="utf-8")
            all_parts = positive_parts(text)
            for block in re.finditer(r'<div data-screen="([^"]+)"(?: data-show="([^"]*)")?', text):
                screen, shown = block.group(1), block.group(2) or ""
                template = re.search(rf'<template id="{re.escape(screen)}">(.*?)</template>', text, re.S)
                self.assertIsNotNone(
                    template,
                    f"{sketch.relative_to(ROOT)}: no template for screen {screen}",
                )
                drawn = positive_parts(template.group(1))
                for token in shown.split():
                    if token in all_parts and token not in drawn:
                        missing.append(f"{sketch.relative_to(PATTERNS)}: {screen} shows {token}")
        self.assertEqual(missing, [])


if __name__ == "__main__":
    unittest.main()
