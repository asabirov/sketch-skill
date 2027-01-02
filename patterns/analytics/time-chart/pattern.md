# Chart over time

Captured: 2026-11-25, recorded by an agent
Best for: a report that shows how one value, or 2 values and their difference, moved over the periods of a range, with the totals of the range above the chart.
Platforms: all
Row opens: no rows.
Patterns: none
Related: `analytics/report-controls` sets the range and the series. `analytics/flow-chart` shows where the money came from and went. `analytics/breakdown-table` splits the same totals by source or category. `analytics/balance-card` shows the total of today.

## Parts

A product builds its chart from these parts. The sketch shows them with a cash flow report: the first series is the money in, the second series is the money out, and the difference is the net cash flow. Another product gives its own series, such as new and lost customers, stock in and stock out, or one series of orders.

| Part | Choices | What it is for |
| --- | --- | --- |
| Series | 1 series, or 2 series and their difference | One series for one total of each period. 2 series when one adds and the other takes away. |
| Marks | Bars up and down with a line, lines, or split bars | Bars for the total of a period. Lines for the shape of the change. A split bar for the largest part of a total. |
| Periods | Month or quarter | A group button changes the period. A long range needs the longer period. |
| Totals | 1 to 3 numbers above the chart | The answer of the report in numbers, with the main total largest. |
| Tooltip | The values of one period | The exact values, which the marks only show by size. |
| Projection | A dashed line after today | The periods that have no actual value yet. |
| Reference level | One dotted line with its name | A limit that the reader watches, such as a plan limit or a minimum balance. |

## Scenarios

- See at one look whether each period added more than it took away.
- Compare how the 2 series moved over the range.
- See how large the main category of a series is in each period.
- Group the periods by month or by quarter.
- Read the exact values of one period.
- See only one series, when the filter bar asks for it.
- See where a level goes after today, and how near it is to a limit.

## States

- `overview`: the totals of the range: the net cash flow (largest), the money in and the money out. Below them, a group button (Month) and a switch with Overview, Lines and By category. In the chart, money in is a bar up from the zero line, money out is a bar down, and the net cash flow is a line with points over the bars. The values stand in a margin at the left. A key names each mark. Opens on: the address of the page.
- `hover`: the period gets a ground, and a dark tooltip gives the period name and its money in, money out and net. A new view or a new grouping hides the tooltip. Opens on: the pointer on a period.
- `line`: money in is a solid line with round points, and money out is a dashed line with square points, both from zero. Opens on: Lines in the switch.
- `by-category`: the money out of each period as one bar from zero, split into the largest category and everything else, with the total above the bar. Opens on: By category in the switch.
- `group-menu`: a menu below the group button with Month and Quarter. The chosen item has a check mark. Opens on: a click on the group button.
- `quarter`: one column for each quarter. The totals rise into place again. Opens on: Quarter in the group menu.
- `one-series`: the totals, the chart and the tooltip show only the money in. Overview shows only the bars up, Lines shows only the solid line, and By category shows one bar of the money in for each period. Opens on: Money in in the direction popover of `analytics/report-controls`.
- `loading`: the net total and the chart are pulsing blocks. Opens on: a new range, a new grouping or the first load.
- `empty`: the totals are €0, and the chart area has one line of text and a way to the last 12 months. The source shows a "No data" tooltip on a month without data, and no empty block. Opens on: a range without money in or out.

## Transitions

- `overview` to `line` or `by-category`, and back to `overview`. Trigger: a click in the switch. Moves: the new chart fades in (opacity). 300 ms, ease-out. measured. On the overview and the line views, each point grows from nothing (scale) in 160 ms, ease-out, with a delay of about 153 ms more for each point. measured.
- `overview` to `hover`. Trigger: the pointer on a period. Moves: nothing. The ground and the tooltip show at once. measured.
- `overview` to `group-menu`. Trigger: a click on the group button. Moves: the menu fades in and grows (opacity and scale). 150 ms, cubic-bezier(0.4, 0, 0.2, 1). Measured duration and easing. The start scale of 0.96 is estimated.
- `group-menu` to `quarter`. Trigger: Quarter. Moves: while the new values load, a block pulses (opacity), 1000 ms, ease. measured. Then the totals rise into place (opacity and position), 200 ms, ease-out. measured. At the same time the new chart fades in (opacity), 300 ms, ease-out, and on the overview its points grow from nothing (scale) in 160 ms, ease-out, about 153 ms apart, as for a new view. estimated.
- A change of width. Trigger: the window or the column gets wider or narrower. Moves: nothing. The chart draws again at the new width at once. The designer chose it. estimated.

## Hard cases

- Every view, loading and empty keep the same chart height, so the page below the chart does not jump.
- Negative net: the net line goes below the zero line, and the total has a minus sign.
- One period far larger than the others: the value axis keeps 3 grid lines, with the zero line in the middle, so the small periods stay flat. The tooltip gives their values.
- Many periods: a long range by month gives many thin bars. Offer Quarter for a range of more than 12 months.
- Group by quarter: the quarters hold the same money of the range as the months, so the totals do not change. A quarter that the range cuts names its part, such as "Q3 from 17 Aug". The scale grows to the largest quarter.
- Narrow screen: at 390 px the totals wrap, the group button and the switch stand on 2 lines, and the chart takes the full width.
- Touch screen: a tap on a period shows its tooltip. The bars and the points are not the targets. The whole period is.
- Colour: the source marks the series by colour. The sketch uses a filled bar and a lighter bar, a solid line and a dashed line, and round and square points, and names each in the key.

## Variations

### `level-line` — One level with a reference level
File: sketch-level-line.html

Scenario: a person follows one level, such as active users, a balance or a price, and needs to see when it reaches a limit. This sentence is for the owner to confirm.

#### States

- `level-line`: one line of the level at the end of each of 14 months. The line has no point at each month, so many months fit. A wash fills the area below the actual line. The line ends at today with a filled point. After today, the line is dashed with no wash, and its last point is open and has its value above it, with "~". The scale does not start at zero, so the lowest grid line has its value. A dotted line is the reference level, with its name and its value on the line. 3 numbers stand above the chart: the level of today (largest), and what joined and what left in the month so far. A key names the solid line "Actual" and the dashed line "Projected". This view has no group button and no switch. Opens on: the address of the page.
- `level-line-hover`: a month has a ground and the tooltip with its name and its level. A projected month has the note "proj." and "~" before its value. Opens on: the pointer on a period.

#### Transitions

- The chart fades in (opacity), 300 ms, ease-out, as the base views do. estimated, because no source shows this view.
- `level-line` to `level-line-hover`. Trigger: the pointer on a period. Moves: nothing. The ground and the tooltip show at once.

#### Hard Cases

- Many periods: up to 24 months fit at 390 px. Below 44 px for each month, only the first month and today keep a label, and the first label has its year. For more than 24 months, show quarters.
- A level below the reference level, when the reference is a minimum: the line crosses the dotted line, and the total above the chart says so in words.
- No projected month: the line is solid to its end, and the key has only "Actual".
- Colour: the projected part differs by its dashed line, its open point and the "~", not by a colour.

#### Notes

- This variation was the template `chart/line-over-time`. The owner asked to move it to the analytics patterns, so it is now a variation of this chart, and the template is removed. The chart rules of a line over time still apply.
- The sample is the active users of a product, not money, to show that the chart serves each level.
- The months and the values are sample content.

### `projected-line` — Net line with projected months
File: sketch-projected-line.html

Scenario: a person plans the next 3 months, and needs to see where the net cash flow goes after today. This sentence is for the owner to confirm.

#### States

- `projected-line`: the net cash flow of each month as one line, with zero in the middle of the scale. The line is solid to the month of today, and that month has the note "to date". After it, the line is dashed, each point has a dashed outline, and each month has the note "proj.". The value of the last projected month stands above its point, with "~" before it. 2 totals stand above the chart: the net of the months to today, and the projected net with "~". A key names the solid line "Actual" and the dashed line "Projected". This view has no group button and no switch. Opens on: the address of the page.
- `projected-line-hover`: a projected month has a ground and the tooltip. Its first row has the note "proj.", and each value has "~". Opens on: the pointer on a period.

#### Transitions

- The chart fades in (opacity), 300 ms, ease-out, and its points grow from nothing (scale) in 160 ms, ease-out, about 153 ms apart. These are the values of the base views. estimated, because no source shows this view.
- `projected-line` to `projected-line-hover`. Trigger: the pointer on a period. Moves: nothing. The ground and the tooltip show at once.

#### Hard Cases

- No projected month: the line is solid to its end, and the key has only "Actual".
- A projected value outside the scale: the scale grows to the largest value, actual or projected, so no point leaves the chart.
- Narrow screen: at 390 px the 2 totals wrap, and each month keeps its name and its note on 2 lines.
- Colour: the projected part differs by its dashed line, its dashed points, the note "proj." and the "~", not by a colour.

#### Notes

- The projected part is drawn as the chart rules say: a dashed line that starts at the point of today. The variation `level-line` draws it the same way.
- Say how the product makes the projection next to the chart. The sketch does not draw that text.
- The months and the amounts are sample content.

### `summary-lines` — Lines with a summary of each series
File: sketch-summary-lines.html

Scenario: a person who watches a service compares 4 response times over the last half hour, and looks closer at one of them.

Captured: 2026-12-31

#### States

- `summary-lines`: a card with the title "Response time" at the left and the period, "Last 30 minutes", as text at its right. A row of 4 summaries stands above the chart, with no lines between them. Each summary is a button with the name of one series, such as "P99", and its latest value with the unit, such as "204 ms". The chart has one line for each series. Each line is thin and has no fill below it. The 4 lines differ in the tone of the ink: full ink for P99, then 78%, 62% and 50% for P95, P75 and P50. The name of the series stands at the right end of its line. The value axis is in "ms" and gives 0, 100, 200 and 300. One axis line is at zero, and 3 pale grid lines mark 100, 200 and 300. A time stands below the axis at every second minute or less, from 13:06 to 13:34, and the name of the axis, "Time (UTC)", is below the times. Opens on: the address of the page.
- `summary-lines-tooltip`: a vertical line marks one minute, and a small dot marks each series at that minute. A dark hint next to the line says "Today 13:13" and the value of each series in "ms", with P99 first. Opens on: the pointer on the chart, or the left or the right arrow key when the chart has the keyboard focus.
- `summary-lines-series-selected`: the summary of P95 has a pale ground. The text of the other summaries gets lighter and the other lines fade. The line of P95 gets full ink and a little more weight, and its name stays dark. A second press on the summary shows each line again. Opens on: a press on a summary.
- `summary-lines-empty`: each summary shows a dash and takes no press. The head gives the period as "13:06 to 13:34". A pale block in the place of the chart says "No response times from 13:06 to 13:34" and "The service sent no values in this period.", with a "Show last 30 minutes" button. Opens on: a period with no values.
- `summary-lines-error`: each summary shows a dash, and the summary of P95 keeps its pale ground. The pale block says only "Could not load", above a soft Try again button. The selection of P95 is kept. Opens on: a failed load.
- `summary-lines-loading`: each summary shows its name and a grey bar in the place of its value. A pulsing block in the place of the chart holds its shape, with an axis line and a pale band, and gives the status "Loading response times". No control takes a press. Opens on: the first load or a new period.
- `summary-lines-narrow`: the block in a column of 390 px. The summaries stand in 2 rows of 2. The chart is 230 px high, and a time stands below each fourth minute or less. The hint stands in its own row below the chart, so it covers no line and the chart does not move. Opens on: a narrow column.
- `summary-lines-focus`: the first summary, P99, shows the focus outline. No other control shows an outline. The chart is the next Tab stop, after the 4 summaries. Opens on: the Tab key.
- `summary-lines-missing-period`: 2 pale vertical lines mark 2 minutes, with the words "No values" above them and no fill between them. Each line stops before the first vertical line and starts again after the second one. The hint gives no values for those minutes. Opens on: a period in which the service sent no values.
- `summary-lines-long-values`: large values with thousands separators, such as "12,480 ms", and the value axis in ms with marks 0, 4,000, 8,000 and 12,000. The summaries wrap, and the plot grows taller as the column gets wider at a laptop width. Opens on: a slow service with large response times.

#### Transitions

Each duration is estimated.

- `summary-lines` to `summary-lines-series-selected`. Trigger: a press on a summary. Moves: the other lines fade to 18% (opacity), the text of the other summaries gets lighter (colour, still easy to read), and the names at the ends of the other lines get lighter (fill, still easy to read). 200 ms, ease. estimated. A second press brings them back in the same time.
- `summary-lines` to `summary-lines-tooltip`. Trigger: the pointer on the chart or an arrow key. Moves: nothing. The line, the dots and the hint show at once, and they follow the pointer from minute to minute. estimated.
- `summary-lines-tooltip` to `summary-lines`. Trigger: the pointer leaves the chart, the focus leaves the chart, a tap outside the chart, or Escape. The hint hides at once.
- `summary-lines-loading`: the grey bars and the chart block pulse (opacity) over 1000 ms, ease-in-out. estimated.
- `summary-lines-error` to `summary-lines-loading`. Trigger: Try again. Moves: the loading block pulses. The sketch holds the load for 1200 ms. Then the chart shows with the selection, and the focus goes to the first summary.
- `summary-lines-empty` to `summary-lines-loading`. Trigger: Show last 30 minutes. Moves: the same load.
- With reduced motion, the lines and the summaries change at once, and the loading bars do not pulse.

#### Hard Cases

- Close lines: the names at the right end keep 18 px between them, so the name of one line is never on the name of another line.
- More than 4 series: the names at the line ends touch, and the summaries need a third row on a phone. Show at most 4 series, or use small charts side by side.
- Missing period: the pointer or an arrow key on a minute of the band shows no hint. A screen reader says the time and "no values".
- Selected series with a hint: the hint has each value, and the value of the selected series is bold. Only the selected line has a dot.
- Hint near the right edge: the hint goes to the left of the line.
- Keyboard: the chart is one Tab stop. The left and the right arrow keys move one minute, Home and End go to the first minute and the last minute, and Escape hides the hint.
- Touch screen: a tap on the chart shows the hint of that minute. A tap outside the chart hides it. A vertical swipe scrolls the page.
- No colour: each line has one ink in its own tone, and the names at the line ends tell the series apart. The lines never cross in the sample, so their order from top to bottom is also the order of the names. The lightest tone is half ink, so a line keeps a contrast of 3 to 1 against the page. If the lines cross, give each one a second sign, such as a round mark at its end.
- Failed load: the selection stays, and the block says only "Could not load" with Try again.
- Narrow column: the hint takes its own row below the plot, so it covers no line and the plot does not move.
- Large values: the value axis keeps 3 marks above zero, and the numbers use thousands separators.

#### Notes

- Use this variation when the series have one unit and one scale. For 2 units, draw 2 charts.
- The name at the end of each line replaces the key. A summary also names its series, so the reader finds a line from its number.
- The chart has 3 pale grid lines, at 100, 200 and 300. A fill below a line is not used, because 4 fills lie on each other and make the bottom of the chart dark.
- The hover point is a small dot. A square point looks like a control.
- The series, the values and the times are sample content.

## Notes

- The owner asked for a more general chart. So the pattern has the name of its job, a chart over time, and the cash flow report is its sample. The table of parts says what a product can change.
- Money in above the zero line and money out below it, with the net as a line, answers "did this month earn or burn money" at one look.
- The chart draws at the real width of its column, so the points and the labels keep their shape at every width.
- The switch names the views in words. The source shows a switch with icons only.
- The source draws the category view with 5 categories in each bar. A sketch bar has at most 2 parts, so the sketch shows the largest category and everything else.
- Left out, because only the source has them: the colours of the series and the button that opens the chart full screen.
