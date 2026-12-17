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

## Notes

- The owner asked for a more general chart. So the pattern has the name of its job, a chart over time, and the cash flow report is its sample. The table of parts says what a product can change.
- Money in above the zero line and money out below it, with the net as a line, answers "did this month earn or burn money" at one look.
- The chart draws at the real width of its column, so the points and the labels keep their shape at every width.
- The switch names the views in words. The source shows a switch with icons only.
- The source draws the category view with 5 categories in each bar. A sketch bar has at most 2 parts, so the sketch shows the largest category and everything else.
- Left out, because only the source has them: the colours of the series and the button that opens the chart full screen.
