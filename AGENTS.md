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

## Take a proposal from anything-to-sketch

A capture in the private repository `asabirov/anything-to-sketch` ends with a proposal issue in this repository. Its title is `Pattern proposal: <name>` or `Prototype proposal: <name>`. The capture side pushes the public files to the branch `proposal/<category>-<name>` of this repository, at their final paths. The issue body holds the use case, the list of states, the gate result, the link of the branch and the link of the capture issue. The capture run takes no part after it files the issue.

A sketch-skill coordinator takes the issue with the `proposal` pipeline of `.amberstone.yaml`. The issue has no effort label, so give the pipeline by name: `run_pipeline.py --pipeline proposal --reason "Proposal issue from anything-to-sketch"`.

1. **Check the proposal.** Open one PR from the proposal branch into `main`. Line 1 of its body is `Part of #<issue>`, because the merge gate refuses a closing verb. Then check each item and fix each failure on the same branch:
   - The issue body has each part above. The branch holds only the public files of each record: `pattern.md`, `sketch.html` and `transitions.json` for a pattern, or `prototype.md` and the `<side>.html` and `<side>.md` of each side for a prototype.
   - `python3 scripts/check_library.py` passes. No file, folder name or issue text holds a source note, a web address or a third-party name.
   - The record is new to the library. If it is a state or a variation of a record that the library has, move it into that record. Add a new state, or add a `sketch-<variation>.html` file and list it in the `## Variations` section of that `pattern.md`.
   - The index rows, the counts and the gallery entry are added, as "Keep the lists up to date" says.
   - The PR carries the version bump in `SKILL.md` and the changelog entry, as each release PR does.
   - `python3 -m unittest discover -s tests` passes, with the browser tests.

   A small fix is the coordinator's own work. A redraw of the sketch goes to a designer worker on the same branch.
2. **Review.** One reviewer on another model reviews the PR at its head. The reviewer opens each sketch in a headless browser, clicks each state at a narrow and a wide size, and checks the record against the sketch. The reviewer also checks the index rows and the privacy items of step 1. Fix each finding on the branch. The reviewer checks the later head as a diff.
3. **Accept and release.** Send the outcome round. It shows each sketch as a clickable prototype and the release notes. After the accept, merge the PR when `merge_check.py --merge` passes. Then tag the release, publish it, and post the tag on the proposal issue. If the owner refuses the proposal, close the PR and the issue with the owner's reason. Keep the branch.
