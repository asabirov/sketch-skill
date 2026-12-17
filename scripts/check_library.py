#!/usr/bin/env python3
"""Check that the library holds no source identifiers.

The library has 3 roots: `patterns/`, `templates/` and `prototypes/`. The checker
fails on a Source note or a web address in a file of a root, on a component
reference that names no pattern, on a pattern, a prototype or a template record
without one Patterns line of patterns and variations, and on a template or a
prototype whose folder does not follow its layout.
"""

import argparse
import json
import pathlib
import re
import sys


ROOT = pathlib.Path(__file__).parents[1]
# The 3 root folders of the library. Each holds {category}/ folders.
ROOTS = ("patterns", "templates", "prototypes")
# The XML namespace of SVG names a kind of element. It is not a link, and the
# kit code that a prototype page carries inline uses it to draw an icon.
XML_NAMESPACE = "http://www.w3.org/2000/svg"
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
# A count such as 1/3 is a number, not a name.
RATIO = re.compile(r"^\d+/\d+$")
PATTERNS_LINE = re.compile(r"^Patterns:(.*)$", re.MULTILINE)
PATTERNS_COMMENT = re.compile(r"<!--\s*Patterns:(.*?)-->", re.DOTALL)
USED_PART = re.compile(r"(\S+?)(?:#(\S+))?(?:\s+\([^()]*\))?")
# A text-only HTML element: an opening tag, text with no angle brackets, then
# a closing tag. A nested element does not match this rule.
ELEMENT_TEXT = re.compile(r"<[^>]*>([^<>]+)</[^>]*>")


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
    if URL.search(text.replace(XML_NAMESPACE, "")):
        findings.append(f"{path}: web address")
    return findings


def check_tree(root):
    findings = []
    repo = root.parent
    files, walk_findings = scan_tree(root, repo)
    findings.extend(walk_findings)
    for path in files:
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


def categories_of(root, name_map, repo):
    """Return the known categories: the library folders and the map keys."""
    categories = set()
    entries, _ = safe_children(root, repo)
    for path in entries:
        if path.is_dir() and not path.is_symlink():
            categories.add(path.name)
    for names in (name_map["library"], name_map["templates"]):
        for full in names:
            if "/" in full:
                categories.add(full.split("/", 1)[0])
    return categories


def known_name(full, name_map, root):
    """Return True when a name is a folder in a root of the library or a
    mapped name.

    root is the patterns directory. The templates and prototypes directories sit
    next to it. The name grammar is checked before any file system call, so a
    parent segment such as data/../../etc never reaches the file system.
    """
    if full in name_map["library"] or full in name_map["templates"]:
        return True
    if not NAME_GRAMMAR.fullmatch(full):
        return False
    category, _, pattern = full.partition("/")
    if (root / category / pattern).is_dir():
        return True
    return any((root.parent / name / category / pattern).is_dir() for name in ROOTS[1:])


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
    """Return findings for an element whose whole text is a standalone label.

    In the HTML files of the patterns, the templates and the prototypes, a standalone label is
    the trimmed text of one element with a slash and no whitespace inside it.
    Its whole text, after one final punctuation mark, must be a valid name
    whatever its first part is. Comments are blanked first.
    """
    findings = set()
    blanked = COMMENT.sub(lambda m: re.sub(r"[^\n]", " ", m.group(0)), text)
    for element in ELEMENT_TEXT.finditer(blanked):
        token = element.group(1).strip()
        if not token or "/" not in token or any(ch.isspace() for ch in token):
            continue
        if RATIO.fullmatch(token):
            continue
        token = strip_final_punct(token)
        if not known_name(token, name_map, root):
            findings.add(f"{rel}: unknown name {token}")
    return findings


def check_names(root):
    """Fail on a component reference that names no pattern.

    root is the patterns directory to check. The files of the templates, the
    prototypes and the references, and the index, are read from the repository that
    holds root. The name map comes from the same repository.
    """
    name_map = load_map(root)
    repo = root.parent
    categories = categories_of(root, name_map, repo)
    regex = name_regex(categories)
    findings = set()
    seen = {}
    files, walk_findings = scan_tree(root, repo)
    findings.update(walk_findings)
    for path in files:
        if path.suffix in (".md", ".html", ".json", ".py"):
            seen[str(path.relative_to(root))] = path
    for folder in ("templates", "prototypes", "references"):
        files, walk_findings = scan_tree(repo / folder, repo)
        findings.update(walk_findings)
        for path in files:
            if path.suffix in (".md", ".html", ".json", ".py"):
                seen[folder + "/" + str(path.relative_to(repo / folder))] = path
    for index in ("library.md", "prototypes.md"):
        path = repo / "docs" / index
        if path.is_file():
            seen["docs/" + index] = path
    for rel, path in sorted(seen.items()):
        if "name_map.json" in rel:
            continue
        if not inside(path, repo):
            findings.add(f"{rel}: a symbolic link outside the repository")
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
        if path.suffix == ".html":
            findings.update(pattern_element_findings(rel, text, name_map, root))
            findings.update(element_text_findings(rel, text, name_map, root))
    return sorted(findings)


def variation_names(md_text):
    """Return the ordered variation names of a pattern.md.

    A `###` subsection and a top-level bullet each name a variation. A bullet
    can introduce a subsection, so the names are de-duplicated in document
    order. A bullet under a subsection describes a state, not a variation.
    """
    m = re.search(r'^## Variations\s*$', md_text, re.M)
    if not m:
        return []
    rest = md_text[m.end():]
    n = re.search(r'^## ', rest, re.M)
    section = rest[:n.start()] if n else rest
    names = []
    current = None
    for raw in section.splitlines():
        line = raw.rstrip()
        heading = re.match(r'^###\s+`([^`]+)`', line)
        if heading:
            current = heading.group(1)
            if current not in names:
                names.append(current)
            continue
        if current is not None:
            continue
        bullet = re.match(r'^-\s+`([^`]+)`\s*:', line)
        if bullet and bullet.group(1) not in names:
            names.append(bullet.group(1))
    return names


STYLE_BLOCK = re.compile(r"<style\b[^>]*>.*?</style\s*>", re.DOTALL)
SCRIPT_BLOCK = re.compile(r"<script\b[^>]*>.*?</script\s*>", re.DOTALL)


FILE_RE = re.compile(r"File:\s*(sketch[a-z0-9.-]*\.html)")


def variation_file_map(md_text):
    """Return the ordered (variation, file) pairs that the File lines name.

    A `###` subsection names its file in a File line right after its heading.
    A top-level bullet names its file inline. A bullet with no File line
    introduces a subsection, which names the file.
    """
    m = re.search(r'^## Variations\s*$', md_text, re.M)
    if not m:
        return []
    rest = md_text[m.end():]
    n = re.search(r'^## ', rest, re.M)
    section = rest[:n.start()] if n else rest
    result = []
    current = None
    for raw in section.splitlines():
        line = raw.rstrip()
        heading = re.match(r'^###\s+`([^`]+)`', line)
        if heading:
            current = heading.group(1)
            continue
        found = FILE_RE.search(line)
        if not found:
            continue
        filename = found.group(1)
        if current is not None:
            if not any(name == current for name, _ in result):
                result.append((current, filename))
            continue
        bullet = re.match(r'^-\s+`([^`]+)`', line)
        if bullet:
            name = bullet.group(1)
            if not any(nm == name for nm, _ in result):
                result.append((name, filename))
    return result


def state_ids(html_text):
    """Return the set of data-state values that name a state.

    A CSS selector such as [data-state="channel"] and a template literal such
    as data-state="${state}" are not states, so style and script blocks go
    first.
    """
    text = STYLE_BLOCK.sub("", html_text)
    text = SCRIPT_BLOCK.sub("", text)
    return set(re.findall(r'data-state="([a-z0-9-]+)"', text))


def owns(name, state):
    """Return True when the state belongs to the variation name."""
    return state == name or state.startswith(name + "-")


def check_variation_files(root):
    """Fail when a pattern's variation files do not match its record.

    The record is the Variations section of pattern.md: its bullets and its
    subsections name the variations, and its File lines name the file of each.
    A state belongs to a variation when its id equals the name or starts with
    the name and a hyphen. A variation file holds only its own states. The
    base sketch holds the base states and the states of a variation whose File
    line names sketch.html.
    """
    findings = []
    repo = root.parent
    files, walk_findings = scan_tree(root, repo)
    findings.extend(walk_findings)
    for pattern_md in sorted(f for f in files if f.name == "pattern.md" and f.parent.parent.parent == root):
        rel = str(pattern_md.parent.relative_to(root))
        md_text = pattern_md.read_text(encoding="utf-8")
        names = variation_names(md_text)
        file_map = variation_file_map(md_text)
        sketch_files = {}
        for path in sorted(pattern_md.parent.glob("sketch*.html")):
            if not inside(path, repo):
                findings.append(f"{path.relative_to(root)}: a symbolic link outside the repository")
                continue
            sketch_files[path.name] = state_ids(path.read_text(encoding="utf-8"))

        if not names:
            for fname in sketch_files:
                if fname != "sketch.html":
                    findings.append(f"{rel}: {fname} in a pattern with no variations")
            continue

        if "sketch.html" not in sketch_files:
            findings.append(f"{rel}: has variations but no sketch.html")

        # Every recorded variation names its file. A variation whose File
        # line is gone has no file to check, so the checker cannot pass it.
        named = {name for name, _ in file_map}
        for name in names:
            if name not in named:
                findings.append(f"{rel}: variation {name} has no File line")

        # The files that the record requires stay required even when their
        # states are gone. A sketch file that the record does not name is
        # extra.
        record_files = {file for _, file in file_map}
        for name, file in file_map:
            if file != "sketch.html" and file not in sketch_files:
                findings.append(f"{rel}: variation {name} names {file}, which is missing")
        for fname in sketch_files:
            if fname != "sketch.html" and fname not in record_files:
                findings.append(f"{rel}: {fname} names no variation")

        def owner(state):
            for name in names:
                if owns(name, state):
                    return name
            return None

        # A state of a variation sits in one file only. A base state can
        # repeat, so it is not counted here.
        state_file = {}
        for fname, states in sketch_files.items():
            for state in states:
                variation = owner(state)
                if variation is None:
                    continue
                if state in state_file:
                    findings.append(f"{rel}: state {state} is in both {state_file[state]} and {fname}")
                else:
                    state_file[state] = fname

        # A variation file holds only the states of its own variation.
        for fname, states in sketch_files.items():
            if fname == "sketch.html":
                continue
            stem = fname[len("sketch-"):-len(".html")]
            for state in states:
                variation = owner(state)
                if variation is not None and variation != stem:
                    findings.append(f"{rel}: {fname} holds state {state}")

        # The base sketch holds the base states and the states of a variation
        # whose File line names sketch.html.
        base_owners = {name for name, file in file_map if file == "sketch.html"}
        for state in sketch_files.get("sketch.html", set()):
            variation = owner(state)
            if variation is not None and variation not in base_owners:
                findings.append(f"{rel}: sketch.html holds state {state} of {variation}")
    return findings


def inside(path, repo):
    return path.resolve().is_relative_to(repo.resolve())


def safe_children(folder, repo):
    """Return the children of folder that stay inside repo, and the outside-link
    findings.

    The folder is checked inside repo before its children are listed. A link
    that resolves outside repo is a finding and is not listed.
    """
    entries = []
    findings = []
    if not inside(folder, repo):
        findings.append(f"{folder.relative_to(repo)}: a symbolic link outside the repository")
        return entries, findings
    if not folder.is_dir():
        return entries, findings
    for path in sorted(folder.iterdir()):
        if not inside(path, repo):
            findings.append(f"{path.relative_to(repo)}: a symbolic link outside the repository")
            continue
        entries.append(path)
    return entries, findings


def scan_tree(folder, repo):
    """Return the files under folder and the outside-link findings.

    Each directory is checked inside repo before its children are listed. A
    directory link inside repo is not followed.
    """
    files = []
    findings = []
    entries, entry_findings = safe_children(folder, repo)
    findings.extend(entry_findings)
    for path in entries:
        if path.is_dir() and not path.is_symlink():
            sub_files, sub_findings = scan_tree(path, repo)
            files.extend(sub_files)
            findings.extend(sub_findings)
        elif path.is_file():
            files.append(path)
    return files, findings


def used_part_findings(rel, part, root):
    match = USED_PART.fullmatch(part)
    if match and NAME_GRAMMAR.fullmatch(match.group(1)):
        record = root / match.group(1) / "pattern.md"
        if record.is_file() and inside(record, root.parent):
            variation = match.group(2)
            if variation is None or variation in variation_names(record.read_text(encoding="utf-8")):
                return []
    return [f"{rel}: the Patterns line names '{part}', which is no pattern or variation"]


def patterns_values(record):
    text = record.read_text(encoding="utf-8")
    if record.name != "sketch.html":
        return PATTERNS_LINE.findall(text), None
    values = PATTERNS_COMMENT.findall(text)
    lines = text.split("\n")
    if len(values) == 1 and (len(lines) < 2 or not PATTERNS_COMMENT.fullmatch(lines[1].strip())):
        return values, "the Patterns comment is not on line 2"
    return values, None


def check_patterns_lines(root):
    repo = root.parent
    findings = []
    records = []
    for folder, name in (
        (root, "pattern.md"),
        (repo / "prototypes", "prototype.md"),
        (repo / "templates", "sketch.html"),
    ):
        files, walk_findings = scan_tree(folder, repo)
        findings.extend(walk_findings)
        for path in files:
            if path.name == name and path.parent.parent.parent == folder:
                records.append(path)
    for record in sorted(records):
        rel = record.relative_to(repo)
        values, problem = patterns_values(record)
        if len(values) != 1:
            findings.append(f"{rel}: {len(values)} Patterns lines, not 1")
            continue
        if problem:
            findings.append(f"{rel}: {problem}")
            continue
        value = values[0].strip()
        if value == "none":
            continue
        for part in value.split(";"):
            findings.extend(used_part_findings(rel, part.strip(), root))
    return findings


def check_template_folders(templates):
    """Fail when a template is not a folder with one sketch.html.

    A template sits in templates/{category}/{name}/sketch.html. A page that
    sits straight in a category folder, a template folder with no sketch.html
    and a file beside the sketch are findings.
    """
    findings = []
    if not templates.is_dir():
        return findings
    repo = templates.parent
    categories, walk_findings = safe_children(templates, repo)
    findings.extend(walk_findings)
    for category in categories:
        if not (category.is_dir() and not category.is_symlink()):
            continue
        entries, walk_findings = safe_children(category, repo)
        findings.extend(walk_findings)
        for entry in entries:
            rel = entry.relative_to(repo)
            if not (entry.is_dir() and not entry.is_symlink()):
                findings.append(f"{rel}: a template is a folder, not a file")
                continue
            if not (entry / "sketch.html").is_file():
                findings.append(f"{rel}: no sketch.html")
            extras, walk_findings = safe_children(entry, repo)
            findings.extend(walk_findings)
            for extra in extras:
                if extra.name != "sketch.html":
                    findings.append(f"{extra.relative_to(repo)}: not part of a template")
    return findings


def check_prototypes(prototypes):
    """Fail when a prototype does not match its record.

    A prototype sits in prototypes/{category}/{name}/. Its prototype.md names each side of
    the prototype by its sketch file, and each state of each side. Each sketch has
    a record with the same name and the suffix .md, and that record names each
    state of the sketch too.
    """
    findings = []
    if not prototypes.is_dir():
        return findings
    repo = prototypes.parent
    categories, walk_findings = safe_children(prototypes, repo)
    findings.extend(walk_findings)
    for category in categories:
        if not (category.is_dir() and not category.is_symlink()):
            continue
        records, walk_findings = safe_children(category, repo)
        findings.extend(walk_findings)
        for prototype in records:
            if not (prototype.is_dir() and not prototype.is_symlink()):
                continue
            rel = prototype.relative_to(repo)
            record = prototype / "prototype.md"
            if not inside(record, repo):
                findings.append(f"{record.relative_to(repo)}: a symbolic link outside the repository")
                continue
            if not record.is_file():
                findings.append(f"{rel}: no prototype.md")
                continue
            record_text = record.read_text(encoding="utf-8")
            pages = sorted(prototype.glob("*.html"))
            if not pages:
                findings.append(f"{rel}: no sketch")
            for page in pages:
                if not inside(page, repo):
                    findings.append(f"{page.relative_to(repo)}: a symbolic link outside the repository")
                    continue
                if f"`{page.name}`" not in record_text:
                    findings.append(f"{rel}: prototype.md does not name {page.name}")
                states = state_ids(page.read_text(encoding="utf-8"))
                if not states:
                    findings.append(f"{rel}: {page.name} has no state")
                side_record = page.with_suffix(".md")
                side_text = ""
                if not inside(side_record, repo):
                    findings.append(f"{side_record.relative_to(repo)}: a symbolic link outside the repository")
                elif side_record.is_file():
                    side_text = side_record.read_text(encoding="utf-8")
                else:
                    findings.append(f"{rel}: {page.name} has no {side_record.name}")
                for state in sorted(states):
                    if f"`{state}`" not in record_text:
                        findings.append(f"{rel}: prototype.md does not name state {state} of {page.name}")
                    if side_record.is_file() and f"`{state}`" not in side_text:
                        findings.append(f"{rel}: {side_record.name} does not name state {state}")
            for record_file in sorted(prototype.glob("*.md")):
                if not inside(record_file, repo):
                    findings.append(f"{record_file.relative_to(repo)}: a symbolic link outside the repository")
                    continue
                if record_file.name != "prototype.md" and not record_file.with_suffix(".html").is_file():
                    findings.append(f"{rel}: {record_file.name} has no sketch")
    return findings


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", help="patterns directory to check instead of the repository one")
    args = parser.parse_args(argv)
    root = pathlib.Path(args.root) if args.root else ROOT / "patterns"
    repo = root.parent
    findings = []
    for name in ROOTS:
        folder = root if name == "patterns" else repo / name
        if folder.is_dir():
            findings.extend(check_tree(folder))
    findings.extend(check_names(root))
    findings.extend(check_variation_files(root))
    findings.extend(check_patterns_lines(root))
    findings.extend(check_template_folders(repo / "templates"))
    findings.extend(check_prototypes(repo / "prototypes"))
    if findings:
        print("\n".join(findings), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
