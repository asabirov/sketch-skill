# Date range picker

Captured: 2026-12-02, recorded by an agent from the records of `data/filter-bar`, `analytics/report-controls` and `settings/audit-log`. The agent read no new page.
Best for: a popover or a strip that sets a start date and an end date, in months or in days.
Platforms: all
Row opens: no rows.
Patterns: none
Related: `data/filter-bar` and `analytics/report-controls` open this picker from a button. `settings/audit-log` has the strip of days above its list. `analytics/range-brush` sets a range on a chart.

## Parts

A product builds its picker from these parts. Each variation below is one set of them.

| Part | Choices | What it is for |
| --- | --- | --- |
| Unit | Months or days | Months for a report by month. Days for a list or a log. |
| Blocks | 1 or 2 | A block is one year of months, or one month of days. Use 2 blocks when a range often goes from one block into the next. |
| Range select | A list of set ranges and "Custom" | The ranges that people ask for most, in one choice. A product gives its own list. |
| From and To fields | 2 text fields | They name the range in words, and they take a typed date. They also show which end the next click sets. |
| Place | A popover below a button, or a strip on the page | A popover for a control of a report. A strip when the days are also a small chart. |

## How a person sets the start and the end

The agent studied 4 common ways to set a range. The picker uses the first way, and it keeps the other 3 as shortcuts.

| Way | How it works | In this picker |
| --- | --- | --- |
| 2 clicks | The first click sets the start. The second click sets the end. | The main way in `one-year`, `two-years` and `days`. |
| Press and drag | A press on the first cell and a release on the last cell. | A shortcut in each variation. It is the main way in `day-strip`. |
| Set range | One choice from a list, such as "Last 7 days". | The Range select. |
| Typed dates | A person types the start and the end. | The From and To fields. |

3 marks say which end the next click sets, so no line of help is needed:

- The field of that end has a fill, and its label is dark.
- After the first click, the To field is empty and shows "End month" or "End day".
- The first cell and the last cell of the range are filled. The cells between them are one pale band. Before the second click, the cells from the start to the pointer show as a paler band.

## States

- `one-year-open`: a button with a calendar icon names the range, and its chevron points up. A popover below it has 4 parts. A Range select holds a set range, such as "This year", or "Custom". A From field and a To field have a dash between them. The From field has the fill. The year stands between 2 arrow buttons. The 12 months of the year are 12 square blocks in 3 columns. The first month and the last month of the range are filled, and the months between them are pale. The months after today are off. Opens on: a click on the button.
- `one-year-start-set`: one month is filled. The From field names it. The To field is empty, shows "End month" and has the fill. The select says "Custom". The button still names the last whole range. Opens on: a click on a month.
- `one-year-range-set`: the button names the 2 end months, the fields name the 2 months, and the From field has the fill again. The popover stays open. Opens on: a click on a second month, or a press on a first month and a drag to a last month.
- `two-years-open`: the same popover, wider, with 2 years side by side. The arrow for earlier years stands before the first year, and the arrow for later years stands after the second year. The range goes from the first year into the second year. Opens on: a click on the button.
- `two-years-start-set`: one month of the first year is filled, and the To field waits. The year of the start is the first of the 2 years, so the end has room after it. Opens on: a click on a month.
- `two-years-range-set`: the range goes from a month of the first year to a month of the second year. The button and the fields name the 2 months with their years. Opens on: a click on a second month, or a press and a drag.
- `days-open`: the same popover with days. From 600 px, 2 months stand side by side. Each month has a line of week days, from Monday to Sunday, and its days in 7 columns. A day has no frame, so the range is one band. The Range select has "Last 7 days", "Last 30 days", "This month", "Last month" and "Custom". The days after today are off. Opens on: a click on the button.
- `days-start-set`: one day is filled, the From field names it, and the To field is empty and shows "End day". Opens on: a click on a day.
- `days-range-set`: the range goes from a day of the first month to a day of the second month. The button and the fields name the 2 days. Opens on: a click on a second day, or a press and a drag.
- `day-strip-open`: every log day appears as a bar or hollow dot, with its date label. The strip starts at today. Opens on: the page loads or the all-days chip.
- `day-strip-day-set`: a thin frame marks one day. The chip names it, and the result gives its action count. Opens on: a day with actions.
- `day-strip-empty-day`: a hollow dot sits inside the frame. The result gives a reason and a next step. Opens on: a day without actions.
- `day-strip-range-set`: one thin frame surrounds the range. The chip names its ends and stays above the strip. Opens on: mouse drag, touch hold and drag, Shift with a click, or Shift with an arrow key.

The source of the strip shows one chosen day. The owner asked for a range in the strip, and for this model there: a click chooses one day at once, and a press and a drag choose a range.

## Transitions

- The closed button to `one-year-open`, `two-years-open` and `days-open`, and back. Trigger: a click on the button. Moves: the chevron of the button turns 180 degrees (transform). 200 ms, cubic-bezier(0.35, 0, 0.25, 1). measured, in the records of `data/filter-bar` and `analytics/report-controls`. No source shows the popover with days, so its value is estimated. The popover shows at once. measured.
- `open` to `start-set` to `range-set` of each popover. Trigger: a click on a cell. Moves: nothing. The cell fills at once, and the fill moves to the other field at once. 0 ms, none. estimated.
- In `start-set`. Trigger: the pointer or the focus on a later cell. Moves: the paler band from the start to that cell shows at once. 0 ms, none. estimated.
- In the 3 popovers. Trigger: a click on an arrow. Moves: the cells of the other year or month show at once. 0 ms, none. estimated. No source record has a click on this arrow.
- `day-strip-open` to `day-strip-range-set`. Trigger: a click on a day, a press and a drag over the days, or Shift with an arrow key. Moves: the frame follows the pointer. The result changes on release. 0 ms, none. estimated.
- `day-strip-range-set` to `day-strip-open`. Trigger: a click on the chip. Moves: the frame clears and the chip says "All days". The focus goes to the day that had it last. 0 ms, none. estimated.

## Hard cases

- A range of one month or one day: 2 clicks on the same cell.
- A second click before the start: that cell is the new start, and the To field still waits.
- A new range: with a whole range, the next click on a cell is a new start. The old end goes.
- Only the end must change: a click in the To field gives it the fill. The next click on a cell then sets only the end. A typed date in the field does the same.
- The popover closes after the first click: the fields show the last whole range again. The report never gets half a range.
- A drag to a cell before the first cell: the range goes from the earlier cell to the later cell.
- A range into a block that the popover does not show: an arrow shows the other block between the 2 clicks, and the start keeps its place. A drag stays in the shown cells.
- The pointer leaves the cells in a drag: the range keeps its last cell, and the release sets it.
- A month or a day after today: its button is off.
- A range that the popover does not show: the fields and the button still name the 2 ends.
- A typed date: a person types "Apr 2026" or "14 Sep 2026" into From or To. A text that names no cell of the data changes nothing, and the field shows its old value again. A typed start after the end clears the end.
- First block of the data: the arrow for earlier blocks is off and keeps its place.
- Day target: each day is at least 44 px wide and keeps its date label at every width.
- A new strip range: a mouse press or a 400 ms touch hold starts a new range. Shift with a click extends the range from its anchor.
- Keyboard in the popover: one cell takes the Tab key. The arrow keys move between the cells, also into a block that the popover does not show yet. Enter or Space is a click, so the first press sets the start and the second press sets the end.
- Keyboard in the strip: the left and right arrow keys move one day. Home and End go to the first day and the last day. Enter or Space is a click. Shift with an arrow key on an end of the range moves that end. On another day, it starts a new range at that day.
- Touch screen: 2 taps set the range. A drag over the cells also sets the range and does not scroll the popover. In the strip, a finger drag scrolls sideways. Hold a day for 400 ms, then drag to select a range. A tap selects one day.
- Narrow screen: the 2 years stand one above the other, and the popover scrolls inside the window. The days show one month, with the 2 arrows beside its name. The full strip scrolls sideways with a visible scrollbar. The page does not scroll sideways.
- Reduced motion: the chevron turns at once.

## Variations

- `one-year`: the 12 months of one year. Use it when most ranges are inside one year, such as a month or a quarter of a report. States: `one-year-open`, `one-year-start-set`, `one-year-range-set`. File: sketch.html.
- `two-years`: 2 years side by side. Use it when a range often goes across the end of a year, such as a tax period. States: `two-years-open`, `two-years-start-set`, `two-years-range-set`. File: sketch-two-years.html.
- `days`: the days of 2 months, or of one month on a phone. Use it when the range is a set of days, such as the dates of a list of orders. States: `days-open`, `days-start-set`, `days-range-set`. File: sketch-days.html.
- `day-strip`: one bar for each day. Use it when the range is a few days of the last weeks, and the person must see which days were busy. States: `day-strip-open`, `day-strip-day-set`, `day-strip-empty-day`, `day-strip-range-set`. File: sketch-day-strip.html.

The 4 scenario sentences are for the owner to confirm.

## Notes

- The owner could not set From and To in `two-years`, because each click chose one month and dropped the range. Now the first click sets the start and the second click sets the end, in each popover.
- The owner asked for a flexible picker. So one script draws months and days from the same parts, and the variation `days` is new. No source shows the popover with days. The agent drew it.
- The From and To fields say the range in words. A person who knows the dates types them and does not use the grid.
- The strip keeps its own model, which the owner asked for: a click chooses one day, and a drag chooses a range. The strip is a small chart, and a drag over a chart is the usual move, as in `analytics/range-brush`. `settings/audit-log` has the same model.
- The strip is a control and a small chart. A person sees the busy days before the choice of a range.
- One chip names the range of the strip and clears it. A range has one name and one way out. An earlier sketch also named the range in the line below the strip, and the owner marked it as a duplicate. The line now gives only the count.
- The slot contract of this part is the states `open`, `start-set` and `range-set` of a variation. In `day-strip`, the state `day-strip-open` is the strip with no range, because the strip has no popover.
- Each month is a square block with square corners, as the owner asked, and not a round kit chip. The source of `two-years` draws the range as one band with darker end months, and the sketch now does the same. The year arrows of `one-year` and the arrow for later years are drawn by the agent.
- The strip uses `sketch.dayStrip`, as does `settings/audit-log`. Each day has an accessible date and count.
- The popover sample day is 30 September 2026. The strip ends today in UTC. All counts are sample content.

## Day-strip implementation

`sketch.dayStrip` in `assets/sketch.js` owns selection, date labels, the chip, and scrolling.
The `.sketch-day-strip` rules in `assets/sketch.css` keep each day at least 44 px wide.
`sketch-day-strip.html` supplies daily counts and renders the result. Its sample ends today in UTC.

A strip state address brings its selected days into view. Month names stay visible while the days scroll.
See `show_address` in `sketch-day-strip.html` and the shared component's `position` function in `assets/sketch.js`.
