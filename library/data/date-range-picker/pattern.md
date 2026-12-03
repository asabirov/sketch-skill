# Date range picker

Captured: 2026-12-02, recorded by an agent from the records of `data/filter-bar`, `analytics/report-controls` and `settings/audit-log`. The agent read no new page.
Best for: a popover or a strip that sets a start date and an end date.
Row opens: no rows.
Related: `data/filter-bar` and `analytics/report-controls` open this picker from a button. `settings/audit-log` has the strip of days above its list. `analytics/range-brush` sets a range on a chart.

## States

- `one-year-open`: a button with a calendar icon names the range, and its chevron points up. A popover below it has 4 parts. A Range select holds a set range, such as "This year", or "Custom". A From field and a To field have a dash between them. The year stands between 2 arrow buttons. The 12 months of the year are 12 square blocks in 3 columns. The months of the range are filled. The months after today are off. The popover has no line that says what a click does. Opens on: a click on the button.
- `one-year-range-set`: the button names the 2 end months, the select says "Custom", the fields name the 2 months, and only the months of the new range are filled. The popover stays open. Opens on: a press on a first month and a drag to a last month, or Shift with a click on a last month. A click on one month chooses that one month at once.
- `two-years-open`: the same popover, wider, with 2 years side by side. The arrow for earlier years stands before the first year, and the arrow for later years stands after the second year. The range goes from the first year into the second year. Opens on: a click on the button.
- `two-years-range-set`: the filled months go from a month of the first year to a month of the second year. The button and the fields name the 2 months with their years. Opens on: a press on a first month and a drag to a last month, or Shift with a click on a last month.
- `day-strip-open`: a strip on the page, with no popover. The strip has one thin bar for each day of the last 6 weeks, and a darker bar means more actions on that day. A line of dates below the strip names the first day of each 7 days. A line below the strip names the day below the pointer or the focus, with its count. Opens on: the page loads.
- `day-strip-range-set`: the days of the range are one pale band, and the first day and the last day have a frame. One filled chip above the strip names the range and has a cross. The line below the strip gives the count of the range. Opens on: a press on a first day and a drag to a last day, Shift with a click on a last day, or Shift with an arrow key. A click on one day chooses that one day at once, and the chip names the day.

The source of the strip shows one chosen day. The owner asked for a range, and for this model: a click chooses one day at once, and a press and a drag choose a range. The agent drew the same model for the months.

## Transitions

- The closed button to `one-year-open` and to `two-years-open`, and back. Trigger: a click on the button. Moves: the chevron of the button turns 180 degrees (transform). 200 ms, cubic-bezier(0.35, 0, 0.25, 1). measured, in the records of `data/filter-bar` and `analytics/report-controls`. The popover shows at once. measured.
- `one-year-open` to `one-year-range-set`, and `two-years-open` to `two-years-range-set`. Trigger: a click on a month, or a press and a drag over the months. Moves: nothing. The months fill at once, and they follow the pointer in a drag. 0 ms, none. estimated.
- In the 2 popovers. Trigger: a click on a year arrow. Moves: the months of the other year show at once. 0 ms, none. estimated. No source record has a click on this arrow.
- `day-strip-open` to `day-strip-range-set`. Trigger: a click on a day, a press and a drag over the days, or Shift with an arrow key. Moves: the band and the chip show at once and follow the pointer in a drag, and the list below changes at once. 0 ms, none. estimated.
- `day-strip-range-set` to `day-strip-open`. Trigger: a click on the chip. Moves: the band and the chip go at once. The focus goes to the day that had it last. 0 ms, none. estimated.

## Hard cases

- A range of one month or one day: a click sets the start and the end to the same cell. The next click chooses another cell and does not make the range longer.
- A drag to a cell before the first cell: the range goes from the earlier cell to the later cell. The source capture does not show this case.
- A range into a year that the popover does not show: a drag stays in the shown months. Shift with a click on a month of the other year sets the other end, and each field takes a typed month.
- The pointer leaves the cells in a drag: the range keeps its last cell, and the release sets it.
- A month after today: its button is off.
- A range that the popover does not show: the fields and the button still name the 2 months. In `one-year`, an arrow shows the other year.
- A typed month: a person types a month and a year into From or To. A text that names no month of the data changes nothing, and the field shows its old month again.
- First year of the data: the arrow for earlier years is off and keeps its place.
- Small target: a day of the strip is about 16 px wide, and 12 px on a phone. So the arrow keys move between the days, a drag sets a range, and one day takes the Tab key.
- Keyboard in the popover: Tab goes through the months. Enter or Space chooses one month. Shift with Enter or Space sets the other end of the range.
- Keyboard in the strip: the left and right arrow keys move one day. Home and End go to the first day and the last day. Enter or Space is a click. Shift with an arrow key on an end of the range moves that end. On another day, it starts a new range at that day.
- Touch screen: a drag along the strip sets the range, and a drag up or down scrolls the page. A drag over the months sets the range and does not scroll the popover.
- Narrow screen: the 2 years stand one above the other, and the popover scrolls inside the window. The strip shows the last 4 weeks.
- Reduced motion: the chevron turns at once.

## Variations

- `one-year`: the 12 months of one year. Use it when most ranges are inside one year, such as a month or a quarter of a report. States: `one-year-open`, `one-year-range-set`. File: sketch.html.
- `two-years`: 2 years side by side. Use it when a range often goes across the end of a year, such as a tax period. States: `two-years-open`, `two-years-range-set`. File: sketch-two-years.html.
- `day-strip`: one bar for each day. Use it when the range is a few days of the last weeks, and the person must see which days were busy. States: `day-strip-open`, `day-strip-range-set`. File: sketch-day-strip.html.

The 3 scenario sentences are for the owner to confirm.

## Notes

- One model sets the range in each variation: a click chooses one cell at once, and a press and a drag choose a range. So a person learns it one time, and no line of help is needed. `settings/audit-log` has the same model.
- The From and To fields say the range in words. A person who knows the months types them and does not use the grid.
- The strip is a control and a small chart. A person sees the busy days before the choice of a range.
- One chip names the range of the strip and clears it. A range has one name and one way out.
- The slot contract of this part is the states `open` and `range-set` of a variation. In `day-strip`, the state `day-strip-open` is the strip with no range, because the strip has no popover.
- Each month is a square block with square corners, as the owner asked, and not a round kit chip. The source of `two-years` draws the range as one band with darker end months, and the sketch fills each month of the range. The year arrows of `one-year` and the arrow for later years are drawn by the agent.
- The strip has no kit control. Its days are local buttons, as in `settings/audit-log`. The kit has no tooltip, so the line below the strip names the day.
- The sample day is 30 September 2026. The months, the days and the counts are sample content.
