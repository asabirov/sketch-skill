# Compare period

Captured: 2026-12-17, drawn from owner feedback.
Best for: a report reader chooses an earlier period and checks its line against the current period.
Platforms: web
Row opens: no rows.
Layer: region
Patterns: none
Related: `analytics/report-controls` has a Compare to button with no choice of period. `analytics/time-chart` draws a chart over time. `data/date-range-picker` picks a range on a calendar.

## States

- `compare-off`: only the current line shows, with a Compare add chip. The add chip has a dashed line and a plus in a circle. Opens on: the address of the page.
- `period-menu`: a popover below the chip lists Previous period, Previous year and Custom range, and checks the chosen period. Opens on: a click on the chip.
- `compare-on`: the chart has a thin line for the previous period. The key names the 2 lines, and the numbers above the chart give the dates and the last value of each period. Opens on: Previous period in the list.
- `previous-year`: the chip names the previous year, and the thin line and the second number show its values. Opens on: Previous year in the list.
- `custom-range`: the same popover shows Back, Custom range, a From date, a To date and Apply. Opens on: Custom range in the list.
- `custom-on`: the chip shows the dates of the custom range. Opens on: Apply.
- `no-earlier-data`: the current line stays, and a line of text says that the earlier period has no data. The chip stays, so a person chooses another period. Opens on: a range before the first day with data.

## Transitions

All changes are immediate. Duration: 0 ms, estimated. Easing: none, estimated.
`transitions.json` is empty because no transition animates.

## Hard cases

- No earlier data: the thin line and the second number go. The earlier period never becomes a line at zero.
- A custom range that is shorter than the current period: the thin line stops after the last day of the range.
- A To date before the From date: the To field shows an error, and the range does not change.
- A custom range longer than the current period: the To field shows an error, and the range does not change.
- A removal: the clear button in the circle removes the comparison. The add chip comes back in the same place and gets the focus.
- At 390 px, the popover stays inside the viewport, and the chart keeps 3 date labels.
- Escape and a click outside close the popover. Escape returns focus to its chip.
- Reduced motion keeps the same immediate changes.
- All values are samples. No action changes an external record.

## Notes

- The earlier period is a thin line, as the chart rules of the kit say. The kit keeps a dashed line for a projected value.
- The 2 numbers above the chart name their dates, so a person reads which days the thin line shows.
- The chip holds a clear button, a name, a short line, a bold value and a chevron. The bold weight gives emphasis in the one-ink sketch.
- The list of periods and the date fields are steps of one popover. Back returns to the list.
- Candidate kit part: a removable value chip. It is a kit input group with the `rounded` modifier, an `action` addon for the clear button and a quiet button.
- New glyphs: `plus-circle` and `close-circle`.
- Left out, because a whole page owns them: the page path, the export buttons, the date range and the interval of the report, and the visible table of values. Screen readers get the values in the data table of the chart.
- Every control is 44 px high.
