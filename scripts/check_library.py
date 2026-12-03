#!/usr/bin/env python3
"""Check that the pattern library holds no source identifiers.

The checker fails on a Source note or a web address in a library file, and on
a component reference that names no pattern.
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
# A label that opens a list of component references.
PATTERN_LABEL = re.compile(r"Patterns?:")
RELATED_LABEL = re.compile(r"Related:")
# A valid name: one category segment and one pattern segment, each of lowercase
# letters and digits joined by single hyphens.
NAME_GRAMMAR = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*/[a-z0-9]+(-[a-z0-9]+)*$")
# One path segment of a name: letters, digits, underscore, hyphen, dot.
SEGMENT = r"[A-Za-z0-9_.-]+"
# A name word starts with a letter or a digit. A path such as ../sketch.html
# is not a word, so it does not count as a component reference.
WORD = r"[A-Za-z0-9][A-Za-z0-9_.-]*"
# The characters that continue a name token. The hyphen sits last so it stays
# literal inside the class.
NAME_CHAR = r"A-Za-z0-9_./-"
# A slash-joined component reference with two or more words. The word must
# not continue an earlier segment, so ../message-box/sketch.html yields no
# token.
SLASH_TOKEN = re.compile(r"(?<![" + NAME_CHAR + r"])" + WORD + r"(?:/" + WORD + r")+")


def strip_markup(text):
    """Remove HTML comment markers and tags, keeping the content.

    A comment such as <!-- Patterns: data/kanban --> holds content that must
    stay visible, so its delimiters are dropped before the tags are.
    """
    return TAG.sub(" ", text.replace("<!--", " ").replace("-->", " "))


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
    """Return True when a name is a folder in the library or a mapped name.

    The name grammar is checked before any file system call, so a parent
    segment such as data/../../etc never reaches the file system.
    """
    if full in name_map["library"] or full in name_map["templates"]:
        return True
    if not NAME_GRAMMAR.fullmatch(full):
        return False
    category, _, pattern = full.partition("/")
    return (root / category / pattern).is_dir()


def name_regex(categories):
    """Return a regex that matches a token that starts with a known category.

    A token is a run of name segments joined by slashes. The token must not
    continue an earlier segment, so a path such as library/data/table-pager
    does not yield data/table-pager.
    """
    if not categories:
        return re.compile(r"(?!)")
    alts = "|".join(re.escape(c) for c in sorted(categories, key=len, reverse=True))
    return re.compile(r"(?<![" + NAME_CHAR + r"])(?:" + alts + r")(?:/" + SEGMENT + r")+")


def pattern_entry_findings(rel, plain, name_map, root):
    """Return findings for the entries that follow a Pattern or Patterns label.

    The label value is split on commas, spaces, "and", "or" and semicolons.
    The first part must be one complete name, so a suffix such as +typo and a
    part without a slash both fail. A later part that holds a slash is also a
    name; a later word without a slash is prose from the next placeholder and
    is left alone. A note in brackets is stripped first. The value ends at a
    quote, which closes a script string that mentions the label.
    """
    findings = set()
    for line in plain.splitlines():
        for label in PATTERN_LABEL.finditer(line):
            value = line[label.end():]
            value = re.split(r"['\"]", value, maxsplit=1)[0]
            value = re.sub(r"\([^)]*\)", " ", value)
            parts = [part for part in re.split(r"\s+(?:and|or)\s+|[\s,;]+", value) if part]
            if not parts:
                continue
            first = parts[0].split("#", 1)[0].rstrip(".,")
            if not known_name(first, name_map, root):
                findings.add(f"{rel}: unknown name {first}")
            for part in parts[1:]:
                token = part.split("#", 1)[0].rstrip(".,")
                if "/" not in token:
                    continue
                if not known_name(token, name_map, root):
                    findings.add(f"{rel}: unknown name {token}")
    return findings


def related_findings(rel, plain, name_map, root):
    """Return findings for the backticked references in a Related line.

    A Related line is prose, so only its slash-joined tokens are names; a form
    name without a slash is left alone.
    """
    findings = set()
    for line in plain.splitlines():
        for label in RELATED_LABEL.finditer(line):
            for match in SLASH_TOKEN.finditer(line, label.end()):
                token = match.group(0).rstrip(".,")
                if not known_name(token, name_map, root):
                    findings.add(f"{rel}: unknown name {token}")
    return findings


def check_names(root):
    """Fail on a component reference that names no pattern.

    root is the library directory to check. Template, reference and index files
    are read from the repository that holds root. The name map comes from the
    same repository.
    """
    name_map = load_map(root)
    repo = root.parent
    categories = categories_of(root, name_map)
    regex = name_regex(categories)
    findings = set()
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
        plain = strip_markup(text)
        # A token that starts with a known category must name a pattern.
        for match in regex.finditer(plain):
            token = match.group(0).rstrip(".,")
            if not known_name(token, name_map, root):
                findings.add(f"{rel}: unknown name {token}")
        findings.update(pattern_entry_findings(rel, plain, name_map, root))
        findings.update(related_findings(rel, plain, name_map, root))
    return sorted(findings)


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
