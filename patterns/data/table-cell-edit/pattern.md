# Transaction table

Captured: 2026-12-01, recorded by an agent
Best for: a money product where a person reads each payment in and out, and sorts each payment into a category without leaving the list.
Platforms: all
Row opens: in a pane. `data/list-with-pane` shows the pane.
Patterns: none
Related: `data/filter-bar` and `data/table-view-menus` show the bar above such a table. `data/bulk-action-bar` shows the check boxes and the bar for the checked rows. `data/leaderboard#sort-heads` is a table head that sorts. `analytics/table-summary-graphs` shows the totals above such a table. `data/empty-state` shows a list with no match. `analytics/breakdown-table` shows sums for each group, not single payments.

## States

- `table`: one row for each payment, newest first. A row has the date, the other party with a round mark of initials and a status word, the amount, the account, the method with a glyph, the category and the attachment. The head of the date column has an arrow, because the table is sorted by the date. A cell with no attachment holds a small round plus button. A cell with an attachment holds a document glyph with a currency sign. A category that the product suggests shows as a dashed chip with 2 buttons: accept and change. Opens on: the address of the page.
- `row-hover`: the row under the pointer has a wash. The source picture shows the pointer on a column head and no row hover, so this state is drawn. Opens on: the pointer on a row.
- `category-open`: the list of one row is open, and the row has a wash. The row has a suggested category, so its change button opened the list. The list is below the button. The first choice is the suggested category. It has an outline and a second line with a glyph that says the product suggests it. A field with a normal value shows a chevron that points up while its list is open. Opens on: a click on the category field of a row, or on the change button of a suggestion.
- `suggestion-accepted`: the first row after a click on its accept button. The dashed chip is now a normal field with the value and a clear button. The source shows no accept button. The sketch draws this state. Opens on: a click on the accept button of a suggestion.

## Transitions

- `table` to `category-open`. Trigger: a click on the category field. Moves: the border and the fill of the field change (border-color, background-color). 80 ms, linear. measured. The list shows at once. measured.
- `table` to `suggestion-accepted`. Trigger: a click on the accept button of a suggestion. Moves: nothing. The dashed chip becomes a normal field at once. 0 ms, none. estimated. The source shows no such state.
- `table` to `row-hover`. Trigger: the pointer. Moves: nothing. The wash shows at once. estimated.

## Hard cases

- A failed or blocked payment: the row stays in the list. A status word follows the name, and the amount is struck through.
- Money in: the amount has no minus sign, and the method has an arrow that points right. The source also uses a colour for it. A sign and a glyph work without colour.
- No category yet: the field is empty and has a chevron, so the row asks for a choice.
- A category that the product suggests: the value shows as a dashed chip with an accept button and a change button. Accept makes it a normal value. Change opens the list, and the suggested choice is the first row of the list. A choice from the list also ends the suggestion. The source shows a glyph at the start of the field and no accept button. The agent drew the chip.
- A normal value: a clear button at the end of the field removes the category. The list of the empty field keeps the suggested choice as its first row.
- No attachment: the cell has a round plus button. A row with an attachment has a document button.
- Long name: the name keeps one line and is cut. The status word stays visible.
- Narrow screen: at 390 px each row becomes a small block with the name and the amount on its first line. The agent drew this layout. The source capture is only of a wide screen.

## Notes

- The category is an edit in place. A person sorts many rows from top to bottom and never opens a row for it.
- The end of the category field holds a chevron or a clear button. The 2 parts have the same width, so the value does not move when the field changes.
- The amount column is right-aligned, its head too, and the cents are small. Keep the amounts on one right edge.
- A status word sits next to the name, not in its own column, because most rows have no status.
- Each method has its own glyph: an arrow to the left for a pull, a card, a paper plane for a transfer out, and an arrow to the right for money in.
- The dashed chip is a local form of the category field, because the kit has no chip that holds buttons. The focus goes to the value when the accept button goes.
- New component in this sketch: `sketch-icon-button soft`. New glyphs: `receipt` (a document with a currency sign), `card`, `sparkle` and `arrow-down`.
- The source field also takes typed text that filters the list. The sketch has only the list.
- The sketch draws only the parts of the edit in a cell. The owner asked for this, because a part with no use here reads as a part of the pattern. So the sketch has no check boxes, no filter bar, no totals and no state for filters that match nothing. The related patterns draw them.
- Left out, because only the source has them: the ledger code column and the product notices above the table.
