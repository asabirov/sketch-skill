# Audit log

Captured: 2026-12-01, recorded by an agent
Best for: a business product where an admin checks who did what and when, for a review or after a problem. A strip of days shows when the account was busy, and the list below gives each action as a sentence.
Row opens: on the record's own page. A row about a record opens that record. The designer chose it, because the capture did not press a row.
Related: this log is a permanent record, and no row can be cleared. `settings/settings` is the settings page that holds this page. `communication/doom-scrolling-feed` is a line of events of one record. `analytics/report-controls` is a row of filters with more parts. `data/date-range-picker` has the same strip of days in its variation `day-strip`.

## States

- `log`: the title with a lighter "Export" button at its right. Below, one row: a switch of 2 separate choices for the log of the whole company and the person's own log, a thin rule, and an "All filters" chip with a filter icon. The chosen choice has a fill, a dark frame and dark words. The other choice has a thin outline and muted words. Then a strip with one thin bar for each day of 3 months. Each bar is a button for its day. The pointer or the keyboard focus on a day shows a wash on its column and a tooltip with the date and the number of actions. A round button at the left of the strip shows the 3 months before. After that, a round button at the right of the strip shows the 3 months after. Each month name starts below the first day of its month, and the first name has the year. A darker bar is a day with more actions, in 3 steps. A legend below the strip explains the bars. The far end says when the log was updated, with a dotted underline and a tooltip. Then the list, in groups by time: "Last week", then one group for each month. A group has a dot and its name, and its rows hang on a thin line below the dot. Each row has an icon in a round pale tile, one sentence that starts with the person, and the date at the far end. Some rows have a small pale status badge before the date. Opens on: the link of the settings.
- `personal`: the second choice is the chosen one. The strip and the list show only the actions of this person, and each sentence starts with "You". The capture did not press the switch, so the agent drew this state. Opens on: "Personal".
- `day-chosen`: the column of one day has a wash and a frame. A filled chip at the end of the row of chips names the day. The list has one group with the full date, and each row shows the time. A day with no actions shows one line and a link to all days. The source pictures show no such state, so the agent drew it. Opens on: a click on a day of the strip. The click chooses that one day at once. A click on the chip shows all days again.
- `range-chosen`: each day from the first day to the last day has a wash, and the 2 end days have a frame. The chip names the first day and the last day. The list shows only the actions of these days, in its groups, and each row shows the date. A range with no actions shows one line and a link to all days. The source pictures show no such state, so the agent drew it. Opens on: a press on a first day and a drag to a last day, Shift with a click on a last day, or Shift with an arrow key. A click on the chip shows all days again.
- `empty`: the "All filters" chip is filled and shows the number of filters. The strip has only light bars, and one line says that the chosen time has no actions. The source pictures show no such state, so the agent drew it. Opens on: filters that match nothing.

## Transitions

- `log` to `personal`, and back. Trigger: a click on the switch. Moves: the strip and the list change at once. 0 ms, none. estimated. The capture did not press the switch.
- `log` to `day-chosen`, and back. Trigger: a click on a day, or a click on the chip. Moves: the list changes at once. 0 ms, none. estimated.
- `log` or `day-chosen` to `range-chosen`. Trigger: a press on a first day and a drag to a last day, as in `data/date-range-picker` and `analytics/range-brush`. Shift with a click sets the other end, and Shift with an arrow key makes the range longer by one day. Moves: the wash of the days follows the pointer, with no duration. The chip and the list change at the release, at once. 0 ms, none. estimated.
- `range-chosen` to `log`. Trigger: a click on the chip. Moves: the list changes at once. 0 ms, none. estimated.
- `range-chosen` to `day-chosen`. Trigger: a click on a day. Moves: nothing. The click chooses that one day, at once. 0 ms, none. estimated.
- The strip moves in time. Trigger: a click on a round button of the strip. Moves: the days and the month names change at once, and the list stays. 0 ms, none. estimated. The capture did not press the button.

## Hard cases

- Quiet account: most bars are light, and the groups jump over months. The group headings still give the month and the year.
- Busy day: a day with hundreds of actions has the darkest bar. The list loads more rows when the person scrolls.
- Long sentence: the sentence wraps, and the date stays at the top right of the row.
- An action of a person who left: the row keeps the name of the person as text.
- Narrow screen: the strip shows one month, and a round button moves one month. The chip of the range comes into view in the row of chips. A drag stays in the shown month. For a range that ends in a later month: click the first day, move the strip, then use Shift with a click on the last day. A touch screen has no Shift key, so there a range stays in one month.
- Start of the log: the button for earlier days stays in its place and is off. Its tooltip says when the log starts.
- Newest days: the button for later days does not show, and its place stays empty. So the strip keeps its width when the button shows.
- Small target: a day is about 10 px wide, so the arrow keys also move between the days. One day takes the Tab key. Home and End go to the first day and the last day. Enter or Space on a day is a click on that day. Shift with an arrow key makes the range longer from its other end.
- A drag to a day before the first day: the range goes from the earlier day to the later day.
- The pointer leaves the strip in a drag: the range keeps its last day, and the release sets it.
- A chosen range that the strip does not show: the chip still names the range, and the list still shows it.

## Notes

- Each row is a full sentence with the person, the verb and the record, such as "Ines approved the order of Pine Street Cafe". It reads without a table head.
- The strip answers "when did something happen?" before the person reads one row. A long quiet time and one busy day are clear at once.
- The log of the whole company and the person's own log are one page with one switch. An admin checks their own actions in the same place.
- "Export" is always there. A log that a person cannot take out is of little use in a review.
- The row of chips stays one line and scrolls sideways on a narrow screen. So a new chip moves no part below it. Only the rows of the list change with a filter.
- The strip is a control, not only a chart. A range of days is a filter of the list, so the person goes from "a busy day" to its actions with one click, and from "a busy week" to its actions with one drag.
- One chip names the range and clears it. The strip has no second way to clear the range.
- Local components: `sketch-segmented light` is the switch of 2 separate choices, with the style text of the payments area. `sketch-disc` is the round wash below each row icon. `sketch-button soft` is the lighter "Export" button. `sketch-badge soft` is the pale status badge. `sketch-tooltip` is the tooltip of the update time, of a day and of each round button. The glyph `gear` is the wheel of a settings action, because the settings icon of the kit looks like a sun.
- Drawn by the agent: the panel of "All filters" is not drawn, because the capture did not open it. The chip goes to the `empty` state. The capture pressed no day and no round button, so the agent chose what a click on them does. The range of days follows the owner's decision for this library. The owner also chose the model: a click chooses one day at once, and a press and a drag choose a range. The source shows only the button for earlier days.
- Parts of the source that the sketch leaves out: the kinds of action of the source's own trade, and the second small mark on each row icon.
