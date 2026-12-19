# Key Value Editor

Captured: 2026-12-17, from owner pictures
Best for: an operator maintains free key and value pairs on one record.
Platforms: web
Row opens: no rows. The designer chose a modal editor.
Layer: region
Patterns: none

## States

- `empty`: An empty property box at the width of a side column, with an icon-only edit button at the heading. Based on the picture. Opens on: the `empty` hash.
- `filled`: The saved pairs show in a table with the edit button. Each row has a key and its value side by side. Drawn. The source shows no such state. Opens on: the `filled` hash or its control.
- `editor-open`: A modal has Key inputs, Value inputs, trash buttons, Add another item, Cancel and Save. Drawn. The source shows no such state. Opens on: the `editor-open` hash or its control.
- `row-added`: An empty third item follows two filled items inside the modal. Drawn. The source shows no such state. Opens on: the `row-added` hash or its control.
- `row-removed`: One item remains inside the modal after a removal. Drawn. The source shows no such state. Opens on: the `row-removed` hash or its control.
- `error`: An empty key has a validation error inside the modal. Drawn. The source shows no such state. Opens on: the `error` hash or its control.

- `editor-empty`: The empty record opens a modal with one blank Key and Value row. Drawn. The source shows no such state. Opens on: Edit or its hash.

## Transitions

- State changes fade the destination in with the kit motion `open`. An open editor fades the modal itself. Duration: 120 ms. Delay: 0 ms. Easing: cubic-bezier(0.23, 1, 0.32, 1). All values are estimated.
- Typing, adding rows and removing rows update in place. Duration: 0 ms, estimated.
- Reduced motion ends the fade at once.

## Hard cases

- Narrow width: labels wrap, and controls retain their targets.
- Long values: text wraps inside the region.
- Keyboard: each control has a label and visible focus.
- No network: this sketch changes only local sample data.

## Notes

- Web record only.
- Started from `data/form-add-rows`. Only kit controls remain after the block extraction.
- Free pairs are not priced line items. The editor permits zero rows.
- Save commits the draft locally. Cancel discards it.
- Empty or duplicate keys show an error. Empty values show an error.
- In the error state, Save stays off until a field changes or a removal leaves only valid rows. The error message gives the reason.
- After a removal, the rows are checked again. If each row that remains is valid, or no row remains, the error message goes and Save is on.

## Owner layout revision

- Edit opens a native modal titled Edit metadata. The closed record remains behind it.
- Each item has a Key input, a Value input and a trash button.
- Add another item sits at the left. Cancel and Save sit at the right.
- Escape, Cancel and the close button discard the draft and return focus to Edit.
- The state formerly called edit is now editor-open.
- Fields have the kit label gap. Items are 24 px apart. Modal sections are 24 px apart, or 20 px on a phone.

## Empty editor revision

- Key and Value have the same 44 px height, with one line of text.
- The person can remove every row and save an empty record.
- Save uses a direct click action, so it also works inside a frame without native form submission.
- The existing editor states remain Drawn. The new state uses the same estimated entry fade.

## Restored details

- The closed block is 320 px wide in each state, as in a side column. The modal keeps its own width.
- The edit control is an icon-only button at the heading. It is a kit secondary button with the edit glyph and the accessible name Edit metadata. Its outline ends on the right edge of the block.
- In the narrow block, a key takes 40% of the width at most. A long key and a long value wrap, each in its own column.
- Not drawn: the side column and the content next to it. They belong to the whole page.

## Owner fix round

- Value is a one-line input, the same as Key. It has no scroll bar and no resize handle. A long value scrolls inside its field.

## Owner fix round 2

- The closed block has the earlier table layout again: a muted key and its value side by side in one row. The bold key above its value is removed.
- The editor did not change. Key and Value stay one-line inputs.
