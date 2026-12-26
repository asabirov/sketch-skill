# Filter tabs

Captured: 2026-12-17, owner pictures
Best for: people narrow a long list to one status with one click.
Platforms: web
Row opens: no rows
Layer: part
Patterns: none
Related: `data/filter-bar`, a filter field above a list. `analytics/add-filter-chips`, filters that a report reader adds and edits.
Contains: status buttons: kit buttons; tab actions: kit menu items.

## States

- `selected`: The row has one selected status. The selected tab has a thicker line and bold words. Opens on: load. Based on the picture.
- `menu-open`: The menu lists tabs absent from the row, each with Add. Below a divider, one action hides the current tab and names it, such as "Hide the All tab". Opens on: More tabs. Drawn from owner notes.
- `hidden-tabs`: Ready is hidden, and the view shows the first remaining tab. Opens on: Hide Ready. Drawn from owner notes.
- `tab-added`: Paused is first in the row, and the current filter stays selected. Opens on: Add Paused. Drawn from owner notes.
- `all-shown`: The list shows All tabs are shown when every tab fits. Opens on: More tabs. Drawn from owner notes.
- `narrow`: Tabs that do not fit appear in the menu with Add. Opens on: resize or its hash. Drawn from owner notes.

## Transitions

- Opening the menu runs the kit `open` motion (`sketch-motion-open`): opacity over 120 ms, `cubic-bezier(0.23, 1, 0.32, 1)`, 0 ms delay. All values are estimated.
- Selection, adding, hiding, and closing change at once. Duration 0 ms and delay 0 ms are estimated.

## Hard cases

- Narrow width: the menu lists both hidden tabs and tabs that do not fit. It excludes every visible tab.
- Add moves its tab to the start of the row and closes the menu. The current filter stays selected and visible.
- If space is limited, another tab moves into the menu. Resizing updates the list while the menu stays open.
- Hide removes the current tab and selects the first remaining tab. The hidden tab gets an Add action in the open menu.
- The last remaining tab cannot be hidden. Its Hide action is disabled.
- At narrow widths, the all-shown state lists overflow tabs instead of the quiet line.
- Keyboard: Tab reaches controls. Escape closes the menu and returns focus to More tabs. The selected tab keeps the kit focus ring, because its selected mark is not an outline.
- Reduced motion: the opacity animation is removed.
- Labels use short status names. No source timing was measured.

## Notes

- Tabs have no counts. The result list shows sample records. It is not a record editor.
- Started from `data/filter-bar` and retained its kit controls. The More tabs button holds the kit `more` icon.
- Left out, because a whole page owns them: the table with its check boxes, and the pager with the count of results.
- The menu has no row options, sub popover, hidden suffix, or selection check mark.
- No drag reordering, saved tabs, or rating variation is included.
- Every duration is an estimate. Values are proposals for design review only.
- The menu follows its button with an 8 px gap. Placement changes without motion, with estimated duration and delay of 0 ms.
- Menu rows use the kit minimum height of 44 px, vertical padding of 8 px, and horizontal padding of 12 px.
- The menu has 8 px outer padding and no extra row gap. Its width follows its content within the viewport.
