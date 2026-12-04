# Agent rules

## Keep the lists up to date

When a pull request adds, removes or renames a pattern in `patterns/`, update these in the same pull request:

- `docs/library.md`: one row for each pattern, with its "Best for" line, and the pattern and category counts.
- The "Pattern library" section of `README.md`: the pattern and category counts, and the row of each category.

When a pull request adds, removes or renames a template in `templates/`, update these in the same pull request:

- The template counts in `SKILL.md`, `README.md` and `docs/templates.md`.
- The "Template categories" table of `README.md`.
- The entry and the picture of the template in `docs/templates.md`. Run `python3 docs/render.py` to refresh the pictures.

When a pull request adds, removes or renames a flow in `flows/`, update these in the same pull request:

- `docs/flows.md`: one row for each flow, with its "Best for" line, and the flow and category counts.
- The "Flow library" section of `README.md`: the flow and category counts, and the row of each category.
- The entry of the flow in `assets/sketch-pages.html`, as the gallery lists every pattern, template and flow.

A pattern is a part of a page and sits in `patterns/{category}/{name}/`. A template is one whole page and sits in `templates/{category}/{name}/sketch.html`. A flow is one whole recorded run and sits in `flows/{category}/{name}/`. Put a new record in the root that fits it, and add each moved record to `scripts/name_map.json`.

`tests/test_library_index.py` fails when a record of any of the 3 roots is missing from its index, or when the counts of the indexes, `README.md` or `SKILL.md` do not match the roots.
