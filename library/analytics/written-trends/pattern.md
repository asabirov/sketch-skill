# Written trends

Source: Mercury public demo, https://demo.mercury.com/insights/overview, the Trends column of the Insights page.
Captured: 2026-11-25, recorded by an agent
Best for: a report page that says its 3 most useful facts in plain sentences, next to the chart, for a reader who does not read charts.
Row opens: no rows.
Related: `analytics/cashflow-chart` shows the same data as a chart. `analytics/filter-bar` sets the range that the trends describe.

## Scenarios

- Get the main facts of a range without reading a chart.
- Know how long the cash lasts at the current burn.
- Go from a fact to the data behind it, such as all the payroll payments.
- Tell the product which trends help.
- Copy a fact into a message or a report.

## States

- `trends`: the heading Trends and the range. 3 trends, each with a short heading and 1 or 2 sentences with the numbers. A word that names a filter, such as Payroll, is a dotted link. Each trend has Helpful, Not helpful and Copy. A note below says that a program writes the trends and can make mistakes. Opens on: the address of the page.
- `feedback-given`: the chosen button has a ground, and a short line thanks the reader. Opens on: Helpful or Not helpful.
- `filter-link`: the range line names the new filter, and a toast confirms it. Opens on: a link in a trend.
- `loading`: pulsing lines in place of the trends. The note stays. Opens on: a new range or the first load.
- `empty`: one line that says there are no trends, and why. Opens on: a range without money in or out.
- `error`: one line that says the trends did not load and that the chart still shows the numbers, and Try again. Try again shows `loading`, then the trends. Opens on: the trends fail to load.

## Transitions

- `loading` to `trends`. Trigger: the trends arrive. Moves: each trend fades and rises 6 px (opacity and position). 200 ms, ease-out. The source page uses this duration and easing for its totals, measured. Its use for the trends and the 6 px rise are estimated.
- `loading`. Moves: the lines pulse (opacity), 1000 ms, ease. measured.
- `trends` to `feedback-given`. Trigger: Helpful or Not helpful. Moves: nothing. The ground and the line show at once. estimated.

## Hard cases

- A long trend: keep each trend at 2 sentences. Cut the rest, and do not add a "Read more".
- Fewer than 3 facts worth saying: show only those. Do not fill the column with weak trends.
- A number that the chart does not show: link it to the data that proves it, or leave it out.
- Narrow screen: at 390 px the column takes the full width below the chart, and the buttons stay in one row.
- Negative values use a real minus sign, and money has its currency.

## Notes

- The note about mistakes stays visible in every state that shows trends, not in a tooltip.
- The links in the text are real filters. A reader checks a claim in one click.
- The sketch uses a check mark and a cross for Helpful and Not helpful, because the kit has no thumb icons. The labels say the meaning.
- Left out, because only the source has them: the name of the source's writing program.
