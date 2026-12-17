# Add filter chips

Captured: 2026-12-17, drawn from owner feedback.
Best for: a report reader adds a grouping, a comparison or a filter in two steps, then edits or removes its chip.
Platforms: web
Row opens: no rows.
Layer: part
Patterns: none
Related: `analytics/report-controls` is a bar with a custom range of months and a direction. `data/filter-bar` filters a list of records by many kinds of field. `data/date-range-picker` picks a custom range of days.

## States

- `chips`: a Date range chip, an Interval chip and 3 add chips: Compare, Group by and Filter. Each add chip has a dashed line and a plus in a circle. A table below the row shows the new seats for each day. Opens on: the address of the page.
- `group-menu`: a menu below Group by lists Region and Team. Opens on: a click on Group by.
- `group-added`: the Group by chip takes the place of its add chip, and the table has one row for each region. Opens on: a choice in the menu.
- `filter-menu`: a popover below Filter lists the fields that have no filter: Team and Seats. It has no visible heading. Its accessible name is Filter. Opens on: a click on Filter.
- `filter-choice`: the same popover shows Back, Team, a select of teams and Apply. Opens on: Team in the list of fields.
- `filter-number`: the same popover shows Back, Seats, a condition select, an arrow and a number field, then Apply. Opens on: Seats in the list of fields.
- `filter-added`: the Team chip stands before the Filter add chip, and the table counts only the accounts of that team. Opens on: Apply.
- `compare-added`: the Compare chip takes the place of its add chip, and the table has a second row for the earlier period. Opens on: a choice in the Compare menu.
- `all-added`: a comparison, a grouping and 2 filters stand together. The Filter add chip goes, because each field has a filter. Opens on: its address hash.
- `no-match`: no account matches the filters. A line says so, and a Clear filters button removes the filters. The grouping stays. Opens on: a filter that no account matches.

## Transitions

All changes are immediate. Duration: 0 ms, estimated. Easing: none, estimated.
`transitions.json` is empty because no transition animates.

## Hard cases

- A filter and a grouping together: each one has its own value. A new filter, an edit or a removal never changes the grouping or the comparison.
- A removal: each set chip has the same clear button in a circle at its left end. The add chip comes back in the same place and gets the focus.
- An edit of a filter: a click on the name or the value of the chip opens the field controls with the saved values. This popover has no Back button, because the chip keeps its field.
- Each field has a filter: the Filter add chip goes. It comes back when a person removes a filter.
- No match: the line and the Clear filters button take the place of the table, so the state has a way out.
- A group with no matching account: the table shows no row for it.
- A long range with a short interval: the table scrolls sideways in its box. The name of each row stays at the left.
- The box of the table takes keyboard focus and has a name, so a keyboard scrolls the table sideways.
- At 390 px, the chips wrap and each popover stays inside the viewport. The table keeps its columns and scrolls sideways.
- Escape and a click outside close a menu or a popover. Escape returns focus to its chip.
- Reduced motion keeps the same immediate changes.
- All values are samples. No action changes an external record.

## Notes

- Each control changes the table at once. Only a filter has an Apply button, because a filter has more than one field.
- A set chip holds a clear button, a name, a short line and a bold value. Date range has no clear button, because a report always has a range.
- A chip with a value from a list is a kit select, so it has the chevron of a select. A filter chip opens field controls, so it has no chevron.
- The name of a select chip is the label of its select, so a click on the name moves focus to the value. The clear button stays a separate control.
- The Interval chip has no name. Its values name it: Daily, Weekly and Monthly.
- The field list and the field controls are steps of one popover. Back returns to the field list.
- With a comparison and a grouping, each group has a second row for the earlier period.
- The chip is a kit input group with the `rounded` modifier, an `action` addon for the clear button and a `quiet` select. The add chip is a kit pill button with a dashed line.
- New glyphs: `plus-circle` and `close-circle`.
- Left out, because a whole page owns them: the page path, the big total with its update time, the export and link buttons, and the chart. The table stands for the report.
- A custom date range is left out. `data/date-range-picker` draws it.
- Every control is 44 px high. The text shares one baseline within each wrapped row.
