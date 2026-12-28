"""Each control of a pattern that worked at ed6b164 keeps its handler after the split.

The split copies each pattern's inline script into its variation files. A handler
that the split drops leaves a control dead. This test compares the handler selectors
and the event names of ed6b164 against the union of the current variation files, for
every pattern with a Variations section.

The comparison reads ed6b164 from git history. A shallow clone without that commit
skips the test.
"""
import json
import pathlib
import re
import subprocess
import unittest


ROOT = pathlib.Path(__file__).parents[1]
PATTERNS = ROOT / "patterns"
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


def old_paths():
    """Map a current pattern path to the paths it had at ed6b164."""
    name_map = json.loads((ROOT / "scripts" / "name_map.json").read_text(encoding="utf-8"))
    result = {}
    for old, new in name_map.get("library", {}).items():
        if new:
            result.setdefault(f"library/{new}", []).append(f"library/{old}")
    return result


OLD_PATHS = old_paths()

# Handlers that an owner-directed change removed on purpose. Each key is a
# (pattern, selector) pair, and each value names the change. The test still
# fails for a missing handler that is not listed here.
INTENTIONAL_LOSSES = {
    ("library/agents/new-agent", ".create_sheet"): "create-a-chat became new-agent in rev_0461b7890abe",
    ("library/agents/new-agent", ".phone_sheet"): "create-a-chat became new-agent in rev_0461b7890abe",
    ("library/agents/new-agent", ":disabled"): "create-a-chat became new-agent in rev_0461b7890abe",
    ("library/agents/new-agent", "[data-screen]"): "create-a-chat became new-agent in rev_0461b7890abe",
    ("library/agents/new-agent", "[data-sheet-drag]"): "create-a-chat became new-agent in rev_0461b7890abe",
    ("library/agents/new-agent", "[hidden]"): "create-a-chat became new-agent in rev_0461b7890abe",
    ("library/agents/new-agent", "button, a, input"): "create-a-chat became new-agent in rev_0461b7890abe",
    ("library/agents/new-agent", "pointercancel"): "the owner replaced the sheet with the kit dialog in round 5 of issue #109",
    ("library/agents/new-agent", "pointerdown"): "the owner replaced the sheet with the kit dialog in round 5 of issue #109",
    ("library/agents/new-agent", "pointermove"): "the owner replaced the sheet with the kit dialog in round 5 of issue #109",
    ("library/agents/new-agent", "pointerup"): "the owner replaced the sheet with the kit dialog in round 5 of issue #109",
    ("library/agents/new-agent", "transitionend"): "the owner replaced the sheet with the kit dialog in round 5 of issue #109",
    ("library/data/catalog", ".sets_pages [data-page]"): "the owner replaced the page field with the pager of data/table-pager in rev_f0aa489babfa",
    ("library/data/catalog", ".sets_search [data-search]"): "the owner removed the variation with-sets of data/catalog in round rev_3147baa5b5ae",
    ("library/data/catalog", ".sketch-menu"): "the owner removed the variation with-sets of data/catalog in round rev_3147baa5b5ae",
    ("library/data/catalog", ".sketch-menu [data-category]"): "the owner removed the variation with-sets of data/catalog in round rev_3147baa5b5ae",
    ("library/data/catalog", "[data-clear_all]"): "the owner removed the variation with-sets of data/catalog in round rev_3147baa5b5ae",
    ("library/data/catalog", "[data-clear_filter]"): "the owner removed the variation with-sets of data/catalog in round rev_3147baa5b5ae",
    ("library/data/catalog", "[data-go]"): "the owner removed the variation with-sets of data/catalog in round rev_3147baa5b5ae",
    ("library/data/catalog", "dialog"): "the owner removed the variation with-sets of data/catalog in round rev_3147baa5b5ae",
    ("library/data/catalog", "close"): "the owner removed the variation with-sets of data/catalog in round rev_3147baa5b5ae",
    ("library/data/catalog", "input"): "the owner removed the variation with-sets of data/catalog in round rev_3147baa5b5ae",
    ("library/data/catalog", "keydown"): "the owner removed the variation with-sets of data/catalog in round rev_3147baa5b5ae",
    ("library/communication/voice-message", "[data-rewind]"): "the owner removed the rewind button in rev_8b8c32be5ec2",
    ("library/navigation/action-menu", "[data-sort]"): "the owner accepted the new action-menu record of issue #237, which has no sort control",
    ("library/navigation/sidebar-shortcuts", "[data-go]"):"sidebar-bookmarks became sidebar-shortcuts in issue #149",
    ("library/navigation/sidebar-shortcuts", "keydown"): "sidebar-bookmarks became sidebar-shortcuts in issue #149",
    ("library/settings/notification-settings", ".settings_list [aria-current]"): "the round r10 redraw replaced settings_list with settings_nav",
    ("library/communication/messenger", ".rail_avatar"): "chat-list became messenger in ff554b8, which replaced the data-screen mechanism with state-address sections",
    ("library/communication/messenger", ":disabled"): "chat-list became messenger in ff554b8, which replaced the data-screen mechanism with state-address sections",
    ("library/communication/messenger", "[data-filter]"): "chat-list became messenger in ff554b8, which replaced the data-screen mechanism with state-address sections",
    ("library/communication/messenger", "[data-filter-scope]"): "chat-list became messenger in ff554b8, which replaced the data-screen mechanism with state-address sections",
    ("library/communication/messenger", "[data-screen]"): "chat-list became messenger in ff554b8, which replaced the data-screen mechanism with state-address sections",
    ("library/communication/messenger", "[hidden]"): "chat-list became messenger in ff554b8, which replaced the data-screen mechanism with state-address sections",
    ("library/communication/messenger", "animationend"): "chat-list became messenger in ff554b8, which replaced the data-screen mechanism with state-address sections",
}


def ed6b164_texts(pattern):
    """Return the sketch.html texts of a pattern at ed6b164, through its old paths."""
    texts = []
    for path in dict.fromkeys([pattern] + OLD_PATHS.get(pattern, [])):
        result = subprocess.run(
            ["git", "show", f"{ED}:{path}/sketch.html"],
            capture_output=True,
            text=True,
        )
        if result.returncode == 0:
            texts.append(result.stdout)
    return texts


class NoLostHandlersTest(unittest.TestCase):
    def test_each_control_of_ed6b164_keeps_its_handler(self):
        if subprocess.run(["git", "cat-file", "-e", ED], capture_output=True).returncode != 0:
            self.skipTest("git history of ed6b164 is not available here")
        missing = []
        for pattern_md in sorted(PATTERNS.glob("*/*/pattern.md")):
            if not re.search(r"^## Variations\s*$", pattern_md.read_text(encoding="utf-8"), re.M):
                continue
            # The ids of this test are the paths that the patterns had under library/.
            pattern = f"library/{pattern_md.parent.relative_to(PATTERNS)}"
            originals = ed6b164_texts(pattern)
            if not originals:
                continue  # the pattern did not exist at ed6b164, so it has no handlers to keep
            original = KIT.sub("", "\n".join(originals))
            want_selectors = selectors(original)
            want_events = event_names(original)
            have_selectors = set()
            have_events = set()
            for path in sorted(pattern_md.parent.glob("sketch*.html")):
                text = KIT.sub("", path.read_text(encoding="utf-8"))
                have_selectors |= selectors(text)
                have_events |= event_names(text)
            for selector in sorted(want_selectors - have_selectors):
                if (pattern, selector) in INTENTIONAL_LOSSES:
                    continue
                missing.append(f"{pattern}: no handler for {selector}")
            for event in sorted(want_events - have_events):
                if (pattern, event) in INTENTIONAL_LOSSES:
                    continue
                missing.append(f"{pattern}: no {event} listener")
        self.assertEqual(missing, [])


if __name__ == "__main__":
    unittest.main()
