# Key Value Editor

Captured: 2026-12-17, from owner pictures
Best for: an operator maintains free key and value pairs on one record.
Row opens: no rows. The designer chose a modal editor.
Layer: region
Patterns: none

## States

- `empty`: An empty property box with Edit. Based on the picture. Opens on: the `empty` hash.
- `filled`: The saved key and value pairs show with Edit. Drawn. The source shows no such state. Opens on: the `filled` hash or its control.
- `editor-open`: A modal has Key inputs, Value text areas, trash buttons, Add another item, Cancel and Save. Drawn. The source shows no such state. Opens on: the `editor-open` hash or its control.
- `row-added`: An empty third item follows two filled items inside the modal. Drawn. The source shows no such state. Opens on: the `row-added` hash or its control.
- `row-removed`: One item remains inside the modal after a removal. Drawn. The source shows no such state. Opens on: the `row-removed` hash or its control.
- `error`: An empty key has a validation error inside the modal. Drawn. The source shows no such state. Opens on: the `error` hash or its control.

- `editor-empty`: The empty record opens a modal with one blank Key and Value row. Drawn. The source shows no such state. Opens on: Edit or its hash.

## Transitions

- State changes fade the destination in. An open editor fades the modal itself. Duration: 160 ms. Delay: 0 ms. Easing: ease-out. All values are estimated.
- Typing, adding rows and removing rows update in place. Duration: 0 ms, estimated.
- Reduced motion removes the fade.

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
- In the error state, Save stays off until a field changes. The error message gives the reason.

## Owner layout revision

- Edit opens a native modal titled Edit metadata. The closed record remains behind it.
- Each item has a Key input, a Value text area and a trash button.
- Add another item sits at the left. Cancel and Save sit at the right.
- Escape, Cancel and the close button discard the draft and return focus to Edit.
- The state formerly called edit is now editor-open.
- Fields have the kit label gap. Items are 24 px apart. Modal sections are 24 px apart, or 20 px on a phone.

## Empty editor revision

- Key and Value start at the same 44 px height, with one line of text.
- Value grows as text wraps and also permits vertical resizing.
- The person can remove every row and save an empty record.
- Save uses a direct click action, so it also works inside a frame without native form submission.
- The existing editor states remain Drawn. The new state uses the same estimated 160 ms entry fade.
