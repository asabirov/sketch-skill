import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).parents[1]
PATTERNS = ROOT / "patterns"
TEMPLATES = ROOT / "templates"
PROTOTYPES = ROOT / "prototypes"

SCRIPT_ELEMENT = re.compile(r"<script\b[^>]*>.*?</script\s*>", re.DOTALL)
SELF_CLOSING_SCRIPT = re.compile(r"<script\b[^>]*/>")
# These tokens appear only in the kit handlers. A token outside a script
# element means that a merged handler lost its script boundaries.
SCRIPT_MARKERS = re.compile(
    r"pattern_moves|pattern_play|pattern_go\b|addEventListener|setInterval|"
    r"matchMedia|querySelectorAll|DOMMatrix|getComputedStyle|"
    r"\(\(\s*\)\s*=>\s*\{"
)


def script_text_line(text):
    """Return the line where script text sits outside a script element."""
    stripped = SCRIPT_ELEMENT.sub("", text)
    stripped = SELF_CLOSING_SCRIPT.sub("", stripped)
    match = SCRIPT_MARKERS.search(stripped)
    if not match:
        return None
    return stripped[:match.start()].count("\n") + 1


class ScriptBoundariesTest(unittest.TestCase):
    """Each merged handler sits inside a script element.

    A merge once placed handlers after a closing script tag with no opening
    tag, so the browser showed the code as page text and the handlers never
    ran.
    """

    def test_no_script_text_outside_a_script_element(self):
        offenders = []
        paths = (
            sorted(PATTERNS.glob("*/*/sketch.html"))
            + sorted(PATTERNS.glob("*/*/sketch-*.html"))
            + sorted(TEMPLATES.glob("*/*/sketch.html"))
            + sorted(PROTOTYPES.glob("*/*/*.html"))
        )
        for path in paths:
            text = path.read_text(encoding="utf-8", errors="replace")
            line = script_text_line(text)
            if line is not None:
                offenders.append(f"{path.relative_to(ROOT)}:{line}")
        self.assertEqual(offenders, [])


if __name__ == "__main__":
    unittest.main()
