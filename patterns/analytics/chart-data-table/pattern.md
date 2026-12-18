# Chart Data Table

Captured: 2026-12-17, from owner pictures.
Best for: a report reader checks the exact value of each chart period without leaving the chart.
Platforms: web
Row opens: no rows. The table rows do not open.
Layer: region
Patterns: analytics/time-chart; analytics/add-filter-chips; analytics/compare-period
Contains: chart: analytics/time-chart (needs current and previous lines); grouping (optional): analytics/add-filter-chips (needs group-added); comparison (optional): analytics/compare-period (needs compare-on).

## States

- `table`: One frame holds the chart and the table. The table has one column for each chart period, and each column date has its year. The chart and the row names show Current with a solid line and Previous with a thin line. The value axis is at the right of the chart. Above the frame, a Compare chip names the previous period, and a Group by add chip follows it. Shown in the picture. Opens on: the matching control or address hash.
- `grouped`: One row and one line show each region. The Compare chip stays in its place. It is disabled, and one line next to it says "Remove the grouping to compare." Drawn. The picture shows no grouping state. Opens on: the matching control or address hash.
- `chart-hover`: The sixth period has a wash on its chart period and on its table column. Drawn. The picture shows no hover state. Opens on: the address hash.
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
- The pointer marks a period and its column, and it never scrolls the table. A click or keyboard focus on a period scrolls the table by the least distance that shows its column.
- One wash marks the period and its column. No line below the frame repeats the values of the column.
- A grouping and a comparison together need 4 lines in one ink, and such a chart is not clear. So the chart draws only the grouping.
- A grouping never removes the Compare control. The control stays visible and disabled, and the reason is plain text next to it, not a tooltip.
- Escape returns to the first state.
- Reduced motion has the same immediate changes.
- Sample values have no network loading or persistence.

## Notes

The chart and table share one set of sample values. A grouping shows two region series and turns the period comparison off.
The record keeps the comparison while a grouping is on. When the person removes the grouping, the comparison rows return.
The remove button of the Compare chip removes the Previous line and its row. The Compare add chip puts them back. The choice of the earlier period is in analytics/compare-period.
The row names of the table are the key of the chart, so the frame has no second key.
The thin line for the earlier period is the kit `compare` line. A dashed line means a projected value in the kit.
The kit draws tick values at the left. This record moves them to the right with 2 local rules, because the latest period is at the right.
The kit has no rule for a drawn scrollbar, a marked column or a fixed first column. This record draws each one with local rules: an outlined thumb on a thin line, a wash on the marked column, and a line at the right of the fixed column.
The chips and the add buttons have the look of analytics/add-filter-chips, also with local rules. A disabled chip has 40% opacity, as a disabled kit button.
The comparison rows and grouping are optional. Narrow width and hover are states, not variations.
Started from analytics/time-chart, variation level-line.
