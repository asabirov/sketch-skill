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
# Labels that open a list of component references.
PATTERN_LABEL = re.compile(r"Patterns?:")
RELATED_LABEL = re.compile(r"Related:")
# A valid name: one category segment and one pattern segment, each of lowercase
# letters and digits joined by single hyphens.
NAME_GRAMMAR = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*/[a-z0-9]+(-[a-z0-9]+)*$")
# A token in the loose token rule ends only at whitespace, a tag edge, a
# quote, a backtick, or a bracket, so a token never stops at a valid prefix.
TOKEN_CHAR = r"[^\s<>'\"`()\[\]]"
# One final punctuation mark dropped from the end of a token.
FINAL_PUNCT = ".,;:!?"
# The characters that continue a name token. The hyphen sits last so it stays
# literal inside the class.
NAME_CHAR = r"A-Za-z0-9_./-"
# An HTML comment, matched across lines.
COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)
# A backticked span in a Related line.
BACKTICK = re.compile(r"`([^`]*)`")
# Inline tags that may open a Pattern label value in a sketch.
INLINE_OPEN = re.compile(
    r"^\s*(?:<(?:code|b|i|em|strong|span|small|a|mark|u|s)\b[^>]*>)+\s*"
)
# A text-only HTML element: an opening tag, text with no angle brackets, then
# a closing tag. A nested element does not match this rule.
ELEMENT_TEXT = re.compile(r"<[^>]*>([^<>]+)</[^>]*>")
# One token of the form word/word. A word is letters and digits with
# hyphens, so a placeholder such as two bullets joined by a slash is not a
# word and the token has exactly one slash.
WORD_SLASH_WORD = re.compile(r"^[A-Za-z0-9][A-Za-z0-9-]*/[A-Za-z0-9][A-Za-z0-9-]*$")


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

    A token runs until whitespace, a tag edge, a quote, a backtick or a
    bracket, so it never stops at a valid prefix. The token must not continue
    an earlier segment, so a path such as library/data/table-pager does not
    yield data/table-pager.
    """
    if not categories:
        return re.compile(r"(?!)")
    alts = "|".join(re.escape(c) for c in sorted(categories, key=len, reverse=True))
    return re.compile(r"(?<![" + NAME_CHAR + r"])(?:" + alts + r")/" + TOKEN_CHAR + r"*")


def strip_final_punct(token):
    """Drop one final punctuation mark from the end of a token."""
    if token and token[-1] in FINAL_PUNCT:
        return token[:-1]
    return token


def clean_part(part):
    """Return a name from one label part, without a state suffix or a final
    punctuation mark."""
    return part.split("#", 1)[0].strip().rstrip(".,")


def split_label_value(value):
    """Split a label value into parts, dropping a note in brackets first."""
    value = re.sub(r"\([^)]*\)", " ", value)
    return [part for part in re.split(r"\s+(?:and|or)\s+|[\s,;]+", value) if part]


def validate_parts(rel, value, name_map, root):
    """Validate each part of a label value and return the findings."""
    findings = set()
    for part in split_label_value(value):
        token = clean_part(part)
        if not token:
            continue
        if not known_name(token, name_map, root):
            findings.add(f"{rel}: unknown name {token}")
    return findings


def related_findings(rel, text, name_map, root):
    """Return findings for the backticked values in a Related line.

    Each backticked value must name a pattern. The prose between the backticks
    is not checked.
    """
    findings = set()
    for line in text.splitlines():
        label = RELATED_LABEL.search(line)
        if not label:
            continue
        for match in BACKTICK.finditer(line, label.end()):
            token = clean_part(match.group(1))
            if not token:
                continue
            if not known_name(token, name_map, root):
                findings.add(f"{rel}: unknown name {token}")
    return findings


def patterns_comment_findings(rel, text, name_map, root):
    """Return findings for the entries in a Patterns comment in a template.

    The value runs from the label to the end of the comment and is split into
    names.
    """
    findings = set()
    for comment in COMMENT.finditer(text):
        block = comment.group(0)
        for label in PATTERN_LABEL.finditer(block):
            value = block[label.end():]
            if value.endswith("-->"):
                value = value[:-3]
            findings.update(validate_parts(rel, value, name_map, root))
    return findings


def pattern_element_findings(rel, text, name_map, root):
    """Return findings for the entries in a Pattern label in a sketch.

    Inline tags right after the label are skipped, and the value then runs to
    the next tag or quote. Comments are blanked first, so a label inside a
    comment is handled by the comment rule alone.
    """
    findings = set()
    blanked = COMMENT.sub(lambda m: re.sub(r"[^\n]", " ", m.group(0)), text)
    for label in PATTERN_LABEL.finditer(blanked):
        rest = INLINE_OPEN.sub("", blanked[label.end():])
        end = 0
        while end < len(rest) and rest[end] not in "<'\"":
            end += 1
        value = rest[:end]
        findings.update(validate_parts(rel, value, name_map, root))
    return findings


def element_text_findings(rel, text, name_map, root):
    """Return findings for an element whose whole text is one word/word token.

    In the HTML files of the library and the templates, such a token must be a
    valid name whatever its first part is. Comments are blanked first, so a
    comment is not treated as element text.
    """
    findings = set()
    blanked = COMMENT.sub(lambda m: re.sub(r"[^\n]", " ", m.group(0)), text)
    for element in ELEMENT_TEXT.finditer(blanked):
        token = strip_final_punct(element.group(1))
        if not WORD_SLASH_WORD.match(token):
            continue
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
        # A token that starts with a known category must name a pattern. A
        # state selector such as #base sits after the name and is not part
        # of it, so the name before the hash is what is checked.
        for match in regex.finditer(plain):
            token = strip_final_punct(match.group(0)).split("#", 1)[0]
            if not known_name(token, name_map, root):
                findings.add(f"{rel}: unknown name {token}")
        findings.update(related_findings(rel, text, name_map, root))
        findings.update(patterns_comment_findings(rel, text, name_map, root))
        findings.update(pattern_element_findings(rel, text, name_map, root))
        if path.suffix == ".html":
            findings.update(element_text_findings(rel, text, name_map, root))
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
