# Issue 121 variants: the empty day and the day control of the activity log

The owner picks one variant. The patterns `settings/audit-log` and `data/date-range-picker#day-strip` do not change in this stage.
Each page uses only `assets/sketch.css` and `assets/sketch.js`. No value on a page is a design-system token.

## Criteria

These criteria come from the owner's words in the round and from the brief. They were written before the variants.

1. An empty day says why the list is empty, and it gives a next step. The next step is not a filled button.
2. The mark of the chosen day is not a filled block, and it does not change the figure of the day.
3. A day with no actions has its own form, chosen or not chosen.
4. The way back to all days has one place in each state.
5. The range menu sets the days that the day control shows.
6. The parts hold at 390 px and at 1280 px, and the page does not scroll sideways.

## Variants

The heights are for the last 14 days.

| Variant | Page | What differs | Day at 390 px | List starts at 390 px | When it is right | Cost |
| --- | --- | --- | --- | --- | --- | --- |
| A, bars | `bars.html` | The strip keeps its bars. A thin frame marks the chosen day or range. A day with no actions is a hollow dot. A chip beside the range menu names the choice and goes back to all days. The empty day is a centred block. | 26 px wide, 98 px high | 313 px | The person looks for the busy days of a period. It is the smallest change to the 2 patterns. | On a phone, a day is 26 px wide with 14 days and 12 px wide with 30 days. The arrow keys and the 2 nearest-day buttons help. |
| B, week strip | `week-strip.html` | Each day is a date with its week day and one dot for each action. A ring marks the chosen day, and a band joins the days of a range. "All" is the first choice of the strip. The empty day keeps the form of the list. | 44 px wide, 81 px high | 257 px | The person looks for a date, mostly on a phone. | On a phone, 14 days and 30 days scroll sideways inside the strip. A drag on a touch screen scrolls the strip, so a range needs Shift or the keyboard. More than 4 actions show as a figure. |
| C, calendar | `calendar.html` | The days are a calendar of weeks, with a short line for each day that has actions. A frame marks the chosen day. From 1000 px, the calendar is beside the list. "All days" is at the end of the heading of the list. The empty day is 2 lines and 2 links. | 51 px wide, 48 px high | 398 px | The person thinks in weeks, or the page is wide. | On a phone, the calendar puts the list 85 px lower than variant A. With 30 days, it is 240 px high. The tip of a day covers days in the row above it. |

## The same in each variant

- The range menu is the kit `select` with 3 ranges: the last 7, 14 and 30 days. It replaces the 2 arrows of the strip.
- An older range would come from a "Custom" range of `data/date-range-picker#days`. The pages do not draw it.
- A click on a day chooses it. A drag or Shift with a click chooses a range.
- The arrow keys move between the days. Enter chooses a day. Shift with an arrow key makes a range.
- An empty day says "No actions" and "Nobody in the company made a change on this day." Its next step is the nearest day with actions before it and the nearest day after it.
- The way back to all days is not in the empty day. It stays in its one place.
- The list has one group for each day.
- The pages leave out the scope switch, the filters and Export of the pattern, because this stage does not change them.

## States

| Address | What it shows |
| --- | --- |
| `#all` | No day is chosen. The list shows each day of the range. |
| `#day` | Mon 14 Dec is chosen. It has 2 actions. |
| `#empty-day` | Wed 9 Dec is chosen. It has no actions. Its nearest days with actions are Mon 7 Dec and Fri 11 Dec. |
| `#range` | Mon 7 Dec to Fri 11 Dec is chosen. Three of these days have no actions. |

Each address is a still frame, and each control works in it. The sample day is 16 December 2026.

## Kit parts

- The range menu is a `sketch-input` on a `select`. The lists are `sketch-list` with `sketch-disc` and `sketch-muted`.
- Variant A: the hollow dot is `sketch-dot hollow`, the chip is `sketch-chip soft`, the day tips are `sketch-tooltip`, and the 2 buttons are `sketch-button secondary`.
- Variant B: the dots are `sketch-dot`, and the 2 buttons are `sketch-button secondary`.
- Variant C: the 2 columns are `sketch-cols`, the day tips are `sketch-tooltip`, "All days" is a `sketch-button secondary`, and the 2 links are `sketch-link`.
- The kit has no day control. The bars, the date cells, the calendar cells and their marks are local rules with the prefix `log_`, as in the 2 patterns.

## Checks

A script ran these checks in the Playwright Chromium headless shell 153, in each of the 4 states.

- The page does not scroll sideways at 390, 600, 820, 1280, 1440 and 2560 px, with 7, 14 and 30 days.
- A click, Shift with a click, a drag, the arrow keys, the nearest-day buttons and the way back give the expected days and the expected address.
- The way back keeps its position in the states `#day`, `#empty-day` and `#range`.
- An axe scan finds no violation at 390 px and at 1280 px.
