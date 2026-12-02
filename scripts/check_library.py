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


def check_names(root, roots=None):
    """Fail on a library name that has no folder and no map entry."""
    name_map = load_map()
    library_categories = {p.name for p in (root / "library").iterdir() if p.is_dir()}
    findings = []
    roots = roots or ["library", "templates", "references"]
    files = ["docs/library.md"]
    seen = {}
    for rel in roots:
        for path in sorted((root / rel).rglob("*")):
            if path.is_file() and path.suffix in (".md", ".html", ".json", ".py"):
                seen[str(path.relative_to(root))] = path
    for name in files:
        path = root / name
        if path.is_file():
            seen[name] = path
    for rel, path in sorted(seen.items()):
        if "name_map.json" in rel:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for match in NAME.finditer(text):
            category, pattern = match.group(1), match.group(2)
            if category not in library_categories:
                continue
            full = f"{category}/{pattern}"
            if (root / "library" / category / pattern).is_dir():
                continue
            if full in name_map["library"] or full in name_map["templates"]:
                continue
            findings.append(f"{rel}: unknown name {full}")
    return findings


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", help="library directory to check instead of the repository one")
    args = parser.parse_args(argv)
    findings = check_tree(pathlib.Path(args.root) if args.root else ROOT / "library")
    findings.extend(check_names(ROOT))
    if findings:
        print("\n".join(findings), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
