# Proposals from the capture repository

A capture in the private capture repository ends with an issue in this repository. The issue title is `Pattern proposal: <name>` or `Prototype proposal: <name>`. The public files are on the branch `proposal/<category>-<name>`.

Handle the issue with the `proposal` pipeline of `.amberstone.yaml`. Run the `run_pipeline.py` script of the `coordinator` skill with `--pipeline proposal --reason "Proposal issue"`.

1. **Search the library.** Find the records that serve the same need. Find the library parts that the proposal can reuse. Choose a place and a name. If a similar record exists, or the name is not clear, ask the owner in one round, with clickable sketches: make the proposal a variant of that record, replace that record, or keep both. If no similar record exists and the name is clear, decide yourself and ask nothing.
2. **Fit and check.** Open one PR from the proposal branch. Write `Part of #<issue>` on line 1 of the PR body. Apply the choices of step 1. If a record moves, add it to `scripts/name_map.json`. Update the lists as the section "Keep the lists up to date" of `AGENTS.md` tells you. Add the version and the changelog entry. Make sure that `scripts/check_library.py` and the tests pass. Then click through each sketch yourself, and fix what fails, before a reviewer sees it.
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
