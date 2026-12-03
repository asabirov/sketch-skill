"""Each control of a pattern that worked at ed6b164 keeps its handler after the split.

The split copies each pattern's inline script into its variation files. A handler
that the split drops leaves a control dead. This test compares the handler selectors
and the event names of ed6b164 against the union of the current variation files, for
every pattern with a Variations section.

The comparison reads ed6b164 from git history. A shallow clone without that commit
skips the test.
"""
import pathlib
import re
import subprocess
import unittest


ROOT = pathlib.Path(__file__).parents[1]
LIBRARY = ROOT / "library"
ED = "ed6b164"

KIT = re.compile(r'<script[^>]*src=["\']\.\./\.\./\.\./assets/sketch\.js["\']\s*></script>')


def selectors(text):
    """Return the handler selectors: the arguments of closest() and matches()."""
    found = set()
    for pattern in (r"closest\(([\'\"])([^\'\"]+)\1\)", r"matches\(([\'\"])([^\'\"]+)\1\)"):
        for match in re.finditer(pattern, text):
            found.add(match.group(2))
    return found


def event_names(text):
    """Return the event names that inline scripts listen for."""
    return {match[1] for match in re.findall(r"addEventListener\(([\'\"])(\w+)\1", text)}


def ed6b164_text(pattern):
    """Return the sketch.html of a pattern at ed6b164, or None without git history."""
    result = subprocess.run(
        ["git", "show", f"{ED}:{pattern}/sketch.html"],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        return None
    return result.stdout


class NoLostHandlersTest(unittest.TestCase):
    def test_each_control_of_ed6b164_keeps_its_handler(self):
        missing = []
        for pattern_md in sorted(LIBRARY.glob("*/*/pattern.md")):
            if not re.search(r"^## Variations\s*$", pattern_md.read_text(encoding="utf-8"), re.M):
                continue
            pattern = str(pattern_md.parent.relative_to(ROOT))
            original = ed6b164_text(pattern)
            if original is None:
                self.skipTest("git history of ed6b164 is not available here")
            original = KIT.sub("", original)
            want_selectors = selectors(original)
            want_events = event_names(original)
            have_selectors = set()
            have_events = set()
            for path in sorted(pattern_md.parent.glob("sketch*.html")):
                text = KIT.sub("", path.read_text(encoding="utf-8"))
                have_selectors |= selectors(text)
                have_events |= event_names(text)
            for selector in sorted(want_selectors - have_selectors):
                missing.append(f"{pattern}: no handler for {selector}")
            for event in sorted(want_events - have_events):
                missing.append(f"{pattern}: no {event} listener")
        self.assertEqual(missing, [])


if __name__ == "__main__":
    unittest.main()
