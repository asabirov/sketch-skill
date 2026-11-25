# Cash flow insights

Source: Mercury public demo, https://demo.mercury.com/insights/overview, the Insights page.
Captured: 2026-11-25, recorded by an agent
Best for: a person studies where the money of a business came from and went to over a period, compares the months, and reads the main changes in plain words.
Row opens: no rows. The rows of the 2 split tables are not links in the source.
Related: `analytics/balance-card` shows the total of today and a small chart of it. `analytics/home-cards` is the first page, and it links here.

## States

- `overview`: the title and Export. A bar with Saved views, Filters, the range button, the direction button, and Compare to at the right end. Below the bar, a range bar with the last 15 months and a frame with a handle at each end on the chosen range. The frame has its dates in a small filled label. Below it, the net cash flow (largest), the money in and the money out of the range. Then the chart area: a group button (Month) and a switch of 4 chart views above a chart. Money in is a bar up from the zero line, money out is a bar down, and the net cash flow is a line with points over the bars. At the left of the chart, 3 short written trends with a heading each, and a note that a program writes them. At the end, 2 panels split the money in and the money out. Opens on: the address of the page.
- `hover`: the column of one month gets a ground, and a dark tooltip gives the money in, the money out and the net of that month. Opens on: the pointer on a column of the chart.
- `line`: money in and money out as 2 lines from zero, without the net. Opens on: Lines in the switch.
- `by-category`: the money out of each month as a bar from zero, split into categories. Opens on: By category in the switch.
- `flow`: the sources of the money in on the left, one bar for all the money in at the middle, and the places where the money went on the right. Bands of the width of each amount join them. Opens on: Flow in the switch.
- `group-menu`: a menu below the group button with Month and Quarter. The chosen item has a check mark. Opens on: a click on the group button.
- `quarter`: the chart shows one column for each quarter, and the totals rise into place again. Opens on: Quarter in the group menu.
- `range-menu`: a popover below the range button with a choice of a set range or Custom, a From field and a To field, and the months of the year as buttons. The months of the range are filled, and the months after today are off. Opens on: a click on the range button.
- `range-changed`: the frame on the range bar covers the new months, its label and the range button give the new dates, and the page shows the new range. The source did not take the drag of the agent, so this state is drawn. Opens on: a drag of a handle of the frame, or the arrow keys on a handle.
- `direction-menu`: a popover below the direction button with 3 choices: all cash flow, money in and money out. Each of the last 2 has a short line of examples. Opens on: a click on the direction button.
- `money-in`: the totals show only the money in, and the chart shows only the bars up. The agent chose money in in the source, but did not record the result, so this state is drawn. Opens on: Money in in the direction popover.
- `split-category`: a split panel shows the categories in place of the sources. Each row has the name, the share of the total in words and as a bar, and the amount. The last row adds the rest. Opens on: Category in the switch of a split panel.
- `loading`: the totals, the chart and the trends are pulsing blocks. Opens on: a new range, a new grouping or the first load.
- `empty`: the totals are €0, the chart area has one line of text and a way to the last 12 months, and the trends say that there is nothing to write. The source shows a "No data" tooltip on a month without data, and no empty page. Opens on: a range without money in or out.

## Transitions

- `overview` to `line`, `by-category` or `flow`, and back to `overview`. Trigger: a click in the chart switch. Moves: the new chart fades in (opacity). 300 ms, ease-out. measured. On the overview and the line views, each point grows from nothing (scale) in 160 ms, ease-out, with a delay of about 153 ms more for each point. measured.
- `overview` to `hover`. Trigger: the pointer on a column. Moves: nothing was recorded. The ground and the tooltip show at once. measured.
- `overview` to `group-menu`. Trigger: a click on the group button. Moves: the menu fades in and grows (opacity and scale). 150 ms, cubic-bezier(0.4, 0, 0.2, 1). Measured duration and easing. The start scale of 0.96 is estimated.
- `group-menu` to `quarter`. Trigger: Quarter. Moves: the totals rise into place (an animation of opacity and position). 200 ms, ease-out. measured. While the new values load, blocks pulse (opacity), 1000 ms, ease. measured.
- `overview` to `range-menu`, and `overview` to `direction-menu`. Trigger: a click on the button. Moves: the chevron of the button turns 180° (transform). 200 ms, cubic-bezier(0.35, 0, 0.25, 1). measured. The popover shows at once. measured.
- `overview` to `range-changed`. Trigger: a drag of a handle, or the arrow keys. Moves: the frame follows the handle with no motion. The designer chose it. estimated.
- `direction-menu` to `money-in`. Trigger: a choice. Moves: the totals rise into place, as for `quarter`. estimated.
- `overview` to `split-category`. Trigger: a click in a split switch. Moves: nothing. The rows change at once. The designer chose it. estimated.

## Hard cases

- Empty: drawn as the `empty` state.
- Slow network: drawn as the `loading` state, with the pulse of the source.
- Error: not seen.
- Negative net: the net line goes below the zero line, and the total has a minus sign.
- A month far larger than the others: the value axis holds at most 3 grid lines, with the zero line in the middle, so the small months stay flat. The tooltip gives their values.
- Many sources: each split table shows the largest rows and one last row for the rest.
- Compare to: the source keeps it off for this range. The sketch says why next to the button.
- Narrow screen: at 390 px the source hides the range bar, Saved views stays, the totals wrap, the chart takes the full width, and the trends go below the chart. The split panels stand one below the other.
- Touch screen: not captured. The handles of the range bar have a target of 44 px in the sketch.

## Notes

- One range drives the whole page: the totals, the chart, the trends and the split tables. The range bar shows where the range sits in the last 15 months, so a person sees the context of a short range.
- The overview puts money in above the zero line and money out below it, with the net as a line. One look tells if a month earned or burned money.
- The written trends say the 3 most useful facts in sentences. They do not replace the chart. The note that a program writes them stays next to them.
- The split tables give each row its share of the total in words and as a bar, so a person can compare rows without reading the amounts.
- The source draws the category view with 5 categories in each bar. The sketch shows the largest category and everything else, because a sketch bar has at most 2 parts.
- The source marks the series by colour. The sketch uses a filled bar for money in, a thinned bar for money out, round points and square points, and names each in the key.
- The source shows a chart switch with icons only. The sketch names the views in words.
- Left out, because only the source has them: the bookmark of the page, the buttons that rate a trend and copy it, the settings button of the page, the names of the sources and the colours of the series.
