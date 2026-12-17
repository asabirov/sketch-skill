#!/usr/bin/env python3
"""Check that the library holds no source identifiers.

The library has 3 roots: `patterns/`, `templates/` and `prototypes/`. The checker
fails on a Source note or a web address in a file of a root, on a component
reference that names no pattern, on a pattern, a prototype or a template record
without one Patterns line of patterns and variations, and on a template or a
prototype whose folder does not follow its layout.
"""

import argparse
import errno
import json
import os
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


def check_text(rel, text):
    findings = []
    if has_source_note(text):
        findings.append(f"{rel}: Source line")
    if URL.search(text.replace(XML_NAMESPACE, "")):
        findings.append(f"{rel}: web address")
    return findings


def check_file(path):
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return [f"{path}: invalid encoding"]
    return check_text(path, text)


def check_tree(root):
    findings = []
    walker = Walker(root, root.parent)
    try:
        findings.extend(walker.findings)
        for entry in walker.entries:
            if entry.is_dir:
                continue
            try:
                text = entry.read()
            except UnicodeDecodeError:
                findings.append(f"{entry.rel}: invalid encoding")
                continue
            findings.extend(check_text(entry.rel, text))
    finally:
        walker.close()
    return findings


def load_map(root):
    """Read the name map and return it with the outside-link findings.

    The scripts folder is walked with directory file descriptors, so a link in
    the path of the map is never followed and each link outside the repository
    is a finding.
    """
    repo = root.parent
    walker = Walker(repo / "scripts", repo)
    data = {}
    try:
        for entry in walker.entries:
            if entry.is_dir:
                continue
            if entry.rel == pathlib.Path("scripts") / "name_map.json":
                try:
                    data = json.loads(entry.read())
                except (OSError, ValueError):
                    data = {}
                break
    finally:
        walker.close()
    return {
        "library": set(data.get("library", {})),
        "templates": set(data.get("templates", {})),
    }, walker.findings


def categories_of(root, name_map, repo):
    """Return the known categories: the library folders and the map keys."""
    categories = set()
    walker = Walker(root, repo)
    try:
        root_rel = root.relative_to(repo)
        for entry in walker.entries:
            if entry.is_dir and entry.rel.parent == root_rel:
                categories.add(entry.name)
    finally:
        walker.close()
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
    name_map, map_findings = load_map(root)
    repo = root.parent
    categories = categories_of(root, name_map, repo)
    regex = name_regex(categories)
    findings = set(map_findings)
    seen = {}
    walkers = []
    try:
        for folder, prefix in (
            (root, ""),
            (repo / "templates", "templates/"),
            (repo / "prototypes", "prototypes/"),
            (repo / "references", "references/"),
        ):
            walker = Walker(folder, repo)
            walkers.append(walker)
            findings.update(walker.findings)
            folder_rel = folder.relative_to(repo)
            for entry in walker.entries:
                if entry.is_dir:
                    continue
                if entry.rel.suffix in (".md", ".html", ".json", ".py"):
                    seen[prefix + str(entry.rel.relative_to(folder_rel))] = entry
        docs = Walker(repo / "docs", repo)
        walkers.append(docs)
        findings.update(docs.findings)
        for entry in docs.entries:
            if entry.is_dir:
                continue
            if entry.rel.parent == pathlib.Path("docs") and entry.name in ("library.md", "prototypes.md"):
                seen["docs/" + entry.name] = entry
        for rel, entry in sorted(seen.items()):
            if "name_map.json" in rel:
                continue
            try:
                text = entry.read()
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
            if entry.rel.suffix == ".html":
                findings.update(pattern_element_findings(rel, text, name_map, root))
                findings.update(element_text_findings(rel, text, name_map, root))
        return sorted(findings)
    finally:
        for walker in walkers:
            walker.close()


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
    walker = Walker(root, root.parent)
    try:
        findings.extend(walker.findings)
        root_rel = root.relative_to(root.parent)
        siblings = {}
        for entry in walker.entries:
            siblings.setdefault(entry.rel.parent, []).append(entry)
        for pattern_md in sorted(
            (e for e in walker.entries if not e.is_dir and e.name == "pattern.md" and e.rel.parent.parent.parent == root_rel),
            key=lambda e: str(e.rel),
        ):
            rel = str(pattern_md.rel.parent.relative_to(root_rel))
            md_text = pattern_md.read()
            names = variation_names(md_text)
            file_map = variation_file_map(md_text)
            sketch_files = {}
            for sibling in siblings.get(pattern_md.rel.parent, ()):
                if sibling.is_dir:
                    continue
                if sibling.name.startswith("sketch") and sibling.name.endswith(".html"):
                    sketch_files[sibling.name] = state_ids(sibling.read())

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
    finally:
        walker.close()
    return findings


class Entry:
    """One real file or directory under a walked root."""

    __slots__ = ("name", "rel", "is_dir", "_parent_fd")

    def __init__(self, name, rel, is_dir, parent_fd):
        self.name = name
        self.rel = rel
        self.is_dir = is_dir
        self._parent_fd = parent_fd

    def read(self):
        """Return the text of a file without following a link."""
        fd = os.open(self.name, os.O_RDONLY | os.O_NOFOLLOW, dir_fd=self._parent_fd)
        with os.fdopen(fd, encoding="utf-8") as stream:
            return stream.read()


class Walker:
    """Walk one folder with directory fds and hold them until close().

    Every directory is opened with O_DIRECTORY and O_NOFOLLOW, and every child
    is opened relative to its parent directory, so a symbolic link is never
    followed. Each link that resolves outside repo is a finding.
    """

    def __init__(self, folder, repo):
        self.repo = repo
        self.repo_resolved = repo.resolve()
        self._fds = []
        self.entries = []
        self.findings = []
        self._open(folder)

    def _open(self, folder):
        if folder.is_symlink():
            self._report(folder.relative_to(self.repo))
            return
        try:
            fd = os.open(folder, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        except OSError as problem:
            if problem.errno == errno.ELOOP:
                self._report(folder.relative_to(self.repo))
            elif problem.errno not in (errno.ENOENT, errno.ENOTDIR):
                raise
            return
        self._fds.append(fd)
        self._walk(fd, folder.relative_to(self.repo))

    def _walk(self, fd, rel):
        with os.scandir(fd) as children:
            for child in sorted(children, key=lambda entry: entry.name):
                child_rel = rel / child.name
                if child.is_symlink():
                    self._report(child_rel)
                    continue
                if child.is_dir(follow_symlinks=False):
                    try:
                        child_fd = os.open(
                            child.name,
                            os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW,
                            dir_fd=fd,
                        )
                    except OSError:
                        continue
                    self._fds.append(child_fd)
                    self.entries.append(Entry(child.name, child_rel, True, fd))
                    self._walk(child_fd, child_rel)
                elif child.is_file(follow_symlinks=False):
                    self.entries.append(Entry(child.name, child_rel, False, fd))

    def _report(self, rel):
        try:
            resolved = (self.repo / rel).resolve()
        except OSError:
            return
        if not resolved.is_relative_to(self.repo_resolved):
            self.findings.append(f"{rel}: a symbolic link outside the repository")

    def close(self):
        for fd in self._fds:
            os.close(fd)
        self._fds = []


def used_part_findings(rel, part, pattern_entries):
    match = USED_PART.fullmatch(part)
    if match and NAME_GRAMMAR.fullmatch(match.group(1)):
        entry = pattern_entries.get(match.group(1) + "/pattern.md")
        if entry is not None:
            variation = match.group(2)
            if variation is None or variation in variation_names(entry.read()):
                return []
    return [f"{rel}: the Patterns line names '{part}', which is no pattern or variation"]


def patterns_values(record):
    text = record.read()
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
    pattern_entries = {}
    records = []
    walkers = []
    try:
        for folder, name in (
            (root, "pattern.md"),
            (repo / "prototypes", "prototype.md"),
            (repo / "templates", "sketch.html"),
        ):
            walker = Walker(folder, repo)
            walkers.append(walker)
            findings.extend(walker.findings)
            folder_rel = folder.relative_to(repo)
            for entry in walker.entries:
                if entry.is_dir:
                    continue
                if folder == root and entry.name == "pattern.md":
                    pattern_entries[str(entry.rel.relative_to(folder_rel))] = entry
                if entry.name == name and entry.rel.parent.parent.parent == folder_rel:
                    records.append(entry)
        for record in sorted(records, key=lambda e: str(e.rel)):
            rel = str(record.rel)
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
                findings.extend(used_part_findings(rel, part.strip(), pattern_entries))
        return findings
    finally:
        for walker in walkers:
            walker.close()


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
    walker = Walker(templates, repo)
    try:
        findings.extend(walker.findings)
        children = {}
        for entry in walker.entries:
            children.setdefault(entry.rel.parent, []).append(entry)
        for category in children.get(pathlib.Path("templates"), ()):
            if not category.is_dir:
                continue
            for entry in children.get(category.rel, ()):
                if not entry.is_dir:
                    findings.append(f"{entry.rel}: a template is a folder, not a file")
                    continue
                names = {child.name for child in children.get(entry.rel, ())}
                if "sketch.html" not in names:
                    findings.append(f"{entry.rel}: no sketch.html")
                for extra in children.get(entry.rel, ()):
                    if extra.name != "sketch.html":
                        findings.append(f"{extra.rel}: not part of a template")
    finally:
        walker.close()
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
    walker = Walker(prototypes, repo)
    try:
        findings.extend(walker.findings)
        children = {}
        for entry in walker.entries:
            children.setdefault(entry.rel.parent, []).append(entry)
        for category in children.get(pathlib.Path("prototypes"), ()):
            if not category.is_dir:
                continue
            for prototype in children.get(category.rel, ()):
                if not prototype.is_dir:
                    continue
                rel = str(prototype.rel)
                contents = children.get(prototype.rel, ())
                record = next((e for e in contents if e.name == "prototype.md"), None)
                if record is None:
                    findings.append(f"{rel}: no prototype.md")
                    continue
                record_text = record.read()
                pages = sorted(
                    (e for e in contents if not e.is_dir and e.rel.suffix == ".html"),
                    key=lambda e: e.name,
                )
                if not pages:
                    findings.append(f"{rel}: no sketch")
                for page in pages:
                    if f"`{page.name}`" not in record_text:
                        findings.append(f"{rel}: prototype.md does not name {page.name}")
                    states = state_ids(page.read())
                    if not states:
                        findings.append(f"{rel}: {page.name} has no state")
                    side = next(
                        (e for e in contents if not e.is_dir and e.rel == page.rel.with_suffix(".md")),
                        None,
                    )
                    side_text = ""
                    if side is None:
                        findings.append(f"{rel}: {page.name} has no {page.rel.with_suffix('.md').name}")
                    else:
                        side_text = side.read()
                    for state in sorted(states):
                        if f"`{state}`" not in record_text:
                            findings.append(f"{rel}: prototype.md does not name state {state} of {page.name}")
                        if side is not None and f"`{state}`" not in side_text:
                            findings.append(f"{rel}: {side.name} does not name state {state}")
                for record_file in sorted(
                    (e for e in contents if not e.is_dir and e.rel.suffix == ".md"),
                    key=lambda e: e.name,
                ):
                    if record_file.name != "prototype.md" and not any(
                        e.rel == record_file.rel.with_suffix(".html") for e in contents
                    ):
                        findings.append(f"{rel}: {record_file.name} has no sketch")
    finally:
        walker.close()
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
