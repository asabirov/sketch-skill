# Chart Data Table

Captured: 2026-12-17, from owner pictures.
Best for: a report reader checks the exact value of each chart period without leaving the chart.
Platforms: web
Row opens: no rows. The table rows do not open.
Layer: region
Patterns: analytics/time-chart; analytics/add-filter-chips
Contains: chart: analytics/time-chart (needs current and previous lines); grouping (optional): analytics/add-filter-chips (needs group-added).

## States

- `table`: One frame holds the chart and the table. The table has one column for each chart period, and each column date has its year. The chart and the row names show Current with a solid line and Previous with a thin line. The value axis is at the right of the chart. Shown in the picture. Opens on: the matching control or address hash.
- `grouped`: One row and one line show each region. Drawn. The picture shows no grouping state. Opens on: the matching control or address hash.
- `chart-hover`: The sixth period has a marked table column. Drawn. The picture shows no hover state. Opens on: the address hash.
- `narrow`: The first column stays fixed while the values scroll sideways. Drawn. The picture shows no narrow state. Opens on: the address hash.
- `long-range`: A quarter to date has 78 days. The chart draws each day, and its labels name the first day of each month. The table keeps one column for each day and scrolls sideways. Shown in the picture. Opens on: the address hash.

## Transitions

All state changes replace the content at once. Duration: 0 ms, estimated. Easing: none, estimated.
`transitions.json` is empty because the sketch has no animated transition.

## Hard cases

- At 390 px, controls wrap and the chart fits the page.
- The table scrolls inside its own region. Its first column stays fixed.
- Keyboard focus marks chart periods as the pointer does. A range of more than 31 periods takes its chart periods out of the tab order, and the keyboard reads the same values in the table.
- A chart period is narrower than 44 px. The table gives the same value, so the period is not the only way to it.
- A marked period scrolls the table to its column. A line below the frame gives the date and the values of that period.
- Escape returns to the first state.
- Reduced motion has the same immediate changes.
- Sample values have no network loading or persistence.

## Notes

The chart and table share one set of sample values. Grouping replaces the period comparison with two region series.
The row names of the table are the key of the chart, so the frame has no second key.
The thin line for the earlier period is the kit `compare` line. A dashed line means a projected value in the kit.
The kit draws tick values at the left. This record moves them to the right with 2 local rules, because the latest period is at the right.
The comparison rows and grouping are optional. Narrow width and hover are states, not variations.
Started from analytics/time-chart, variation level-line.
