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
# A library name: category/pattern, or a template name. A name stands alone:
# not inside a path such as library/account/email-code-signup/sketch.html.
NAME = re.compile(r"(?<![\w/-])([a-z][a-z-]*)/([a-z][a-z-]*)(?![\w/-])")
# A name in a Related line is wrapped in backticks.
RELATED = re.compile(r"`([a-z][a-z-]*/[a-z][a-z-]*)`")
# A Patterns entry names the patterns that a template or a part box uses.
PATTERNS = re.compile(r"Patterns:\s*([^\n<]+)")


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


def load_map():
    try:
        data = json.loads((ROOT / "scripts" / "name_map.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return {
        "library": set(data.get("library", {})) | {""},
        "templates": set(data.get("templates", {})) | {""},
    }


def known_name(full, name_map, root):
    """Return True when a name is a folder in the library or a mapped name."""
    category, _, pattern = full.partition("/")
    if (root / category / pattern).is_dir():
        return True
    return full in name_map["library"] or full in name_map["templates"]


def check_names(root):
    """Fail on a library name that has no folder and no map entry.

    root is the library directory to check. Template and index files are read
    from the repository that holds root. The name map comes from the checker's
    repository.
    """
    name_map = load_map()
    repo = root.parent
    findings = []
    seen = {}
    for path in sorted(root.rglob("*")):
        if path.is_file() and path.suffix in (".md", ".html", ".json", ".py"):
            seen[str(path.relative_to(root))] = path
    for path in sorted((repo / "templates").rglob("*")):
        if path.is_file() and path.suffix in (".md", ".html", ".json", ".py"):
            seen["templates/" + str(path.relative_to(repo / "templates"))] = path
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
        names = set()
        for match in PATTERNS.finditer(text):
            names.update(name.group(0) for name in NAME.finditer(match.group(1)))
        if rel == "docs/library.md":
            names.update(RELATED.findall(text))
        else:
            for line in text.splitlines():
                if "Related:" in line:
                    names.update(RELATED.findall(line))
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
