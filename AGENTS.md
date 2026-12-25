# Agent rules

## Keep the lists up to date

When a pull request adds, removes or renames a pattern in `patterns/`, update these in the same pull request:

- `docs/library.md`: one row for each pattern, with its "Best for" line, and the pattern and category counts.
- The "Pattern library" section of `README.md`: the pattern and category counts, and the row of each category.

When a pull request adds, removes or renames a template in `templates/`, update these in the same pull request:

- The template counts in `SKILL.md`, `README.md` and `docs/templates.md`.
- The "Template categories" table of `README.md`.
- The entry and the picture of the template in `docs/templates.md`. Run `python3 docs/render.py` to refresh the pictures.

When a pull request adds, removes or renames a prototype in `prototypes/`, update these in the same pull request:

- `docs/prototypes.md`: one row for each prototype, with its "Best for" line, and the prototype and category counts.
- The "Prototype library" section of `README.md`: the prototype and category counts, and the row of each category.
- The entry of the prototype in `assets/sketch-pages.html`, as the gallery lists every pattern, template and prototype.

A pattern is a part of a page and sits in `patterns/{category}/{name}/`. A template is one whole page and sits in `templates/{category}/{name}/sketch.html`. A prototype is one whole recorded run and sits in `prototypes/{category}/{name}/`. Each `pattern.md` and each `prototype.md` holds one `Platforms:` line next to its `Best for:` line, and each template `sketch.html` holds one `<!-- Platforms: ... -->` comment at the top. The value is `mobile app`, `desktop app`, `web` or `all`. Put a new record in the root that the root rule in `SKILL.md` gives, and add each moved record to `scripts/name_map.json`.

`tests/test_library_index.py` fails when a record of any of the 3 roots is missing from its index, or when the counts of the indexes, `README.md` or `SKILL.md` do not match the roots.

## Head lines of a pattern record

Each `pattern.md` holds these head lines, in this order, after its `#` heading: `Captured:`, `Best for:`, `Platforms:`, `Row opens:`, `Patterns:` and `Related:`. Each one is required. The `Best for:` line starts with a lower-case letter. A record may hold these optional lines between `Row opens:` and `Patterns:`: `Layer:` (one of `part` or `region`), `Contains:` and `Opens:`. `scripts/check_library.py` fails when a required line is absent or when `Best for:` starts with a capital letter.
