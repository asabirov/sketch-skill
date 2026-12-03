#!/usr/bin/env python3
"""Check that the pattern library holds no source identifiers.

The checker fails on a Source note or a web address in a library file.
"""

import argparse
import json
import pathlib
import re
import sys


ROOT = pathlib.Path(__file__).parents[1]
URL = re.compile(r"\b(?:https?|ftp)://\S+|\bwww\.\S+", re.IGNORECASE)
SOURCE = re.compile(r"(?<![a-z])source\s*:", re.IGNORECASE)
TAG = re.compile(r"<[^>]*>")
MARKUP = str.maketrans("", "", "*_~")
# A name is category/pattern, and a name stands alone: not inside a path such
# as library/account/email-code-signup/sketch.html. The pattern part may hold
# a digit, which marks a malformed name such as data/catalog2.
NAME = re.compile(r"(?<![\w/-])([a-z][a-z-]*)/([a-z0-9][a-z0-9-]*)(?![\w/-])")
# A Pattern or Patterns annotation names the patterns that a part box uses.
PATTERNS = re.compile(r"Patterns?:\s*([^<\n\"']+)")
# A complete Patterns entry is category/name, with an optional #state suffix.
ENTRY = re.compile(r"[a-z][a-z-]*/[a-z0-9][a-z0-9-]*")
# A backtick span in a Related line names a pattern only when its text holds
# a slash. A span without a slash is a form name, not a pattern name.
BACKTICK = re.compile(r"`([^`]*)`")


def has_source_note(text):
    """Return True when text holds a Source note, in plain text or markup.

    The first match catches a note inside an HTML comment, which tag
    removal would otherwise delete. The second match strips HTML tags
    and Markdown emphasis characters before matching.
    """
    if SOURCE.search(text):
        return True
    plain = TAG.sub("", text).translate(MARKUP)
    return bool(SOURCE.search(plain))


def check_file(path):
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return [f"{path}: invalid encoding"]
    findings = []
    if has_source_note(text):
        findings.append(f"{path}: Source line")
    if URL.search(text):
        findings.append(f"{path}: web address")
    return findings


def check_tree(root):
    findings = []
    for path in sorted(root.rglob("*")):
        if path.is_file():
            findings.extend(check_file(path))
    return findings


def load_map(root):
    """Read the name map from the repository that root selects."""
    try:
        data = json.loads((root.parent / "scripts" / "name_map.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        data = {}
    return {
        "library": set(data.get("library", {})),
        "templates": set(data.get("templates", {})),
    }


def categories_of(root, name_map):
    """Return the known categories: the library folders and the map keys."""
    categories = {path.name for path in root.iterdir() if path.is_dir()}
    for names in (name_map["library"], name_map["templates"]):
        for full in names:
            if "/" in full:
                categories.add(full.split("/", 1)[0])
    return categories


def known_name(full, name_map, root):
    """Return True when a name is a folder in the library or a mapped name."""
    category, _, pattern = full.partition("/")
    if (root / category / pattern).is_dir():
        return True
    return full in name_map["library"] or full in name_map["templates"]


def names_in_text(text, categories):
    """Yield each name whose category is known. A slash pair whose first part
    is not a category, such as a date or a unit, is not a name."""
    for match in NAME.finditer(text):
        if match.group(1) in categories:
            yield f"{match.group(1)}/{match.group(2)}"


def backticked_related(text):
    """Parse each backticked reference in a Related line; return (names, malformed).

    A backtick marks a pattern name only when its text holds a slash, so a form
    name such as `box` is left out. A reference with a slash must be one
    complete category/name entry with an optional #state suffix.
    """
    names = []
    malformed = []
    for line in text.splitlines():
        if not line.lstrip().startswith("Related:"):
            continue
        for span in BACKTICK.findall(line):
            if "/" not in span:
                continue
            core = span.split("#", 1)[0].strip()
            if not core or not ENTRY.fullmatch(core):
                malformed.append(span)
            else:
                names.append(core)
    return names, malformed


def patterns_entries(value):
    """Split a Pattern annotation value into entries; return (names, malformed).

    An entry is category/name with an optional #state suffix. An HTML tag such
    as a filled placeholder, a parenthetical note such as (sample), and an HTML
    comment closer are not entries. The separators are whitespace, semicolons,
    commas and the words "and" and "or".
    """
    value = TAG.sub(" ", value)
    value = re.sub(r"\([^)]*\)", " ", value)
    value = value.replace("<!--", " ").replace("-->", " ")
    names = []
    malformed = []
    for token in re.split(r"\s+(?:and|or)\s+|[\s;,]+", value):
        token = token.strip(".")
        if not token:
            continue
        core = token.split("#", 1)[0]
        if not core or not ENTRY.fullmatch(core):
            malformed.append(token)
        else:
            names.append(core)
    return names, malformed


def check_names(root):
    """Fail on a name that has no folder and no map entry.

    root is the library directory to check. Template, reference and index files
    are read from the repository that holds root. The name map comes from the
    same repository.
    """
    name_map = load_map(root)
    repo = root.parent
    categories = categories_of(root, name_map)
    findings = []
    seen = {}
    for path in sorted(root.rglob("*")):
        if path.is_file() and path.suffix in (".md", ".html", ".json", ".py"):
            seen[str(path.relative_to(root))] = path
    for folder in ("templates", "references"):
        for path in sorted((repo / folder).rglob("*")):
            if path.is_file() and path.suffix in (".md", ".html", ".json", ".py"):
                seen[folder + "/" + str(path.relative_to(repo / folder))] = path
    path = repo / "docs" / "library.md"
    if path.is_file():
        seen["docs/library.md"] = path
    for rel, path in sorted(seen.items()):
        if "name_map.json" in rel:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        names = set(names_in_text(text, categories))
        related, bad_refs = backticked_related(text)
        names.update(related)
        for bad in bad_refs:
            findings.append(f"{rel}: malformed Related reference {bad}")
        for value in PATTERNS.findall(text):
            entry_names, malformed = patterns_entries(value)
            names.update(entry_names)
            for bad in malformed:
                findings.append(f"{rel}: malformed Pattern entry {bad}")
        for full in sorted(names):
            if not known_name(full, name_map, root):
                findings.append(f"{rel}: unknown name {full}")
    return findings


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", help="library directory to check instead of the repository one")
    args = parser.parse_args(argv)
    root = pathlib.Path(args.root) if args.root else ROOT / "library"
    findings = check_tree(root)
    findings.extend(check_names(root))
    if findings:
        print("\n".join(findings), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
