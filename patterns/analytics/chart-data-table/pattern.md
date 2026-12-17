# Chart Data Table

Captured: 2026-12-17, from owner pictures.
Best for: a report reader checks the exact value of each chart period without leaving the chart.
Row opens: no rows. The table rows do not open.
Layer: region
Patterns: analytics/time-chart; analytics/add-filter-chips
Contains: chart: analytics/time-chart (needs current and previous lines); grouping (optional): analytics/add-filter-chips (needs group-added).

## States

- `table`: The chart and table show Current and Previous with matching solid and dashed keys. Shown in the picture. Opens on: the matching control or address hash.
- `grouped`: One row and one line show each region. Drawn. The picture shows no grouping state. Opens on: the matching control or address hash.
- `chart-hover`: The sixth period has a marked table column. Drawn. The picture shows no hover state. Opens on: the address hash.
- `narrow`: The first column stays fixed while the values scroll sideways. Drawn. The picture shows no narrow state. Opens on: the address hash.

## Transitions

All state changes replace the content at once. Duration: 0 ms, estimated. Easing: none, estimated.
`transitions.json` is empty because the sketch has no animated transition.

## Hard cases

- At 390 px, controls wrap and the chart fits the page.
- The table scrolls inside its own region. Its first column stays fixed.
- Keyboard focus marks chart periods as the pointer does.
- Escape returns to the first state.
- Reduced motion has the same immediate changes.
- Sample values have no network loading or persistence.

## Notes

The chart and table share one set of sample values. Grouping replaces the period comparison with two region series.
The comparison rows and grouping are optional. Narrow width and hover are states, not variations.
Started from analytics/time-chart, variation level-line.
