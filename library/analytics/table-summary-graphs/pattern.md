# Table summary graphs

Captured: 2026-12-01, recorded by an agent
Best for: a long table of money records, where a person first wants the totals of the rows on show, and sometimes wants to see them as charts without leaving the table.
Row opens: no rows. The table below the summary is `data/table-cell-edit`.
Related: `data/table-cell-edit` is the table below. `data/filter-bar` sets the rows that the totals count. `analytics/cashflow-chart` is a full chart of money in and money out. `analytics/summary-card` shows one total on an overview page. The template `chart/line-over-time` is a general line chart.

## States

- `summary`: one row between the filters and the table. It has 3 totals side by side, each with its label above its amount: the net change of this month, the money in and the money out. A round button with a chevron is at the right end, and its tooltip says "Show graphs". Opens on: the page of the table.
- `graphs-loading`: the row grows into an area. The net change stays at the top left. The money in and the money out go to the foot of the left column, each on one line with a short vertical mark before its label and its amount at the right end. A thin line moves along the top of the area while the data loads. The button stays at the same place. Opens on: a click on the button.
- `graphs`: the area shows 2 charts beside the totals. The first has no title. It is a step line of the net change through the month, with a pale area below the line, a line up from each date and one dot at the last value. A vertical line divides it from the second chart. The second is a bar chart of the money out, and a select with no outline above it sets the group of the bars. The button now closes the area, and its tooltip says "Hide graphs". Opens on: the data arrives.

## Transitions

- `summary` to `graphs-loading`. Trigger: a click on the button. Moves: the area grows from no height to its full height (height). 150 ms, ease. measured.
- In `graphs-loading`. Trigger: the area opens. Moves: the thin line slides from left to right, again and again (animation). 2000 ms each time, linear. measured.
- `graphs-loading` to `graphs`. Trigger: the data arrives. Moves: the charts fade in (animation of the opacity). 600 ms, ease. measured.
- `graphs` to `summary`. Trigger: a click on the button. Moves: the area goes back to no height (height). 150 ms, ease. estimated. The capture did not close the area.

## Hard cases

- A filter changes: the totals and the charts count only the rows that the table shows. The thin line shows again while the new data loads.
- No row in the period: the totals show zero, and the charts show a flat line and no bar.
- Slow data: the totals stay readable, and the area keeps its height, so the table does not jump when the charts arrive.
- One ink: a plus sign or a minus sign says the direction of an amount. Colour is not the only mark.
- Narrow screen: at 390 px the totals stay in a row, and the 2 charts stack below them. The capture has no narrow picture, so the agent drew this layout.
- Reduced motion: the area opens at once, the thin line does not move, and the charts show at once.

## Notes

- The closed row costs one line of the page and still gives 3 answers.
- The charts open in place. The person keeps the filters, the sort and the scroll position of the table.
- The charts use the filters of the table. Each search is also a chart.
- The select changes the group of the bars, such as by recipient, by category or by account. The line chart stays.
- What moves: the table below goes down when the area opens, because the area takes its space. The button, the net change and the filters stay in place.
- Local components: `sketch-tooltip` is the filled label of the button. `sketch-input quiet` is the select with no outline.
- Drawn by the agent: the numbers, the names of the bars and the 3 groups of the select. The capture did not open the select.
