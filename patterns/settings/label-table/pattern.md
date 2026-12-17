# Label table

Captured: 2026-12-01, recorded by an agent
Best for: a business tool where an admin keeps one short list of labels that the team chooses from, such as categories, tags or cost centres, and decides in which parts of the product each label shows.
Platforms: all
Row opens: in place. The edit button opens the label in a small window over the table. The agent chose it, because the capture did not press the button.
Patterns: none
Related: `settings/settings` is the settings page with the side list that holds this page. `settings/members-list` is a table of people with a role in each row. This table holds labels, and each column is a place where the label shows. `onboarding/feature-banner` is a box that presents one feature with its own action, and the offer box of this page is such a box with a "Dismiss" button.

## States

- `table`: the title with a lighter create button at its right. Below it, an offer box: a heading, one sentence, a filled button and a lighter "Dismiss" button at the left, and a picture with the marks of 3 tools at the right. Then one line that says who uses the labels, with a link at its end. The table has the name of the label, then one column for each part of the product. The last column has an info mark with a tooltip. A check mark says that the label shows in that part. Each row ends with 2 small round buttons on a wash: delete, then edit. Opens on: the link of the settings.
- `create`: a small window with a name field, one check box for each part of the product, and "Cancel" and "Create". Drawn by the agent, because the capture did not press the button. Opens on: the create button.
- `edit`: the same window with the name and the parts of one label, and "Save". Drawn by the agent, because the capture did not press the button. Opens on: the edit button of a row.
- `delete-confirm`: a small window that names the label, says how many records use it and what they show after the delete, with "Cancel" and "Delete". Drawn by the agent, because the capture did not press the button. Opens on: the delete button of a row.
- `empty`: the title, the help line and one box that says what a label is for, with the create button. Drawn by the agent, because the source pictures show no such state. Opens on: the last label deleted.

## Transitions

- `table` to `create`, `edit` or `delete-confirm`, and back. Trigger: a click on a button, on "Cancel", or Escape. Moves: the window shows and goes at once. 0 ms, none. estimated. The capture did not press a button.

## Hard cases

- A label that records use: the delete window gives the count and says that those records keep the name as text. A label that no record uses is deleted without a second question.
- A label that does not show in a part: the cell is empty. The capture shows only check marks, so the agent chose the empty cell.
- A label that shows in no part: the row has no check mark. The label stays in old records, and the team cannot choose it.
- Long list: the table has no pages. It is sorted by name, and the head of the table stays in view.
- Same name: the window says that a label with that name exists.
- Narrow screen: each row is a block. The name comes first, then each part that has a mark, then the 2 buttons. The offer box puts its picture below its buttons.

## Notes

- The check marks answer "where can my team choose this label?" for each label in one view. No row needs a click to answer it.
- The table comes with a full set of common labels at the start. An admin deletes what they do not need, which is faster than a start from zero.
- The 2 buttons at the end of each row are always in view. The table has no menu with 2 items.
- What moves: "Dismiss" takes the offer box away, and the line and the table go up. No other control moves a part, because each form opens in a window.
- Local components: `sketch-button soft` is the lighter create button and the "Dismiss" button. `sketch-icon-button soft` is the round button of a row. `sketch-tooltip` is the tooltip of the info mark.
- Parts of the source that the sketch leaves out: the names of the source's 3 parts, and the colour of the delete button. The sketch has one ink.
