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

### 1. Search the library

Before any fix, search `patterns/`, `templates/` and `prototypes/` for records that are like the proposal. Read `docs/library.md`, `docs/prototypes.md` and `docs/templates.md`, then open the nearest records. Write the result on the proposal issue:

- **Same need.** Each record that serves the same need. For each one, say if the proposal is a new record, a variation of it, or a better form that replaces it.
- **Parts to reuse.** Each part of the proposal that the library already has, such as a pager, a message box, a date range picker, a settings row or a reaction bar. Use the library part, not a new copy.
- **Place and name.** The category and the name of the record. Offer 2 or 3 name variants.

Show the result to the owner in a round, with the proposal and the nearest records as clickable prototypes. The owner picks the place, the name and the records to merge.

### 2. Fit and check

Open one PR from the proposal branch into `main`. Line 1 of its body is `Part of #<issue>`, because the merge gate refuses a closing verb. On the same branch, do what the owner picked in step 1. Then check each item and fix each failure:

- The issue body has each part above. The branch holds only the public files of each record: `pattern.md`, `sketch.html` and `transitions.json` for a pattern, or `prototype.md` and the `<side>.html` and `<side>.md` of each side for a prototype.
- `python3 scripts/check_library.py` passes. No file, folder name or issue text holds a source note, a web address or a third-party name.
- A variation has its own `sketch-<variation>.html` file and a line in the `## Variations` section of its `pattern.md`.
- The index rows, the counts and the gallery entry are added, as "Keep the lists up to date" says.
- The PR carries the version bump in `SKILL.md` and the changelog entry, as each release PR does.
- `python3 -m unittest discover -s tests` passes, with the browser tests.

A small fix is the coordinator's own work. A redraw of the sketch goes to a designer worker on the same branch.

### 3. Review

One reviewer on another model reviews the PR at its head. The reviewer opens each sketch in a headless browser and clicks through each state before the owner does. It requests changes for each item that fails:

1. **Whole flow.** The record covers the whole task, with its end state, its error, empty and loading states, and a way back from each step.
2. **Each control works.** Each control does its job at the first click. The label of a control takes the click, not only its icon. A choice does not reset, and nothing needs a second click.
3. **No jumps.** A tab, a panel or a page does not jump or scroll when it opens, and the page does not scroll when the user already sees the top.
4. **Each screen size.** The sketch works on a phone, a tablet and a wide screen. A wide screen uses its space, for example a dialog in place of a full page. A narrow screen shows one panel at a time.
5. **No extra parts.** The sketch shows only the pattern. It has no button, filter, side panel or menu that the pattern does not need.
6. **Reuse.** Each part that step 1 named comes from the library, and the record is not a copy of a record that the library has.
7. **Motion.** Each change uses a named motion of the kit, as "Motion" in `SKILL.md` says. A motion has no bounce and helps the user see the change.
8. **Drawing.** The spacing and the borders are the same across the sketch.
9. **Index and privacy.** The index rows and the privacy items of step 2 are correct.

Fix each finding on the branch. The reviewer checks the later head as a diff.

### 4. Accept and release

Send the outcome round. It shows each sketch as a clickable prototype and the release notes. After the accept, merge the PR when `merge_check.py --merge` passes. Then tag the release, publish it, close the proposal issue, and post the tag on it. If the owner refuses the proposal, close the PR and the issue with the owner's reason. Keep the branch.
