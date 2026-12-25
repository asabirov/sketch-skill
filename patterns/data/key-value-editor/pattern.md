# Key value editor

Captured: 2026-12-17, from owner pictures
Best for: an operator maintains free key and value pairs on one record.
Platforms: web
Row opens: no rows. The designer chose a modal editor.
Layer: region
Patterns: none
Related: `data/property-sidebar`, the properties of one record. `data/activity-timeline`, the order of changes to one record.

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

- Edit opens a native modal titled Edit metadata. Each item has a Key input, a Value input and a trash button. Add another item sits at the left, and Cancel and Save sit at the right. Escape, Cancel and the close button discard the draft and return focus to Edit.
- Key and Value have the same 44 px height, with one line of text. The person can remove every row and save an empty record. Save uses a direct click action, so it also works inside a frame without native form submission.
- Fields have the kit label gap. Items are 24 px apart, and modal sections are 24 px apart, or 20 px on a phone.
- The closed block is 320 px wide in each state. The edit control is an icon-only kit secondary button at the heading, with the edit glyph and the accessible name Edit metadata. In the narrow block, a key takes 40% of the width at most, and a long key and a long value wrap each in its own column. In the closed block, a muted key and its value sit side by side in one row.
