#!/usr/bin/env python3
"""Move shared sketch components from records into the kit (#121, part 2 of 3).

For each record page, this script:
  * removes the `/* New component: ... */` comments of the components that moved into the kit,
  * removes the shared CSS rules of those components (the rules that appear in 2 or more records,
    plus the kit-class modifiers sketch-input code/quiet and sketch-chip soft, which appear once),
  * keeps record-specific rules that differ from the shared form,
  * updates the file header that lists "New components, for a later kit issue",
  * adds the `pill` class to `sketch-button soft` buttons whose record baked the pill radius into
    the soft rule, and
  * removes the shared `run_line` keyframes of the media-button component.

The kit additions live in assets/sketch.css; this script only removes the copies from the records.
Run: python3 scripts/cleanup.py
"""
import pathlib
import re
import sys

REPO = pathlib.Path(__file__).resolve().parent.parent
ROOTS = ["patterns", "templates", "prototypes"]

# Head classes of every component that moved into the kit, including their sub-parts.
MOVED_HEADS = {
    "sketch-button", "sketch-icon-button", "sketch-input-group", "sketch-addon",
    "sketch-link", "sketch-tooltip", "sketch-tooltip-anchor", "sketch-badge",
    "sketch-skeleton", "sketch-disc", "sketch-segmented", "sketch-media",
    "sketch-media-button", "sketch-row-card", "sketch-dot", "sketch-dialog",
    "sketch-count", "sketch-counter", "sketch-drawer", "sketch-drawer-head",
    "sketch-drawer-body", "sketch-drawer-foot", "sketch-combobox", "sketch-combobox-list",
    "sketch-choice-card", "sketch-dropzone", "sketch-grip", "sketch-browser",
    "sketch-info-button", "sketch-nav-trigger",
}
# New components (not already in the kit): their shared rules move even outside a
# `New component` block, because a transitions or keyframes section may hold them.
NEW_HEADS = {
    "sketch-input-group", "sketch-addon", "sketch-link", "sketch-tooltip",
    "sketch-tooltip-anchor", "sketch-skeleton", "sketch-disc", "sketch-media",
    "sketch-media-button", "sketch-row-card", "sketch-dot", "sketch-count",
    "sketch-counter", "sketch-drawer", "sketch-drawer-head", "sketch-drawer-body",
    "sketch-drawer-foot", "sketch-combobox", "sketch-combobox-list", "sketch-choice-card",
    "sketch-dropzone", "sketch-grip", "sketch-browser", "sketch-info-button",
    "sketch-nav-trigger",
}
# Base names used by `/* New component: NAME ... */` comments of the moved components.
MOVED_BASES = {
    "sketch-button", "sketch-icon-button", "sketch-input-group", "sketch-link",
    "sketch-tooltip", "sketch-badge", "sketch-skeleton", "sketch-disc",
    "sketch-segmented", "sketch-media-button", "sketch-row-card", "sketch-dot",
    "sketch-dialog", "sketch-count", "sketch-counter", "sketch-drawer",
    "sketch-combobox", "sketch-choice-card", "sketch-dropzone", "sketch-grip",
    "sketch-browser", "sketch-info-button", "sketch-nav-trigger",
    "sketch-input", "sketch-chip",
}
RECURSE_ATRULES = {"@media", "@supports", "@layer", "@starting-style", "@container"}
COMMENT_RE = re.compile(r"/\*.*?\*/", re.DOTALL)

# Record-specific rules that must stay in their records even though they repeat.
# Each is the normalized rule text (see norm_rule).
KEEP_LOCAL = {
    "[data-sketch] .sketch-icon-button.quiet{ border-color: transparent; border-radius: 50%; background: none; }",
    "[data-sketch] .sketch-input-group > .sketch-input{ min-height: 44px; }",
    "[data-sketch] button.sketch-addon{ min-height: 44px; margin-right: -12px; padding: 0 14px; border: 0; border-left: 1px solid var(--sketch-muted); background: none; color: var(--sketch-ink); cursor: pointer; }",
    "[data-sketch] .sketch-link{ display: inline-flex; align-items: center; gap: 4px; min-height: 44px; padding: 0; border: 0; background: none; text-decoration: underline; text-decoration-color: var(--sketch-muted); text-underline-offset: 3px; cursor: pointer; justify-self: start; }",
    "[data-sketch] .sketch-link{ display: inline-flex; align-items: center; gap: 4px; min-height: 44px; padding: 0; border: 0; background: none; color: inherit; font: inherit; text-decoration: underline; text-decoration-color: var(--sketch-muted); text-underline-offset: 3px; cursor: pointer; }",
    "[data-sketch] .sketch-addon{ display: inline-grid; place-items: center; flex: none; padding: 0 0 0 12px; background: none; border: 0; color: var(--sketch-muted); white-space: nowrap; }",
    "[data-sketch] .sketch-input-group:has([aria-invalid=\"true\"]){ box-shadow: inset 0 0 0 1.5px var(--sketch-ink); }",
    "[data-sketch] .sketch-button.quiet{ padding-inline: 10px; background: none; border-color: transparent; color: var(--sketch-ink); }",
    "[data-sketch] .sketch-button.quiet[aria-expanded=\"true\"]{ background: color-mix(in srgb, var(--sketch-ink) 18%, transparent); }",
    "[data-sketch] .sketch-dot{ position: absolute; top: 8px; right: 4px; width: 7px; height: 7px; border-radius: 50%; background: currentColor; }",
    "[data-sketch] .sketch-dot.hollow{ background: none; box-shadow: inset 0 0 0 1.5px currentColor; }",
    "[data-sketch] .sketch-addon{ display: inline-grid; place-items: center; flex: none; padding: 0 0 0 12px; color: var(--sketch-muted); white-space: nowrap; }",
    "[data-sketch] .sketch-addon:last-child{ min-width: 44px; padding: 0 12px; border-left: 1px solid var(--sketch-muted); border-radius: 0 16px 15px 0; color: var(--sketch-ink); }",
    "[data-sketch] .sketch-button.small .sketch-icon{ width: 14px; height: 14px; }",
}

# Records whose soft button bakes the pill radius into the soft rule.
PILL_FILES = {
    "patterns/analytics/usage-overview/sketch.html",
    "patterns/data/new-item/sketch-live-preview.html",
    "patterns/data/new-item/sketch-steps.html",
    "patterns/data/new-item/sketch.html",
    "patterns/onboarding/feature-banner/sketch.html",
    "patterns/onboarding/feature-tour/sketch.html",
    "patterns/settings/plans-and-billing/sketch.html",
    "patterns/settings/rule-list/sketch.html",
}
# Records that share the media-button "run_line" keyframes.
RUN_LINE_FILES = {
    "patterns/marketing/feature-preview/sketch-wide-slides.html",
    "patterns/marketing/feature-preview/sketch-tabs.html",
    "patterns/marketing/feature-preview/sketch-steps-carousel.html",
    "patterns/marketing/feature-preview/sketch.html",
}

# Declarations appended to a record rule so a new shared kit rule cannot change it.
# (file, selector) -> declarations inserted before the closing brace.
RULE_APPENDS = {
    ("patterns/data/document-match/sketch.html", "[data-sketch] .sketch-link"):
        "display: block; min-height: 0; align-items: normal; gap: normal; text-underline-offset: auto;",
}


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def strip_comments(css):
    return COMMENT_RE.sub(" ", css)


def first_class_in_compound(comp):
    i = 0
    n = len(comp)
    while i < n:
        ch = comp[i]
        if ch == ":" and i + 1 < n and (comp[i + 1].isalpha() or comp[i + 1] == "-"):
            j = i + 1
            while j < n and (comp[j].isalnum() or comp[j] == "-"):
                j += 1
            if j < n and comp[j] == "(":
                depth = 1
                k = j + 1
                while k < n and depth > 0:
                    if comp[k] == "(":
                        depth += 1
                    elif comp[k] == ")":
                        depth -= 1
                    k += 1
                i = k
                continue
        if ch == ".":
            m = re.match(r"\.([A-Za-z][A-Za-z0-9_-]*)", comp[i:])
            if m:
                return m.group(1)
        i += 1
    return None


def split_combinators(sel):
    parts, depth, cur = [], 0, []
    for ch in sel:
        if ch in "([":
            depth += 1
        elif ch in ")]":
            depth -= 1
        if depth == 0 and (ch.isspace() or ch in ">+~"):
            if cur:
                parts.append("".join(cur).strip())
                cur = []
        else:
            cur.append(ch)
    if cur:
        parts.append("".join(cur).strip())
    return [p for p in parts if p]


def split_top_commas(text):
    parts, depth, cur = [], 0, []
    for ch in text:
        if ch in "([":
            depth += 1
        elif ch in ")]":
            depth -= 1
        if ch == "," and depth == 0:
            parts.append("".join(cur).strip())
            cur = []
        else:
            cur.append(ch)
    if cur:
        parts.append("".join(cur).strip())
    return [p for p in parts if p]


def head_classes(selector_list):
    heads = []
    for sel in split_top_commas(selector_list):
        s = re.sub(r"^\s*\[data-sketch\]\s*", "", sel).strip()
        comps = split_combinators(s)
        if comps:
            heads.append(first_class_in_compound(comps[0]))
        else:
            heads.append(None)
    return heads


def norm_rule(header, body):
    return norm(header + "{" + body + "}")


def parse_items(css, base=0):
    """Parse a stylesheet into a list of items with absolute char offsets.

    Each item is a dict: kind ('comment', 'rule', 'atrule'), start, end, header, body,
    body_start. `base` is added to every offset so nested calls stay absolute.
    """
    items = []
    i = 0
    n = len(css)
    while i < n:
        # Skip whitespace between items.
        j = i
        while j < n and css[j].isspace():
            j += 1
        if j >= n:
            break
        # A comment.
        if css.startswith("/*", j):
            k = css.find("*/", j)
            if k == -1:
                break
            items.append({"kind": "comment", "start": base + j, "end": base + k + 2, "text": css[j:k + 2]})
            i = k + 2
            continue
        # A rule or at-rule: read up to the matching { ... }.
        depth = 0
        k = j
        header_chars = []
        while k < n:
            ch = css[k]
            if ch in "([":
                depth += 1
            elif ch in ")]":
                depth -= 1
            if ch == "{" and depth == 0:
                break
            header_chars.append(ch)
            k += 1
        if k >= n:
            break
        header = "".join(header_chars).strip()
        body_start = k + 1
        depth = 1
        k = body_start
        while k < n and depth > 0:
            ch = css[k]
            if ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
                if depth == 0:
                    break
            k += 1
        body = css[body_start:k]
        kind = "atrule" if header.lstrip().startswith("@") else "rule"
        items.append({"kind": kind, "start": base + j, "end": base + k + 1, "header": header,
                      "body": body, "body_start": base + body_start})
        i = k + 1
    return items


def is_explicit_modifier(header):
    """Kit-class modifiers that move even though they appear once."""
    h = header
    if ".sketch-input.code" in h or ".sketch-input.quiet" in h:
        return "sketch-input" in head_classes(h)
    if ".sketch-chip.soft" in h:
        return "sketch-chip" in head_classes(h)
    return False


def rule_should_move(header, body, counts, moved):
    """A simple rule moves when every head is a moved class and the rule is shared,
    or it is an explicit kit-class modifier. New-component rules move even outside a
    `New component` block; kit-class rules move only inside one."""
    if is_explicit_modifier(header):
        return True
    heads = head_classes(header)
    if not heads or any(h not in MOVED_HEADS for h in heads):
        return False
    key = norm_rule(header, body)
    if key in KEEP_LOCAL:
        return False
    if counts.get(key, 0) < 3:
        return False
    if all(h in NEW_HEADS for h in heads):
        return True
    return moved


def collect_counts(files):
    """Count distinct shared rules: new-component rules anywhere, kit-class rules only
    inside a moved `New component` block. Recurses into at-rules."""
    counts = {}

    def walk(css, moved, seen):
        for item in parse_items(css):
            if item["kind"] == "comment":
                cm = re.search(r"New component:\s*([^\s.*]+)", item["text"])
                moved = bool(cm and cm.group(1) in MOVED_BASES)
                continue
            if item["kind"] == "rule":
                heads = head_classes(item["header"])
                if not heads or any(h not in MOVED_HEADS for h in heads):
                    continue
                if is_explicit_modifier(item["header"]):
                    continue
                if not moved and not all(h in NEW_HEADS for h in heads):
                    continue
                key = norm_rule(item["header"], item["body"])
                if key not in seen:
                    seen.add(key)
                    counts[key] = counts.get(key, 0) + 1
                continue
            walk(item["body"], moved, seen)

    for f in files:
        text = f.read_text(encoding="utf-8")
        for m in re.finditer(r"<style\b([^>]*)>(.*?)</style\s*>", text, re.DOTALL):
            if "data-sketch-kit" in m.group(1):
                continue
            walk(m.group(2), False, set())
    return counts


def process_css(css, counts):
    """Return css with moved rules and moved New-component comments removed.

    A moved rule is removed only while inside a moved component block. An at-rule is
    removed whole when every item inside it is removed; otherwise the wrapper stays and
    its moved inner rules are removed. Nested at-rules are handled the same way.
    """
    items = parse_items(css)
    remove = set()  # absolute char spans within css

    def walk(item_list, moved):
        for item in item_list:
            if item["kind"] == "comment":
                m = re.search(r"New component:\s*([^\s.*]+)", item["text"])
                if m and m.group(1) in MOVED_BASES:
                    remove.add((item["start"], item["end"]))
                    moved = True
                else:
                    moved = False
                continue
            if item["kind"] == "rule":
                if rule_should_move(item["header"], item["body"], counts, moved):
                    remove.add((item["start"], item["end"]))
                continue
            # at-rule: recurse and drop the wrapper when every inner item is removed.
            inner = parse_items(item["body"], item["body_start"])
            walk(inner, moved)
            if inner and all((sub["start"], sub["end"]) in remove for sub in inner):
                remove.add((item["start"], item["end"]))
                for sub in inner:
                    remove.discard((sub["start"], sub["end"]))

    walk(items, False)

    if not remove:
        return css
    out = []
    prev = 0
    for s, e in sorted(remove):
        if s < prev:
            continue
        out.append(css[prev:s])
        prev = e
    out.append(css[prev:])
    return "".join(out)


def collapse_blanks(text):
    """Collapse runs of blank lines down to one, so removed rules leave no gaps."""
    return re.sub(r"(\n[ \t]*){3,}", "\n\n", text)


def clean_file(f, counts, stats):
    rel = str(f.relative_to(REPO))
    text = f.read_text(encoding="utf-8")
    edits = []  # (start, end, replacement)

    # 1. Process each non-kit <style> block.
    for m in re.finditer(r"<style\b([^>]*)>(.*?)</style\s*>", text, re.DOTALL):
        if "data-sketch-kit" in m.group(1):
            continue
        css = m.group(2)
        new_css = process_css(css, counts)
        if new_css != css:
            new_css = collapse_blanks(new_css)
            body_start = m.start(2)
            edits.append((body_start, m.end(2), new_css))

    # 2. Remove the shared run_line keyframes.
    if rel in RUN_LINE_FILES:
        for km in re.finditer(r"@keyframes run_line\s*\{[^{}]*\}", text):
            edits.append((km.start(), km.end(), ""))

    # 3. Add pill to soft buttons whose record baked the radius into soft.
    if rel in PILL_FILES:
        for pm in re.finditer(r'class="sketch-button soft"', text):
            edits.append((pm.start(), pm.end(), 'class="sketch-button soft pill"'))

    # 4. Update the header line that lists New components.
    for hm in re.finditer(r"(\n?[ \t]*)(New (?:components|parts), for a later kit issue: [^\n]*)", text):
        new_comment = clean_header(hm.group(2))
        if new_comment != hm.group(2):
            edits.append((hm.start(2), hm.end(2), new_comment))

    # 5. Add declarations to record rules that must resist a new shared kit rule.
    for (app_rel, sel), decls in RULE_APPENDS.items():
        if rel != app_rel:
            continue
        for rm in re.finditer(re.escape(sel) + r"\s*\{[^}]*\}", text):
            if decls.strip() in rm.group(0):
                continue
            close = rm.end() - 1  # the closing brace
            j = close - 1
            while j >= 0 and text[j] in " \t\n":
                j -= 1
            sep = "" if (j >= 0 and text[j] == ";") else ";"
            edits.append((close, close, sep + " " + decls))

    if not edits:
        return 0

    # Apply edits from the end so offsets stay valid.
    edits.sort(key=lambda e: e[0])
    parts = []
    prev = 0
    for s, e, rep in edits:
        parts.append(text[prev:s])
        parts.append(rep)
        prev = e
    parts.append(text[prev:])
    new_text = "".join(parts)
    if new_text != text:
        f.write_text(new_text, encoding="utf-8")
        stats[f] = len(edits)
        return len(edits)
    return 0


# Longest names first, so sketch-input-group matches before sketch-input.
MOVED_NAMES = "|".join([
    "sketch-icon-button", "sketch-input-group", "sketch-media-button", "sketch-nav-trigger",
    "sketch-choice-card", "sketch-combobox-list", "sketch-tooltip-anchor", "sketch-info-button",
    "sketch-row-card", "sketch-drawer-body", "sketch-drawer-foot", "sketch-drawer-head",
    "sketch-dropzone", "sketch-browser", "sketch-skeleton", "sketch-segmented", "sketch-combobox",
    "sketch-tooltip", "sketch-counter", "sketch-badge", "sketch-button", "sketch-dialog",
    "sketch-input", "sketch-chip", "sketch-disc", "sketch-count", "sketch-drawer", "sketch-link",
    "sketch-grip", "sketch-dot", "sketch-addon",
])
MOVED_ITEM = re.compile(r"^(?:and\s+)?(?:the\s+buttons\s+)?(?:" + MOVED_NAMES + r")\b", re.I)


def clean_header(line):
    """Drop the moved components from a header line, keeping the rest readable."""
    prefix = re.match(r"(New (?:components|parts), for a later kit issue:\s*)", line)
    if not prefix:
        return line
    end = line[prefix.end():].strip()
    if end.lower() == "none":
        return line
    m = re.match(r"^(.*?\.)\s*(Glyphs?:.*?)?\s*$", end, re.DOTALL)
    if not m:
        return line
    list_part = m.group(1)
    glyphs_part = (m.group(2) or "").strip()
    kept = []
    for piece in list_part.split(","):
        p = piece.strip()
        p2 = p.rstrip(".").strip()
        if not p2:
            continue
        if MOVED_ITEM.match(p2):
            continue
        kept.append(p2)
    if kept:
        new_body = ", ".join(kept).rstrip(", ") + "."
    else:
        new_body = ""
    if glyphs_part:
        new_body = (new_body + " " if new_body else "") + glyphs_part
    new_body = new_body.strip()
    if not new_body:
        new_body = "none"
    return prefix.group(1) + new_body


def main():
    files = []
    for root in ROOTS:
        files.extend(sorted((REPO / root).rglob("*.html")))
    counts = collect_counts(files)
    stats = {}
    total = 0
    for f in files:
        total += clean_file(f, counts, stats)
    print(f"cleanup: {total} edits across {len(stats)} files")
    for f, n in sorted(stats.items(), key=lambda kv: -kv[1]):
        print(f"  {n:3d}  {f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
