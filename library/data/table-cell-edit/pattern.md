# Transaction table

Captured: 2026-12-01, recorded by an agent
Best for: a money product where a person reads each payment in and out, and sorts each payment into a category without leaving the list.
Row opens: in a pane. `data/list-with-pane` shows the pane.
Related: `data/filter-bar` and `data/table-view-menus` show the bar above this table. `data/bulk-action-bar` is the bar for the checked rows. `data/sort-heads` is a table head that sorts. `analytics/table-summary-graphs` shows the totals above the table. `analytics/breakdown-table` shows sums for each group, not single payments.

## States

- `table`: one row for each payment, newest first. A row has a check box, the date, the other party with a round mark of initials and a status word, the amount, the account, the method with a glyph, the category and the attachment. The head of the date column has an arrow, because the table is sorted by the date. A cell with no attachment holds a small round plus button. A cell with an attachment holds a document glyph with a currency sign. Opens on: the address of the page.
- `row-hover`: the row under the pointer has a wash. The source picture shows the pointer on a column head and no row hover, so this state is drawn. Opens on: the pointer on a row.
- `category-open`: the category field of one row is open, and the row has a wash. The field shows its value and a chevron that points up. A list is below the field. The first choice has an outline and a second line with a glyph that says the product suggests it. Opens on: a click on the category field of a row.
- `empty`: the column heads stay, and one line says that no payment matches. One button clears the filters. The source shows no empty state. The sketch draws this state. Opens on: filters that match no payment.

## Transitions

- `table` to `category-open`. Trigger: a click on the category field. Moves: the border and the fill of the field change (border-color, background-color). 80 ms, linear. measured. The list shows at once. measured.
- `table` to `row-hover`. Trigger: the pointer. Moves: nothing. The wash shows at once. estimated.

## Hard cases

- A failed or blocked payment: the row stays in the list. A status word follows the name, and the amount is struck through.
- Money in: the amount has no minus sign, and the method has an arrow that points right. The source also uses a colour for it. A sign and a glyph work without colour.
- No category yet: the field is empty and has a chevron, so the row asks for a choice.
- A category that the product chose: the field starts with a glyph. A clear button at the end of the field removes the category.
- No attachment: the cell has a round plus button. A row with an attachment has a document button.
- Long name: the name keeps one line and is cut. The status word stays visible.
- Narrow screen: at 390 px each row becomes a small block with the name and the amount on its first line. The agent drew this layout. The source capture is only of a wide screen.
- Empty: the source shows no empty state. The sketch keeps the column heads and gives one action.

## Notes

- The category is an edit in place. A person sorts many rows from top to bottom and never opens a row for it.
- The end of the category field holds a chevron or a clear button. The 2 parts have the same width, so the value does not move when the field changes.
- The amount column is right-aligned, its head too, and the cents are small. Keep the amounts on one right edge.
- A status word sits next to the name, not in its own column, because most rows have no status.
- Each method has its own glyph: an arrow to the left for a pull, a card, a paper plane for a transfer out, and an arrow to the right for money in.
- New component in this sketch: `sketch-icon-button soft`. New glyphs: `receipt` (a document with a currency sign), `card`, `sparkle` and `arrow-down`.
- The source field also takes typed text that filters the list. The sketch has only the list.
- Left out, because only the source has them: the ledger code column and the product notices above the table.
