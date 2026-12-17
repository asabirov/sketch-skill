# Form add rows

Captured: 2026-12-02, recorded by an agent from the record of `data/new-item`, in its variation live-preview. The agent read no new page.
Best for: rows that a person adds and removes in a form, with a total below them.
Platforms: all
Row opens: no rows. Each row is a set of fields, and it opens nothing.
Patterns: none
Related: `data/new-item` holds these rows in the form of its variation live-preview, and shows them in a preview. Its variation form is a form with fixed fields. `data/table-cell-edit` changes one cell of a list of records.

## States

- `rows`: a line of 3 small heads: Item, Quantity and Unit price with the currency sign. Below it, 2 rows. Each row has an item field, a quantity field, a price field and a remove button with a cross. The numbers are right-aligned. Below the rows are the button "Add line item" with a plus sign, a thin line, and the total with its word at the left and the amount at the right. Opens on: the form with its saved rows.
- `row-added`: a third row stands below the 2 rows. Its item field is empty and has the focus, its quantity is 1, and its price field shows a pale "0.00". The total does not change. Opens on: a click on "Add line item".
- `one-row`: one empty row. Its remove button is off, because a form keeps at least one row. The total is zero. Opens on: a new form, or the removal of each row but one.

## Transitions

- `rows` to `row-added`. Trigger: a click on "Add line item". Moves: the new row shows at once, and the button and the total go down by one row. The focus goes to the item field of the new row. 0 ms, none. estimated. The record of `data/new-item` has no value for this change.
- `row-added` to `rows`, and `rows` to `one-row`. Trigger: a click on a remove button. Moves: the row goes at once, and the parts below it go up. The focus goes to "Add line item". 0 ms, none. estimated.
- In each state. Trigger: a typed quantity or price. Moves: the total changes at once. 0 ms, none. estimated.

## Hard cases

- One row only: the remove button is off. It keeps its place, so the fields keep their widths.
- Empty price: the row adds nothing to the total. The total never shows an error.
- Long item name: the field keeps one line and scrolls its text.
- Many rows: the rows push the add button and the total down. The total does not stick to the window.
- Narrow screen: below 600 px a row takes 2 lines. The item and the remove button are on the first line, and the quantity and the price are on the second line. The line of heads does not show, so each field has its name only for a screen reader.
- Keyboard: Tab goes through the item, the quantity, the price and the remove button of each row, and then to the add button. Each remove button names its row, such as "Remove item 2".
- Currency: the head names the currency. The total has the sign before its amount.

## Notes

- The add button stands below the last row, at the place where the new row shows.
- The total stands below a line, so it reads as a sum of the rows above it.
- The focus goes to the new row after an add, and to the add button after a removal. So a person adds 5 rows with the keyboard alone.
- Kit controls in the place of the source's own: the price is a kit field, and the currency sign is in the head. The source puts the sign inside the field. The add button is a kit button with an outline.
- Parts of the source that the sketch leaves out: the handle that moves a row, because the kit has no handle. `data/new-item` draws it, in its variation live-preview. The link for sales tax is also left out.
- The item names and the amounts are sample content.
