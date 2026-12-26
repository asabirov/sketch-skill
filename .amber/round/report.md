# Round evidence for issue 228: restore or drop

Issue: https://github.com/asabirov/sketch-skill/issues/228.
Stage: Variants.
Branch: `design/228-variants`.
This task changed no library record.

## Files

All files are in `.amber/round/`.

| File | Content |
| --- | --- |
| `restore-or-drop.html` | The round page. It is one file of 2.3 MB with each picture and each font inside. |
| `page.json` | A draft of the round page JSON, version 2. It has 29 decisions, and each decision has one `prototype` entry. |
| `check-sizes.txt` | The result of `check_sizes.py`: 30 states at 7 sizes, 210 results, 0 flags. |
| `sizes/` | 9 screenshots: the overview, the top of a row and the buttons of a row, at 390, 768 and 1440 px. |
| `states/` | 5 state pictures: `hover`, `focus`, `pressed`, `selected` and `full-size-on`. |
| `screen.png` | The overview at 1440 px. |

## The page

- The page has 30 hash states: `overview`, and one state for each row id, such as `#accepted-answer`.
- The overview shows the 29 rows in 2 tables, section A and section B.
- A row shows the old pictures next to the pictures of the record on `main`.
- Under each picture is its state id, the old state text and its source commit or capture folder.
- A section A row names the record that the fold made. It says that a restored part goes into that record.
- A row ends with the recommendation, the reason and the buttons "Restore" and "Drop". The recommended button is first.
- A button marks the choice on the page only. The owner gives the answer in the round.
- The page supports the 5 size ids of a round prototype, and the light theme only.

## Recommendations

The designer recommends 12 restores and 17 drops.

| No. | Row | Recommendation |
| --- | --- | --- |
| 1 | communication/accepted-answer | Restore |
| 2 | communication/answer-excerpt | Drop |
| 3 | communication/answered-mark | Restore |
| 4 | communication/comment-sort | Restore |
| 5 | communication/forum | Drop |
| 6 | communication/sticky-thread-head | Restore |
| 7 | communication/thread-closed-note | Restore |
| 8 | communication/channel-thread-panel | Restore |
| 9 | communication/thread-card | Drop |
| 10 | navigation/channel-threads | Restore |
| 11 | communication/comment-row | Drop |
| 12 | communication/comment-thread | Restore |
| 13 | communication/reply-list | Drop |
| 14 | patterns/data/list-with-pane | Drop |
| 15 | patterns/analytics/dashboard-grid | Drop |
| 16 | patterns/data/catalog | Restore |
| 17 | patterns/communication/messenger | Drop |
| 18 | patterns/settings/audit-log | Restore |
| 19 | templates/analytics/metric-detail | Drop |
| 20 | patterns/analytics/time-chart | Drop |
| 21 | patterns/communication/assistant | Drop |
| 22 | patterns/data/empty-state | Restore |
| 23 | patterns/data/table-cell-edit | Drop |
| 24 | patterns/navigation/editorial-header | Restore |
| 25 | patterns/profile/profile-card | Drop |
| 26 | patterns/navigation/sidebar-shortcuts | Drop |
| 27 | patterns/account/email-code-signup | Drop |
| 28 | patterns/account/live-preview-signup | Drop |
| 29 | patterns/data/table-settings | Drop |

The reason of each row is on the page and in `page.json`. Each reason has at most 20 words.

## Decisions of the designer

- Each old picture comes from its old source and the `assets/sketch_inline.py` of that source commit.
- Each picture is 1024 by 640 px with 16 colours. The old catalog pictures are 1024 by 1400 px.
- A capture folder of `mercury-patterns.tgz` has no kit. Its pictures use the kit of v0.27.0 (commit `adc3abe`).
- The picture of the record on `main` comes from commit `f99af2f`.
- The page uses the house style of the `design` skill, with the face Fuzzy Bubbles from Google Fonts inside the file.
- Below 1000 px, each table row stacks. The house style asks for a table that scrolls sideways in its own box. `check_sizes.py` flags such a box, so the page does not use it.
- A picture is as wide as its column. The button "Full size" shows it at 1024 px in its own scroll box.
- `check_sizes.py` does not press that button. With the button pressed, the script flags the scroll box as clipped. This is the purpose of the box.
- A row with only text, such as the notes of the audit log, shows the old source text and says that no picture can be rendered.
- The row of a section A record also shows the hard cases and the notes of the old record as text.
- `page.json` has no `sizes` value, because the page supports each size.
- `gh` on this host needs `-R asabirov/sketch-skill`.
- The designer started no helper process. The browser used the registered namespace of `cleanup.py`.

## Checks

- `check_sizes.py`: 30 states at 390x844, 768x1024, 1440x900, 844x390, 820x1180, 1280x800 and 1920x1080. No overflow, no clipped element, no overlap.
- `self-check.js` of the `design` skill at 390, 768 and 1440 px, on the overview and on 2 rows: no break. It gives one note, item 4, the word count of a screen that is not a task screen.
- One pass of `ai-slop-detector` on the page text. The count went out of the main heading. Each row heading is now the question of the row.
- Kind page read: `references/app-screens.md` and `references/house-style.md` of the `design` skill.

## Findings

- `scripts/name_map.json` maps `communication/comment-sort` to `data/sort-heads`. That record is not on `main`. The issue names this.
- anything-to-sketch at `b50fee2^` (commit `962d165`) has no `scripts/library_sources.json`. It has only `scripts/capture.py`. The designer read that checkout with read-only git commands.
- The picture `list` of `patterns/communication/messenger` on `main` at 1024 px has the divider of the list pane over the times and the counts. The designer filed no issue.
- `templates/analytics/metric-detail` at v0.38.0 has no `pattern.md`, so its 3 old pictures have no state text.
- The old state `empty` of `data/table-cell-edit` equals the form `filtered` of `data/empty-state` on `main`.
- The old state `money-in-only` of `analytics/time-chart` equals the state `one-series` on `main`.

## What is left

- The coordinator opens the round with `restore-or-drop.html`. `page.json` is a draft, and amberd did not check it.
- The permission rules of this worker refused the removal of its temporary folders. The command was `rm -rf /tmp/designer-228-sketch-skill /tmp/agent-browser-chrome-swarm-a0eac0803d73b12fc1d8`. The refusal was "Permission to use Bash with command ... has been denied." The 2 folders stay on the host.
