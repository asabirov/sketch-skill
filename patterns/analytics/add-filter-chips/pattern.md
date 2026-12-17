# Add filter chips

Captured: 2026-12-17, drawn from owner feedback.
Best for: a report reader adds a condition in two steps, then edits or removes its chip.
Row opens: no rows.
Layer: part
Patterns: none

## States

- `chips`: Group by and Filter add controls. Drawn. Opens on: its control or address hash.
- `group-menu`: The grouping list. Drawn. Opens on: its control or address hash.
- `group-added`: The selected grouping and remove control, with an optional confirmation toast. Drawn. Opens on: its control or address hash.
- `filter-menu`: An anchored popover lists Team and Seats without a visible heading. Its accessible name is Filter. Drawn. Opens on: its control or address hash.
- `filter-choice`: The same popover shows Back, Team, a choice select and Apply. Drawn. Opens on: its control or address hash.
- `filter-number`: The same popover shows Back, Seats, a condition select, an arrow and a number field, then Apply. Drawn. Opens on: its control or address hash.
- `filter-added`: One chip holds a round remove button, field, divider and value. Its main button opens the saved field controls. Drawn. Opens on: its control or address hash.
- `compare-off`: An optional Compare add chip. Drawn. Opens on: its control or address hash.
- `compare-added`: An optional compound comparison chip with an 8 px gap after its clear circle. Drawn. Opens on: its control or address hash.

## Transitions

All changes are immediate. Duration: 0 ms, estimated. Easing: none, estimated.
`transitions.json` is empty because no transition animates.

## Hard cases

- At 390 px, the controls wrap and each popover stays inside the viewport.
- Escape and a click outside close the popover. Escape returns focus to its control.
- Reduced motion keeps the same immediate changes.
- All values are samples. No action changes an external record.

## Notes

The field list and field controls are steps of one popover. Back returns to the field list.
Apply saves the field type, condition and value. The applied chip opens step 2 with those saved values.
The round clear button removes the filter.
Grouping and comparison are optional.

The grouping confirmation uses a kit toast, so it does not move the controls.
The comparison chip uses a centred kit close icon and matching outer insets for its circle and chevron.
The drawn toast stays until the state changes. Its appearance is immediate, with an estimated duration of 0 ms.

Candidate kit part: a removable value chip, shared with analytics/compare-period.
The chip uses the pill input group, round icon button and quiet value button. The comparison use adds an optional chevron.
Every control in the row is 44 px high. The text shares one baseline within each wrapped row.
