# Chart data table

Captured: 2026-12-17, from owner pictures.
Best for: a report reader checks the exact value of each chart period without leaving the chart.
Platforms: web
Row opens: no rows. The table rows do not open.
Layer: region
Patterns: analytics/time-chart; analytics/add-filter-chips; analytics/compare-period; data/loading-state; data/empty-state
Related: `analytics/table-summary-graphs`, a table with a small chart in each row. `analytics/breakdown-table`, the shares of one total in a table.
Contains: chart: analytics/time-chart (needs current and previous lines); grouping (optional): analytics/add-filter-chips (needs group-added); comparison (optional): analytics/compare-period (needs compare-on).

## States

- `table`: The chart is one block, and the table is a second block below it. The chart has its own date axis, with a tick and a date for each period. The table has its own header, with one column for each chart period, and each column date has its year. The chart and the row names show Current with a solid line and Previous with a thin line. Each line is a step line. The first column of the table has the row names, and its name is Line. The 2 blocks have the same column width, so each chart period is exactly above its table column. The value axis is at the right of the chart. Above the chart, a Compare chip names the previous period, and a Group by add chip follows it. Shown in the picture. Opens on: the matching control or address hash.
- `grouped`: A grouping and a comparison together. Each region has 2 lines and 2 rows. The current line is solid with filled points. The previous line is thin and dashed with empty points of the same shape. North has circles and South has squares. A row named Previous follows the row of its region. The first column has the name Region. Drawn. The picture shows no grouping state. Opens on: the matching control or address hash.
- `group-limit`: A grouping by team has 4 teams, with a comparison. The chart draws the 3 largest teams, and one line above the chart says so. The table has 2 rows for each of the 4 teams. The rows of the fourth team have no line sample. Drawn. Opens on: the address hash.
- `chart-hover`: The sixth period has a thin vertical line and a dot on each line. A dark tooltip next to the line has the name "Plan value", then a row for the current line and a row for the previous line. Each row has a line sample, a date and a value. The table has no mark. Drawn, from an owner picture of another product. Opens on: the pointer or keyboard focus on a chart period.
- `column-marked`: The sixth period has a wash on its chart period and on its table column. Drawn. Opens on: a click or Enter on a chart period.
- `narrow`: The columns do not fit. Each block scrolls sideways on its own. A scroll in one block moves the other block to the same periods, so each period stays above its column. The first column and the value axis stay in place. Drawn. The picture shows no narrow state. Opens on: the address hash.
- `long-range`: A quarter to date has 73 days and ends on the same day as `table`. The chart and the table keep one column for each day, and each block scrolls sideways. About 12 days are in view at 1280 px. Shown in the picture. Opens on: the address hash.
- `loading`: The chips stay. The chart block has one grey block in the place of the chart. The table block has 3 bars in the place of the table rows. They stay still. Drawn. Opens on: the first load, a new range or Retry.
- `empty`: One block has one line, "No plan value in this range", and one button that opens a range with values. Drawn. Opens on: a range with no value.
- `failed`: One block has one line, "The plan value did not load", and a Retry button. No old value shows. Drawn. Opens on: a load that fails.

## Transitions

- All changes are immediate. Duration: 0 ms, estimated. Easing: none, estimated.
- `transitions.json` has the 4 changes of the chart and table link. Each one has 0 ms, because no transition animates.
- `table` to `chart-hover`. Trigger: the pointer or keyboard focus on a chart period. Moves: nothing. The line, the dots and the tooltip show at once.
- `table` to `column-marked`. Trigger: a click or Enter on a chart period. Moves: nothing. The wash shows at once, and the 2 blocks scroll at once.
- In `narrow`, a sideways scroll in one block. Moves: the other block, to the same periods, at once.
- In `loading`, the block and the bars stay still.
- Retry shows `loading` for 1000 ms in the sketch, then `table`. A product shows it for the time of the load.

## Chart and table link

- The pointer on a chart period shows a tooltip near the pointer, a thin vertical line on the period and a dot on each line that the chart draws.
- The tooltip has the name of the metric, then one row for each line that the chart draws. Each row has a line sample, the date and the value.
- The row of a previous line has the date of the earlier period. With a grouping, each row also has the name of its group.
- Keyboard focus on a chart period shows the same tooltip next to the period, at the top of the plot. The tooltip does not cover the focus ring.
- The pointer on a chart period never marks the table and never scrolls a block. The pointer on the table changes nothing.
- Keyboard focus never marks the table. It scrolls the 2 blocks by the least distance that shows the whole period, so the focus ring is in view.
- A click or Enter on a chart period marks the period and its table column with one wash. It scrolls the 2 blocks by the least distance that shows the whole period and its whole column. A column that is in view does not move.
- A second click or Enter on the same period removes the mark. The blocks do not scroll back.
- A sideways scroll in the chart block or in the table block moves the other block the same distance.
- Escape hides the tooltip and removes the mark.
- On a touch screen, a tap shows the tooltip and marks the column. A tap outside the chart hides the tooltip.
- No line below the table repeats the values of the column.

## Chart geometry

- The chart block and the table block have the same column width. Each period is one column of the plot, exactly above its table column.
- The first column of the table is fixed. The chart has an empty corner of the same width, so the plot starts where the first data column starts.
- The width of a column is the larger of 2 values: an equal share of the room, and the room that the longest value needs.
- When each column fits, nothing scrolls. When the columns do not fit, each block scrolls sideways on its own, and the other block follows.
- The first column, the corner of the chart and the value axis stay in place while a block scrolls.
- The table is as wide as its block. After its last column, it has empty room as wide as the value axis, so the 2 blocks scroll the same distance.
- The value of a period is a level across its column. A line rises or falls only on the edge between 2 columns.
- A line starts at the left edge of the first column and ends at the right edge of the last column. The last value has a level, so no line ends with a rise.
- The point of a period is at the centre of its column. The dot, the vertical line, the tick and the date of the chart are at that position. The header date and each value of the table column are at that same position.
- The chart has its own date axis below the plot. Each period has a tick and its date, with the year on a second line, 2 px below the date. If the dates do not fit, the axis has the date of each n-th period, always at the centre of that period.
- The table has its own header row. Each column has its date, with the year on a second line, 2 px below the date.

## Hard cases

- At 390 px, controls wrap and the page does not scroll sideways. About 2 periods are in view at one time, and each block scrolls for the others.
- At 820 px, about 8 of the 12 periods are in view. At 1280 px, the 12 periods fit and nothing scrolls.
- Each block scrolls inside its own box. The box of the table takes keyboard focus. The box of the chart takes keyboard focus when the chart periods are out of the tab order.
- Keyboard focus shows the tooltip as the pointer does. A range of more than 31 periods takes its chart periods out of the tab order, and the keyboard reads the same values in the table.
- The tooltip never covers the vertical line or a dot of its period.
- A tooltip that fits beside the line stays inside the part of the plot that is in view. Near the right edge it goes to the left of the line, and near the lower edge it goes above the pointer.
- A tooltip wider than half of that part has no room beside the line, as at 390 px. It then goes above the plot, at the line, and covers the note and the controls there.
- When the period of the tooltip scrolls out of view, the tooltip hides.
- If the page has no room above the plot, that tooltip goes below the plot and covers the date axis. A high tooltip also covers the top of the table block.
- The name of a chart period gives a screen reader the same values, so the tooltip is hidden from it. A marked period is a pressed button.
- A chart period is as wide as its table column, 66 px or more in the sketch, and as high as the plot.
- A grouping and a comparison together: the point shape names the group, and the line names the period. A group keeps its shape in the chart and in the 2 row names.
- Each line has a point at each second period, and always at the last period.
- More than 3 groups with a comparison: 8 lines or more are not clear in one ink. The chart draws the 3 groups with the largest current totals. The table keeps each group. A grouping with no comparison draws each group.
- A grouping never removes or disables the Compare control, and a comparison never removes the grouping.
- The value axis fits the lines that the chart draws, so a grouping does not leave half of the plot empty.
- A load that fails shows no old value, so no value misleads. Retry is the way out.
- Escape first hides the tooltip and removes the mark. With neither, Escape returns to the first state.
- Reduced motion has the same immediate changes.
- Sample values have no network loading or persistence.

## Notes

The chart and table share one set of sample values. The groups are in the order of their current totals, largest first.
The remove button of the Compare chip removes each Previous line and its row. The Compare add chip puts them back. The choice of the earlier period is in analytics/compare-period.
The row names of the table are the key of the chart, so the chart block has no second key. With a grouping, the first column has the name of the grouping. With no grouping, it has the name Line, because each row is a line of the chart and the periods are the other headers.
With a grouping and a comparison, the row of a group and its Previous row have no line between them. The Previous row has a regular weight.
For a screen reader, the name of a Previous row has its group, such as "North: Previous".
With no grouping, the thin line for the earlier period is the kit `compare` line. With a grouping, that line is also dashed and has empty points, because 4 to 6 lines run close together.
A dashed line means a projected value in the kit. This record has no projected value. analytics/time-chart also draws a second series as a dashed line with square points.
The point shapes are circle, square, triangle and diamond. They are local rules, because the kit draws only round points.
The kit draws tick values at the left, inside the chart. This record has them in a local column at the right of the chart, outside its scroll box, because the latest period is at the right and the values must stay in place.
The plot has a dashed grid line at the middle value and at the highest value. It has none at the lowest value, because the lower line of the plot is that line. A local rule puts each grid line 1 px lower, so the scroll box does not cut the line of the highest value.
The kit period labels are a row below the plot. This record has that row as the date axis of the chart. Local rules draw the tick of each date and put the year on a second line, 2 px below the date.
The kit plot and the kit table each take their own width. Local rules give both the same column width, as a whole number of px, and the same fixed width at the left, so a period and its column have one x.
Each value has the width of the longest value and is in the centre of its column. So the decimal points are in one line, and the value is below the point of its period.
The kit has no rule for a drawn scrollbar, a marked column or a fixed first column. This record draws each one with local rules: an outlined thumb on a thin line, a wash on the marked column, and a line at the right of the fixed column.
The kit tooltip holds one short line above its control. This tooltip has rows and follows the pointer, so it has local rules. It keeps the dark look of the kit tooltip and of the tooltip in analytics/time-chart.
The sample of a tooltip row is the line sample of the table row with the dot of the line. With no grouping, the dot is filled for the current line and empty for the previous line.
The owner picture has a colour for each line. A sketch has one ink, so the line sample has the job of the colour.
The chips and the add buttons have the look of analytics/add-filter-chips, also with local rules.
The loading bars are kit skeleton bars. The loading block, the empty line and the failed line follow data/loading-state and data/empty-state.
The comparison rows and grouping are optional. Narrow width, hover and the marked column are states, not variations.
Started from analytics/time-chart, variation level-line.
