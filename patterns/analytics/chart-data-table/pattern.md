# Chart Data Table

Captured: 2026-12-17, from owner pictures.
Best for: a report reader checks the exact value of each chart period without leaving the chart.
Platforms: web
Row opens: no rows. The table rows do not open.
Layer: region
Patterns: analytics/time-chart; analytics/add-filter-chips; analytics/compare-period; data/loading-state; data/empty-state
Contains: chart: analytics/time-chart (needs current and previous lines); grouping (optional): analytics/add-filter-chips (needs group-added); comparison (optional): analytics/compare-period (needs compare-on).

## States

- `table`: One frame holds the chart and the table. The table has one column for each chart period, and each column date has its year. The chart and the row names show Current with a solid line and Previous with a thin line. The value axis is at the right of the chart. Above the frame, a Compare chip names the previous period, and a Group by add chip follows it. Shown in the picture. Opens on: the matching control or address hash.
- `grouped`: A grouping and a comparison together. Each region has 2 lines and 2 rows. The current line is solid with filled points. The previous line is thin and dashed with empty points of the same shape. North has circles and South has squares. A row named Previous follows the row of its region. The first column has the name Region. Drawn. The picture shows no grouping state. Opens on: the matching control or address hash.
- `group-limit`: A grouping by team has 4 teams, with a comparison. The chart draws the 3 largest teams, and one line above the chart says so. The table has 2 rows for each of the 4 teams. The rows of the fourth team have no line sample. Drawn. Opens on: the address hash.
- `chart-hover`: The sixth period has a wash on its chart period and on its table column. Drawn. The picture shows no hover state. Opens on: the address hash.
- `narrow`: The first column stays fixed while the values scroll sideways. Drawn. The picture shows no narrow state. Opens on: the address hash.
- `long-range`: A quarter to date has 78 days. The chart draws each day, and its labels name the first day of each month. The table keeps one column for each day and scrolls sideways. Shown in the picture. Opens on: the address hash.
- `loading`: The chips stay. In the frame, one block has the place of the chart and 3 bars have the place of the table rows. They pulse. Drawn. Opens on: the first load, a new range or Retry.
- `empty`: The frame has one line, "No plan value in this range", and one button that opens a range with values. Drawn. Opens on: a range with no value.
- `failed`: The frame has one line, "The plan value did not load", and a Retry button. No old value shows. Drawn. Opens on: a load that fails.

## Transitions

- `loading`. Moves: the block and the bars pulse (opacity), 1000 ms, ease. estimated.
- Each other state change replaces the content at once. Duration: 0 ms, estimated. Easing: none, estimated.
- With reduced motion, the block and the bars stay still.
- Retry shows `loading` for 1000 ms in the sketch, then `table`. A product shows it for the time of the load.

## Chart and table link

- The pointer on a chart period marks the period and its table column. The pointer on a table column marks the column and its chart period.
- The pointer never scrolls the table. If the column of the period is not in view, only the chart period shows the mark.
- A click or keyboard focus on a chart period scrolls the table by the least distance that shows its column. A column that is in view does not move.
- One wash marks the period and its column. No line below the frame repeats the values of the column.

## Hard cases

- At 390 px, controls wrap and the chart fits the page.
- The table scrolls inside its own region. Its first column stays fixed.
- Keyboard focus marks chart periods as the pointer does. A range of more than 31 periods takes its chart periods out of the tab order, and the keyboard reads the same values in the table.
- A chart period is narrower than 44 px. The table gives the same value, so the period is not the only way to it.
- A grouping and a comparison together: the point shape names the group, and the line names the period. A group keeps its shape in the chart and in the 2 row names.
- Each line has a point at about 6 periods, and always at the last period. A long range keeps the same number of points.
- More than 3 groups with a comparison: 8 lines or more are not clear in one ink. The chart draws the 3 groups with the largest current totals. The table keeps each group. A grouping with no comparison draws each group.
- A grouping never removes or disables the Compare control, and a comparison never removes the grouping.
- The value axis fits the lines that the chart draws, so a grouping does not leave half of the plot empty.
- A load that fails shows no old value, so no value misleads. Retry is the way out.
- Escape returns to the first state.
- Reduced motion has the same immediate changes.
- Sample values have no network loading or persistence.

## Notes

The chart and table share one set of sample values. The groups are in the order of their current totals, largest first.
The remove button of the Compare chip removes each Previous line and its row. The Compare add chip puts them back. The choice of the earlier period is in analytics/compare-period.
The row names of the table are the key of the chart, so the frame has no second key. With a grouping, the first column has the name of the grouping.
With a grouping and a comparison, the row of a group and its Previous row have no line between them. The Previous row has a regular weight.
For a screen reader, the name of a Previous row has its group, such as "North: Previous".
With no grouping, the thin line for the earlier period is the kit `compare` line. With a grouping, that line is also dashed and has empty points, because 4 to 6 lines run close together.
A dashed line means a projected value in the kit. This record has no projected value. analytics/time-chart also draws a second series as a dashed line with square points.
The point shapes are circle, square, triangle and diamond. They are local rules, because the kit draws only round points.
The kit draws tick values at the left. This record moves them to the right with 2 local rules, because the latest period is at the right.
The kit has no rule for a drawn scrollbar, a marked column or a fixed first column. This record draws each one with local rules: an outlined thumb on a thin line, a wash on the marked column, and a line at the right of the fixed column.
The chips and the add buttons have the look of analytics/add-filter-chips, also with local rules.
The loading bars are kit skeleton bars. The loading block, the empty line and the failed line follow data/loading-state and data/empty-state.
The comparison rows and grouping are optional. Narrow width and hover are states, not variations.
Started from analytics/time-chart, variation level-line.
