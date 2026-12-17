# Audit log

Captured: 2026-12-01, recorded by an agent
Best for: a business product where an admin checks who did what and when, for a review or after a problem. A strip of days shows when the account was busy, and the list below gives each action as a sentence.
Platforms: all
Row opens: on the record's own page. A row about a record opens that record. The designer chose it, because the capture did not press a row.
Patterns: none
Related: this log is a permanent record, and no row can be cleared. `settings/settings` is the settings page that holds this page. `analytics/report-controls` is a row of filters with more parts. `data/date-range-picker` has the same strip of days in its variation day-strip.

## States

- `log`: the company log, scope controls, and the full day strip above the action list. Opens on: the settings link.
- `personal`: the strip and list show your actions. Opens on: "Personal".
- `day-chosen`: a thin frame marks one day. The chip names it, and the list shows its actions. Opens on: a day with actions.
- `empty-day`: a centred block names the empty day and explains why it has no actions. Buttons open the nearest days with actions. Opens on: a day without actions.
- `range-chosen`: one thin frame surrounds the range. The chip names its ends, and the list shows its actions. Opens on: mouse drag, touch hold and drag, Shift with a click, or Shift with an arrow key.
- `empty`: no actions match the filters. The result explains this and offers "Clear filters". Opens on: "All filters".

## Transitions

Each selection changes at once, with no animation. These values are estimated.
A mouse press marks a day. Dragging extends the frame. Release updates the list.
On touch screens, a finger drag scrolls the strip sideways. Hold a day for 400 ms, then drag to select a range.
A tap selects one day.
Enter or Space chooses the focused day. Shift with an arrow key extends the range.
The chip returns to all days. Its position stays above the strip in every state.
An empty-day button opens the nearest earlier or later day with actions.
The scope switch changes the counts and list. "Clear filters" restores the company or personal log.

## Hard cases

- The strip includes every day from the first record to today in UTC, including days without actions.
- Each day is at least 44 px wide, including on a phone. Every day keeps its date label.
- A hollow dot marks a day without actions. Bar height shows the action count.
- The strip scrolls sideways with a visible scrollbar. With no selection, it starts at the newest end. A state address brings its selected days into view. The page does not scroll sideways.
- Month names stay at the left edge while their days scroll.
- Home and End focus the first and last days. Left and Right move one day and bring it into view.
- A reverse drag orders the range from earlier to later. A drag near an edge scrolls the strip.
- Releasing outside the strip keeps the last chosen day.
- With no earlier or later action, the empty block shows only the available next step.
- A range without actions uses the same reason and nearest-day controls as an empty day.
- Long action text wraps. The time stays beside its row.

## Implementation

`sketch.dayStrip` in `assets/sketch.js` owns the strip controls and selection.
The `.sketch-day-strip` rules in `assets/sketch.css` own its layout.
The page's `counts_for_scope` supplies counts from its rows. `show_log` filters the rows and builds the empty result.
The page keeps the existing scope switch and filter state. Only the strip and empty-day result follow variant A.
No range menu or earlier/later range buttons remain.

The sample rows use offsets from today in UTC. The page groups them by their computed month.
See `date_at` and the row-group setup in `sketch.html`.
