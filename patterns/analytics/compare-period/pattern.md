# Compare period

Captured: 2026-12-17, drawn from owner feedback.
Best for: a report reader chooses an earlier period and checks its line against the current period.
Row opens: no rows.
Layer: region
Patterns: analytics/add-filter-chips; analytics/time-chart; data/date-range-picker

## States

- `compare-off`: Only the current line shows, with an add control. Drawn. Opens on: its control or address hash.
- `period-menu`: A menu aligns with the chip left edge, 4 px below it, and checks the chosen period. Drawn. Opens on: its control or address hash.
- `compare-on`: The current solid line and earlier dashed line show with their legend. Drawn. Opens on: its control or address hash.
- `previous-year`: The chip names the previous year. Drawn. Opens on: its control or address hash.
- `custom-range`: An anchored popover holds spaced date fields and one action row with quiet Cancel and primary Apply range. Drawn. Opens on: its control or address hash.
- `custom-on`: The chip shows the chosen custom range. Drawn. Opens on: its control or address hash.
- `no-earlier-data`: The current line stays visible with an earlier-period no-data message. Drawn. Opens on: its control or address hash.

## Transitions

All changes are immediate. Duration: 0 ms, estimated. Easing: none, estimated.
`transitions.json` is empty because no transition animates.

## Hard cases

- At 390 px, the controls wrap and each popover stays inside the viewport.
- Escape and a click outside close the popover. Escape returns focus to its control.
- Reduced motion keeps the same immediate changes.
- All values are samples. No action changes an external record.

## Notes

Candidate kit part: a removable value chip, composed from the pill input group, round icon button, quiet button and optional chevron.
The chip holds a round clear control, Compare label, divider, bold selected value and chevron.
The bold weight supplies emphasis in the one-ink sketch. No new kit part is installed.
Custom dates are optional. Missing earlier data never becomes a zero line.
The chip uses an 8 px gap between the clear circle and Compare.
The kit close icon is centred in the circle. The circle and chevron have matching outer insets.
Popovers stay below their controls and scroll internally when the viewport limits their height.

The same candidate kit part holds applied filters in analytics/add-filter-chips.
The add control and comparison chip are 44 px high, with aligned text baselines.
