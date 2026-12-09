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

A pattern is a part of a page and sits in `patterns/{category}/{name}/`. A template is one whole page and sits in `templates/{category}/{name}/sketch.html`. A prototype is one whole recorded run and sits in `prototypes/{category}/{name}/`. Put a new record in the root that fits it, and add each moved record to `scripts/name_map.json`.

`tests/test_library_index.py` fails when a record of any of the 3 roots is missing from its index, or when the counts of the indexes, `README.md` or `SKILL.md` do not match the roots.

## Take a proposal from the capture repository

A capture in the private capture repository ends with an issue in this repository. The issue title is `Pattern proposal: <name>` or `Prototype proposal: <name>`. The public files are on the branch `proposal/<category>-<name>`.

Handle the issue with the `proposal` pipeline of `.amberstone.yaml`. Run the `run_pipeline.py` script of the `coordinator` skill with `--pipeline proposal --reason "Proposal issue"`.

1. **Search the library.** Find the records that serve the same need. Find the library parts that the proposal can reuse. Choose a place and a name. If a similar record exists, or the name is not clear, ask the owner in one round, with clickable sketches: make the proposal a variant of that record, replace that record, or keep both. If no similar record exists and the name is clear, decide yourself and ask nothing.
2. **Fit and check.** Open one PR from the proposal branch. Write `Part of #<issue>` on line 1 of the PR body. Apply the choices of step 1. If a record moves, add it to `scripts/name_map.json`. Update the lists as the section "Keep the lists up to date" tells you. Add the version and the changelog entry. Make sure that `scripts/check_library.py` and the tests pass. Then click through each sketch yourself, and fix what fails, before a reviewer sees it.
3. **Review.** One reviewer on a different model clicks through each sketch. The reviewer checks these points:
   - The record has the right category and a name that fits.
   - One flow is one record. Each variant has its own file and is not mixed into another.
   - The flow is complete. It has its end, error, empty and loading states, and a way back from each screen.
   - Each control works at the first click, and the whole label takes the click. A control that does not work is disabled or removed. Nothing jumps or scrolls when a tab or a page changes.
   - The sketch works on a phone, a tablet and a wide screen.
   - The sketch has no extra parts and reuses the library parts.
   - The spacing, the borders, the backgrounds, the icons and the sample content are clean and the same across the sketch.
   - Each motion is a named motion of the kit, with no bounce.
   - No file contains a source, a web address or a third-party name.
4. **Accept and release.** In the outcome round, the owner clicks through the sketch and reads the release notes. Then merge the PR. Tag the release. Close the issue with the tag.
