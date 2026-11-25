# Range bar

Source: Mercury public demo, https://demo.mercury.com/insights/overview, the time bar below the filters.
Captured: 2026-11-25, recorded by an agent
Best for: a report page where a person picks a range of months and needs to see where that range sits in a longer time.
Row opens: no rows.
Related: `analytics/filter-bar` holds the range button that names the same range. `analytics/cashflow-chart` shows the data of the range.

## Scenarios

- See where the chosen range sits in the last 15 months.
- Make the range longer or shorter by a drag of one end.
- Move the whole range to earlier or later months by a drag of the frame.
- Move one end by one month with the keyboard.
- Check the dates of the range in the label, while the drag is still in progress.

## States

- `range`: a row of 15 month names, with a frame on the chosen range. A small filled label above the frame names its dates. Each end of the frame has a handle. The range button above names the same dates. Opens on: the address of the page.
- `end-moved`: one end is at a new month. The label and the range button give the new dates. Opens on: a drag of a handle, or an arrow key on a handle.
- `range-moved`: the whole frame is at earlier months, with the same length. Opens on: a drag of the frame.
- `handle-focus`: a handle has a focus ring. The Left and Right arrow keys move that end by one month. Opens on: the Tab key.
- `one-month`: the shortest range is one month. Near the right end, the label stands at the right of the frame. Opens on: a drag of a handle as far as the other handle.

## Transitions

- `range` to `end-moved`. Trigger: a drag of a handle. Moves: the frame follows the pointer with no motion of its own. When the pointer lets go, the frame snaps to the nearest whole month at once. estimated, because the source did not take the drag of the agent.
- `range` to `range-moved`. Trigger: a drag of the frame. Moves: the same as a handle. estimated.
- `handle-focus` to `end-moved`. Trigger: an arrow key. Moves: nothing. The frame changes at once. The designer chose it. estimated.

## Hard cases

- One month: a handle cannot pass the other handle, so the range is at least one month.
- The ends of the time: the frame stops at the first and the last month.
- Today in the last month: the label says "today" in place of the last date.
- Narrow screen: at 390 px the source hides the bar and keeps only the range button. The sketch keeps the bar and shows every third month name.
- Touch screen: each handle has a target of 44 px. The page does not scroll sideways during a drag.
- Keyboard: each handle is a slider with its value in words.

## Notes

- The bar answers "where is this range in time". The range button and its popover answer "which dates exactly". Keep both, and keep them in step.
- The label moves with the frame during the drag, so a person sees the dates before letting go.
- The snap to whole months keeps the data of the page at clean month ends.
- Left out, because only the source has them: the year marks above the months and the colour of the frame.
