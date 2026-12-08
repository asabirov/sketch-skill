#!/usr/bin/env python3
"""Regenerate the README example and the visual library pictures.

Usage, from the repository root:

    python3 docs/render.py                 # assets/preview.png, every thumbnail, docs/templates.md
    python3 docs/render.py --preview-only  # only assets/preview.png
    python3 docs/render.py --library-only  # only the thumbnails and docs/templates.md

Requirements: Python 3 with Pillow, and the `agent-browser` CLI in PATH.
The script inlines the kit, embeds the Geist font, captures each page with
agent-browser's headless Chrome, and reduces each library thumbnail to 16 colours.
"""

import base64
import functools
import hashlib
import http.server
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import threading

REPO = pathlib.Path(__file__).resolve().parent.parent
AGENT_BROWSER = shutil.which("agent-browser")
FONT_PATH = REPO / "assets" / "fonts" / "Geist-Variable.woff2"
FONT_SHA256 = "28258d0621216948416a859d32487ab6ad1c9effa0d08795698e70be3c917630"

# The order of the categories in the README "Template categories" table.
CATEGORY_ORDER = [
    "board", "chart", "checkout", "conversation", "dashboard", "empty",
    "form", "home", "list", "marketing", "menu", "mobile", "notes",
    "onboarding", "project", "projects", "settings", "sign-in",
]

# Wait for the page and every same-origin iframe to finish loading and fonts.
READY_JS = (
    "[document, ...[...document.querySelectorAll('iframe')].map(f => f.contentDocument)]"
    ".every(d => d && d.readyState === 'complete' && d.fonts.status === 'loaded')"
)
# A template that holds more than one gallery example names each in an Examples
# comment as `#state Label`, one per semicolon.
EXAMPLES = re.compile(r"<!-- Examples: (.*?) -->")


def examples_of(text):
    """Return the gallery examples of a template as (suffix, hash) pairs.

    A template with one picture has no Examples comment, and its one pair is
    ("", None). The suffix is the label in lowercase with spaces as hyphens.
    """
    match = EXAMPLES.search(text)
    if not match:
        return [("", None)]
    examples = []
    for part in match.group(1).split(";"):
        part = part.strip()
        if not part:
            continue
        hash_, label = part.split(None, 1)
        examples.append((label.strip().lower().replace(" ", "-"), hash_))
    return examples


def run(*args):
    subprocess.run(list(args), check=True, capture_output=True, text=True)


def get_font():
    """Return the Geist font bytes, or None when the file is missing or wrong.

    The kit names Geist first in its font stack. A host without Geist draws the
    fallback font, so the pictures would differ between hosts. The file lives
    in the repository next to its license, and its hash must match.
    """
    try:
        data = FONT_PATH.read_bytes()
    except OSError as exc:
        print(f"render: cannot read the Geist font ({exc}); the pictures use the fallback font", file=sys.stderr)
        return None
    if hashlib.sha256(data).hexdigest() != FONT_SHA256:
        print("render: the Geist font has the wrong hash; the pictures use the fallback font", file=sys.stderr)
        return None
    return data


def build(source, font):
    """Print a page as one file: the kit inlined and the Geist font embedded."""
    page = subprocess.run(
        [sys.executable, str(REPO / "assets" / "sketch_inline.py"), str(source)],
        check=True, capture_output=True, text=True,
    ).stdout
    if font:
        font_b64 = base64.b64encode(font).decode()
        face = (
            '<style>@font-face { font-family: Geist; font-weight: 100 900; '
            f'src: url(data:font/woff2;base64,{font_b64}) format("woff2"); }}</style>\n'
        )
        head, mark, rest = page.partition("<title>")
        if not mark:
            sys.exit(f"render: {source} has no <title>")
        page = head + face + mark + rest
    return page


def start_server(directory):
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(directory))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, server.server_address[1]


def shoot(port, path, width, height, scale, out, hash_=None):
    """Capture one page as a PNG at the given viewport size and device scale.

    hash_ opens the page on one state, such as "advanced-idle".
    """
    url = f"http://127.0.0.1:{port}/{path}?theme=light"
    if hash_:
        url += "#" + hash_.lstrip("#")
    run(AGENT_BROWSER, "--session", "sketch-render", "set", "viewport", str(width), str(height), str(scale))
    run(AGENT_BROWSER, "--session", "sketch-render", "open", url)
    run(AGENT_BROWSER, "--session", "sketch-render", "wait", "--fn", READY_JS)
    run(AGENT_BROWSER, "--session", "sketch-render", "screenshot", str(out))


def shrink(folder):
    """Reduce each PNG under folder to 16 colours, in place."""
    from PIL import Image
    for path in sorted(pathlib.Path(folder).rglob("*.png")):
        Image.open(path).convert("RGB").quantize(16, dither=Image.Dither.NONE).save(path, optimize=True)


def template_rows(folder):
    """Return the markdown rows for one category folder, sorted by template name."""
    rows = []
    for page in sorted(folder.glob("*/sketch.html")):
        text = page.read_text()
        category, name = re.search(r"<title>(.*?): (.*?)</title>", text).groups()
        best_for = re.match(r"<!-- Best for: (.*?) -->", text).group(1)
        path = f"{folder.name}/{page.parent.name}"
        pictures = ""
        for suffix, _ in examples_of(text):
            file = f"{path}{'-' + suffix if suffix else ''}.png"
            label = suffix.replace("-", " ").title()
            caption = f"<br>{label}" if label else ""
            alt = f"{category}: {name}" + (f", {label}" if label else "")
            pictures += (
                f'<td width="460"><a href="templates/{file}"><img src="templates/{file}" width="440" alt="{alt}"></a>{caption}</td>\n'
            )
        rows.append(
            "<tr>\n"
            + pictures
            + f'<td><b>{name}</b><br>{best_for}<br><a href="../templates/{path}/sketch.html"><code>templates/{path}/sketch.html</code></a></td>\n'
            "</tr>"
        )
    return rows


def make_templates_md():
    """Write the full docs/templates.md, in README table order."""
    root = REPO / "templates"
    folders = [root / name for name in CATEGORY_ORDER]
    total = sum(len(list(p.glob("*/sketch.html"))) for p in folders)
    sections = []
    for folder in folders:
        rows = template_rows(folder)
        category = re.search(r"<title>(.*?): (.*?)</title>", sorted(folder.glob("*/sketch.html"))[0].read_text()).group(1)
        sections.append((category, rows))

    lines = ["# Templates", ""]
    lines.append(
        f"The skill has {total} page templates in {len(CATEGORY_ORDER)} categories. "
        "Copy the file at the path of an entry to start a sketch. A click on a picture opens it at its full size. "
        "The patterns are in [library.md](library.md) and the prototypes are in [prototypes.md](prototypes.md)."
    )
    lines.append("")
    lines.append(
        "Run `python3 docs/render.py` from the repository root to refresh these pictures after a template changes. "
        "It needs Python 3 with Pillow and the `agent-browser` CLI."
    )
    lines.append("")
    lines.append(", ".join(f"[{c}](#{c.lower().replace(' ', '-')})" for c, _ in sections))
    lines.append("")
    for category, rows in sections:
        lines.append(f"## {category}")
        lines.append("")
        lines.append("<table>")
        lines.extend(rows)
        lines.append("</table>")
        lines.append("")
    (REPO / "docs" / "templates.md").write_text("\n".join(lines))


def main():
    args = sys.argv[1:]
    preview_only = "--preview-only" in args
    library_only = "--library-only" in args
    if preview_only and library_only:
        sys.exit("render: pass only one of --preview-only and --library-only")
    unknown = [a for a in args if a not in ("--preview-only", "--library-only")]
    if unknown:
        sys.exit("render: unknown argument: " + unknown[0])

    font = get_font()
    work = pathlib.Path(tempfile.mkdtemp(prefix="sketch-render-"))
    try:
        if preview_only:
            (work / "built").mkdir()
            for name in ("chat-with-files", "plans", "phone-inbox", "launch-board"):
                (work / "built" / f"{name}.html").write_text(build(REPO / "docs" / "examples" / f"{name}.html", font))
            (work / "readme-option-b.html").write_text(build(REPO / "docs" / "examples" / "readme-option-b.html", font))
            server, port = start_server(work)
            try:
                shoot(port, "readme-option-b.html", 1280, 800, 2, REPO / "assets" / "preview.png")
            finally:
                server.shutdown()
                server.server_close()
        else:
            # The README example is one canvas with four example screens in iframes.
            if not library_only:
                (work / "built").mkdir()
                for name in ("chat-with-files", "plans", "phone-inbox", "launch-board"):
                    (work / "built" / f"{name}.html").write_text(build(REPO / "docs" / "examples" / f"{name}.html", font))
                (work / "readme-option-b.html").write_text(build(REPO / "docs" / "examples" / "readme-option-b.html", font))

            # Each template becomes one self-contained page.
            templates = []
            for category in CATEGORY_ORDER:
                for page in sorted((REPO / "templates" / category).glob("*/sketch.html")):
                    name = page.parent.name
                    built = work / f"templates--{category}--{name}.html"
                    built.write_text(build(page, font))
                    templates.append((category, name, built, examples_of(page.read_text())))

            server, port = start_server(work)
            try:
                if not library_only:
                    shoot(port, "readme-option-b.html", 1280, 800, 2, REPO / "assets" / "preview.png")
                for category, name, built, examples in templates:
                    out = REPO / "docs" / "templates" / category
                    out.mkdir(parents=True, exist_ok=True)
                    for suffix, hash_ in examples:
                        file = f"{name}{'-' + suffix if suffix else ''}.png"
                        shoot(port, built.name, 1024, 640, 1, out / file, hash_)
            finally:
                server.shutdown()
                server.server_close()
    finally:
        try:
            run(AGENT_BROWSER, "--session", "sketch-render", "close")
        except subprocess.CalledProcessError:
            pass
        shutil.rmtree(work, ignore_errors=True)

    if not preview_only:
        shrink(REPO / "docs" / "templates")
        make_templates_md()


if __name__ == "__main__":
    if not AGENT_BROWSER:
        sys.exit("render: the agent-browser CLI is not in PATH")
    main()
