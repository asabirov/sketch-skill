import pathlib
import re
import unittest


ROOT = pathlib.Path(__file__).parents[1]
PATTERNS = ROOT / "patterns"

DOCTYPE = re.compile(r"<!doctype html>", re.IGNORECASE)
HTML_OPEN = re.compile(r"<html\b[^>]*>")
CHARSET = re.compile(r'<meta[^>]+charset=["\']?utf-8', re.IGNORECASE)
TITLE = re.compile(r"<title\b[^>]*>[^<]+</title>", re.IGNORECASE)
BODY_OPEN = re.compile(r"<body\b[^>]*>")
KIT = re.compile(r'<script\b[^>]*src=["\']\.\./\.\./\.\./assets/sketch\.js["\']')


class VariationStandaloneTest(unittest.TestCase):
    """Each sketch file opens alone.

    A split file must be a complete document: one doctype, one html element,
    a head with a charset and a title, a body, and the kit script.
    """

    def test_each_sketch_file_is_a_complete_document(self):
        offenders = []
        paths = []
        for pattern_md in sorted(PATTERNS.glob("*/*/pattern.md")):
            if not re.search(r"^## Variations\s*$", pattern_md.read_text(encoding="utf-8"), re.M):
                continue
            paths.extend(sorted(pattern_md.parent.glob("sketch*.html")))
        for path in paths:
            text = path.read_text(encoding="utf-8")
            problems = []
            if not DOCTYPE.search(text):
                problems.append("no doctype")
            if len(HTML_OPEN.findall(text)) != 1:
                problems.append("html element count wrong")
            if not CHARSET.search(text):
                problems.append("no charset")
            if not TITLE.search(text):
                problems.append("no title")
            if not BODY_OPEN.search(text):
                problems.append("no body")
            if not KIT.search(text):
                problems.append("no kit script")
            if problems:
                offenders.append(f"{path.relative_to(PATTERNS)}: {'; '.join(problems)}")
        self.assertEqual(offenders, [])


if __name__ == "__main__":
    unittest.main()
