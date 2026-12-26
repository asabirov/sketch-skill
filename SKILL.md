---
name: sketch
description: "Use when drawing a disposable one-ink UI sketch for a layout or interaction review, or when choosing a sketch template category. Covers the sketch kit, the 39 categorized templates, the chart rules, the template gallery and drawing rules. Not for the final look of a product, its UI kit or its design system and not for the tool that shows the sketch to a reviewer."
metadata:
  version: "0.44.0"
---

# Sketch

A sketch is a disposable page drawn with one marker. It shows layout and behaviour, and it cannot be mistaken for the built thing.

| Task | Read |
| --- | --- |
| Draw a sketch, or start one from a page template | [references/sketch-prototypes.md](references/sketch-prototypes.md) |
| Draw a chart, or choose a chart template | [references/charts.md](references/charts.md) |
| Record the transitions of a pattern | [references/transitions.md](references/transitions.md) |

The skill folder holds `assets/`, `references/` and 3 roots of records: `patterns/`, `templates/` and `prototypes/`. Each root holds `{category}/` folders. A pattern is a part of a page. A template is one whole page. A prototype is one whole recorded run, with a sketch for each side. Keep the installed skill unchanged. Copy a template to the project, edit it, then run `python3 "<skill-folder>/assets/sketch_inline.py" page.html > sketch.html` from the project folder.

## Choose the root of a new record

Put a new record in the first root that fits it, in this order:

1. An ordered run over more than one screen or more than one side is a prototype.
2. One part or one page with recorded states and transitions is a pattern.
3. A start page with no recorded states is a template. It uses only patterns and kit parts. If it needs a new part, make the pattern first.

A part is a kit part or a pattern. A kit part is a `sketch-*` class or a glyph in `assets/sketch.css` or `assets/sketch.js`. A pattern has the name `category/name` or `category/name#variation`.

Each `pattern.md` and each `prototype.md` has one `Patterns:` line. The line names the patterns that the record uses, with `; ` between them, such as `Patterns: data/filter-bar; data/empty-state#plain`. If the record uses no pattern, the line is `Patterns: none`. A template names its patterns in the same way, in the one `<!-- Patterns: ... -->` comment on its line 2. A name can have a note in brackets after it, such as `layouts/app-frame (slot tabs)`. A kit part needs no line, because the classes in the sketch name it. The `Related:` line names only records that are related but not used. `scripts/check_library.py` fails when a pattern, a prototype or a template has no `Patterns:` line or more than one, and when a name is not a pattern or a variation.

## No sketch value is a design-system token

No sketch element or sketch value is a design-system token. This includes each colour, size, space, font, duration and easing. A sketch shows only layout and interaction. Its one ink and its kit are not a look.

Give sketch values to the designer as a proposal. The designer compares each value with the design system:

- If the design system has a token for the value, the screen uses that token.
- If the design system lacks the value, the designer proposes a design-system change for review. The value becomes a token only after the human approves it.

Never give a sketch value to a builder as a value to build.

## Start from a category

Before you draw a sketch, look in `patterns/` for a pattern that fits the screen. [docs/library.md](docs/library.md) lists each pattern with its "Best for" line. [docs/prototypes.md](docs/prototypes.md) lists each prototype. Look there when the screen is one step of a task with more than one screen or more than one side. When a pattern has variations, offer every variation to the person and let them choose. Read the `## Variations` section of the pattern's `pattern.md` to list the variations. Each variation names its file there: `sketch.html` for the base states, and `sketch-<variation>.html` for each other variation. A name check runs in a private flow before a pattern reaches this repository.

Before you draw a sketch, choose the category that fits the screen. Then copy one template whose "Best for" line fits it. Read "Start from a template" in [references/sketch-prototypes.md](references/sketch-prototypes.md). Never start a sketch from an empty page.

## Motion

The kit has seven named motions: `open`, `close`, `dismiss`, `move-in`, `move-out`, `layout` and `push`. Each one is a CSS class `sketch-motion-<name>` and a call `sketch.motion(element, name)`. Read "Motion" in [references/sketch-prototypes.md](references/sketch-prototypes.md) for the names, what each one is for, and an example.

Use the [shared kit modifiers](references/sketch-prototypes.md) before you define a local part.
The kit rules live in `assets/sketch.css`.
