# Table settings

Captured: 2026-12-17, drawn from owner feedback.
Best for: a table reader changes visible columns and text wrapping without leaving the table.
Platforms: all
Row opens: no rows.
Layer: part
Patterns: none
Related: `data/table-view-menus` has a Display settings button that can open this panel. `data/leaderboard#sort-heads` sorts by a click on a column head.

## States

- `closed`: The sliders button sits at the right end of the row above the table. Drawn. Opens on: its control or address hash.
- `open`: A popover aligns with the settings button right edge. It shows Wrap cells, columns and a disabled Reset to default link button. Drawn. Opens on: its control or address hash.
- `column-hidden`: Zone is unchecked and visible in the list. Its table column is hidden, and Reset to default is enabled. Drawn. Opens on: its control or address hash.
- `wrapped`: Wrap cells is on and table cells wrap. Reset to default is enabled. Drawn. Opens on: its control or address hash.

## Transitions

All changes are immediate. Duration: 0 ms, estimated. Easing: none, estimated.
`transitions.json` is empty because no transition animates.

## Hard cases

- At 390 px, the popover stays inside the viewport.
- Escape and a click outside close the popover. Escape returns focus to its control.
- Reduced motion keeps the same immediate changes.
- All values are samples. No action changes an external record.

## Notes

The settings button uses the kit sliders glyph. This record does not reuse the saved-view bar.
Each switch or checkbox change applies to the table at once. Checked columns appear first in the list, in the order of the table columns.
The column list uses the available height and shows a scroll hint when it cannot fit.
Reset restores the default columns and wrapping.
Below 848 px, the table scrolls horizontally inside its frame and shows a scroll hint.
The settings popover opens 4 px below its button. Reset to default uses the kit link button.
