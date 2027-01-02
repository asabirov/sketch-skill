# Day grid scroller

Captured: 2026-12-02, recorded by an agent
Best for: a daily count over many weeks, such as activity, contributions or sales, in a grid that is wider than the screen. The reader cares most about the newest days, and goes back in time by scrolling sideways.
Platforms: all
Row opens: nowhere. A click, Enter or Space on a day does nothing new. A hint with the date and the count of a day shows while the pointer is on the day, after a tap on the day, or while the day has keyboard focus. The cells open no page.
Patterns: none
Related: `data/table-pager` pages a long list, but this grid scrolls. `analytics/range-brush` sets a range of a chart with a drag. This grid has no range.

The grid opens scrolled to the newest end, at the right. Its own scrollbar under the grid always shows. A vertical mouse wheel scrolls the grid sideways.

## States

- `newest`: the title "Activity", the total of 52 weeks, such as "1,049 events in the last 52 weeks", the day grid, and the bar under the grid. The grid has 7 rows, Monday first, and one column for each week. Month names are above the first week of each month. The labels Mon, Wed, Fri and Sun stay at the left. The fill of a cell is the ink at one of 5 steps, from no fill with a dashed edge for 0 to full ink. The grid shows the newest week at the right edge. The thumb is at the right end of the track. Opens on: page load.
- `oldest`: the same grid, scrolled to the oldest week. The thumb is at the left end of the track. Opens on: a drag of the thumb to the left end, presses on the track, or a wheel up over the grid until the grid stops.
- `focused`: a day cell 21 weeks before the newest week has keyboard focus. The focus ring is a thick ink outline around the cell. The hint of the day shows. Opens on: Tab into the grid, then the arrow keys.
- `short`: a grid of 6 weeks that fits the box. No bar shows, and nothing scrolls. Opens on: a grid that is not wider than its box, such as a new account.
- `hover`: the `newest` state with the hint on the newest day, as if the pointer is on it, such as "Wed 2 Dec 2026: 1 event". The hint is ink with page-coloured text, above the day, and its arrow points at the middle of the day. Opens on: the pointer on a day, or a tap on a day.

## Transitions

The base sketch has no transition, so `sketch.html` has none. The only entry in `transitions.json` is the pulse of the loading grid in `fixed-weeks-loading`.

- Each scroll is at once: a drag, a press on the track, a wheel and a key.
- The thumb changes its fill at once on hover and during a drag.
- `newest` to `hover`. Trigger: the pointer goes on a day, or a tap on a day. Moves: nothing. The hint shows at once.
- `hover` to `hover`. Trigger: the pointer goes to another day, or a tap on another day. Moves: nothing. The hint goes to the new day at once.
- `hover` to `newest`. Trigger: the pointer leaves the day or the grid, a tap outside the days, Escape, or a scroll that takes the day out of view. Moves: nothing. The hint hides at once.
- `newest` to `focused`. Trigger: Tab into the grid, then an arrow key. Moves: nothing. The hint shows on the focused day at once, and goes with the focus to the next day.
- `focused` to `newest`. Trigger: focus leaves the grid, or Escape. Moves: nothing. The hint hides at once, and focus stays on the day after Escape.
- A click, Enter or Space on a day: no transition. Nothing changes.
- Reduced motion: nothing moves, so reduced motion changes nothing. The sketch has no smooth scroll.

## Behaviour

- Open at the newest end: the box scrolls to its right end when the state shows. While the box is at the right end, a change of width keeps it there. After the reader scrolls away from the end, a change of width keeps the place. The `open` function and the `ResizeObserver` in [sketch.html](sketch.html) set this behaviour.
- Drag: a drag of the thumb moves the grid. One pixel of thumb travel moves the grid by the scroll range divided by the free track. The pointer is captured, so the drag continues outside the track.
- Track press: a press on the track left of the thumb moves the grid one box width back. A press right of the thumb moves it one box width forward.
- Wheel: a wheel over the grid or over the bar scrolls the grid sideways while the grid has room in that direction. At an end, the page takes the wheel and scrolls. Ctrl + wheel stays a zoom. A wheel that is not cancelable stays with the page. A wheel in lines counts 16 px for each line. The `take_sideways_wheel` function in [sketch.html](sketch.html) sets this rule.
- The native scrollbar is hidden, because an overlay scrollbar can fade and leave nothing to grab. The track and the thumb take its place.
- Hint on hover: when a mouse or a pen is on a day, the hint shows the date and the count of the day. When the pointer goes to another day, the hint goes with it. When the pointer leaves the day or the grid, the hint hides. The pointer on a weekday label or a month name is not on a day.
- Hint on tap: a tap on a day shows the same hint. A tap on another day moves the hint to that day. A tap outside the days, Escape, or a scroll that takes the day out of view hides the hint. A swipe scrolls the grid and shows no hint. A touch that moves more than 10 px is not a tap.
- Hint on keyboard focus: while a day has keyboard focus, the same hint shows on that day. The arrow keys move the hint with the focus. The hint hides when focus leaves the grid, or on Escape. This keeps the hint reachable without a mouse. When the pointer moves on a day, the hint goes to that day. When the pointer leaves the day, the hint goes back to the focused day. A key that moves the focus takes the hint to the focused day. A scroll under a still pointer does not take the hint from the focused day.
- Click: a click, Enter or Space on a day does nothing new. A tap shows only the hint and opens no page. A press on a day does not take focus, and Space does not scroll the page. A day is an image with a name, not a button, because it has no action.
- The `show_tip`, `close_tip` and `place_tip` functions and the pointer, focus and key listeners in [sketch.html](sketch.html) set this behaviour.
- No legend: the hint gives the exact count of a day, so the grid needs no legend. The total above the grid names what the grid counts.
- Hint place: the hint is above its day. When the room above the day is less than the hint, it is below the day. The block and the top of the screen limit that room, so the hint is below a day on the top row or near the top of the screen. Its left edge stays between the left and the right edge of the block, and the arrow moves to stay on the middle of the day. The block is never wider than the screen, so the hint stays on the screen. A scroll of the grid or of the page keeps the hint on its day. When the middle of the day goes under the labels or past the right edge, the hint hides.
- Hint and assistive technology: the drawn hint is hidden from assistive technology. The accessible name of the focused day already gives the same date and count, so the text is not read twice.

## Hard cases

- Phone, 390 px: the grid shows about 7 weeks. The labels and the bar keep their places. The page does not scroll sideways.
- 768 px: the grid shows about 15 weeks.
- 1280 px and wider: the grid shows about 22 weeks in the 1080 px reading column. A grid of 52 weeks still overflows, so the bar shows.
- Hint at the right edge: on the newest day, the hint ends at the right edge of the block, and the arrow moves right to stay on the day.
- Hint at the left edge: on the oldest day, the hint starts at the left edge of the block and covers the labels. The arrow moves left to stay on the day.
- Hint on the top row: the hint is below the day, so it does not cover the month names or go out of the block.
- Touch screen with no hover: a tap on a day shows its date and its count in the hint. A swipe scrolls the grid.
- Short grid: a grid that fits its box shows no bar and no thumb. The `short` state shows it.
- Keyboard: the grid is one tab stop. The arrow keys move one day or one week, and Home and End go to the oldest and the newest day. The box scrolls so that the focused day stops one cell clear of the labels and of the right edge. On a short screen, the page also scrolls up or down, but only as far as the focused day and its hint need to stay on the screen. The bar is hidden from assistive technology, because the arrow keys already move through the weeks. The `focus_cell` and `reveal` functions in [sketch.html](sketch.html) set this behaviour.
- Reduced motion: no change, because nothing moves.
- Touch: a swipe scrolls the box as a native scroller. Each day is a target of at least 44 × 44 px. The days touch, and no day covers another. The bar is 44 px high, so a finger can take the thumb.
- Each cell has an accessible name with its date and its count, such as "Wed 2 Dec 2026, 1 event".

## Variations

### `fixed-weeks` — A grid that fits the block and shows more weeks on a wide screen
File: sketch-fixed-weeks.html

Scenario: a person looks at a small block of a dashboard to see which weekdays had the most spending in the recent weeks.

Captured: 2026-12-31

#### States

- `fixed-weeks`: the block is only the grid, with no title, total, period or key. The grid takes the full width of its container and has the accessible name "Daily spending by weekday over 12 weeks. The arrow keys move from day to day." The grid has 7 rows, Monday first, the weekday at the left of each row, and one column for each week, with the newest week at the right. A day is near to a square. A block up to 440 px wide shows 12 weeks. A wider block shows more weeks, with a day of about 24 to 28 px, up to 52 weeks. So a laptop shows about 43 weeks and a screen of 1600 px shows 52. Under the columns, a date label stands under each fourth week, counted from the newest week, such as "30 Nov", "2 Nov" and "5 Oct". The newest label ends at the right edge of the grid, and the other labels start at their column. No label stands on another label. The axis text is 12 px ink. The fill of a day is the ink at one of 4 steps, from a pale ground to full ink. Nothing scrolls. Opens on: the address of the page.
- `fixed-weeks-empty`: the grid stays, with pale days that have no amount and the weekday and date labels. A plate in the middle of the grid says "No spending yet" above an "Add transaction" button, both centred. Opens on: a period with no day that has an amount.
- `fixed-weeks-loading`: the same grid with pale days pulses, and has the status "Loading spending". Opens on: a new period or the first load.
- `fixed-weeks-error`: the same grid with pale days, and a plate in the middle says "Could not load" above a soft "Try again" button, both centred. Opens on: a load that fails.
- `fixed-weeks-tooltip`: the newest Sunday has the ring and the hint with the weekday, the date and the amount, such as "Sun 6 Dec: $41". A tap keeps them until a tap outside the grid. Opens on: the pointer, a tap or the arrow keys.
- `fixed-weeks-focus`: the grid has the keyboard focus. The newest day has the ring and the hint, and the grid outline is removed while a day has the ring. Escape hides the hint, removes the ring and shows the grid outline again, and keeps the focus on the grid. Opens on: the Tab key.
- `fixed-weeks-narrow`: the block in a column of 390 px at a wide viewport, with 12 weeks. Opens on: a narrow column.

#### Transitions

The sketch has no transition other than the loading pulse.

- `fixed-weeks` with a ring and a hint. Trigger: the pointer on a day, a tap on a day, or an arrow key on the focused grid. Moves: nothing. A ring of 2 px ink, with a gap of 2 px of the page colour between the ring and the day, shows at once on the day, and a dark hint shows with it. The ring is clear on the palest and on the darkest step. estimated.
- The ring and the hint hide at once when the pointer leaves the grid, when the focus leaves the grid, on Escape, or on a tap outside the grid. A tap on another day moves them to that day and keeps them. A resize that removes the shown day removes its ring and hint at once. A resize that keeps the focused day keeps the focus on the new grid and keeps its ring and hint. estimated.
- `fixed-weeks-error` to `fixed-weeks-loading`, and `fixed-weeks-empty` to `fixed-weeks-loading`. Trigger: Try again, or Add transaction. Moves: the plate goes, and the pale grid pulses over 1000 ms, ease-in-out, for 1200 ms. Then the grid shows and takes the focus. estimated.
- `fixed-weeks-loading` to `fixed-weeks`. Trigger: the load ends. Moves: the grid appears at once. The first focus is on the grid. estimated.

#### Hard Cases

- Width: the grid never scrolls sideways at 320, 390, 820, 1280 and 1600 px. The number of weeks follows the width of the block, so a resize can add or remove the oldest weeks.
- Touch screen: a day is smaller than a 44 px target: at 320 px the smallest day is about 18 px. A tap shows the ring and the hint of the day, and no day takes the keyboard focus. They stay until a tap outside the grid, so the reader can move from day to day. The accessible name of each day gives the same date and amount.
- Keyboard: the grid is one Tab stop. The first arrow key goes to the newest day, and each next arrow key moves one day or one week. The focused day has the ring.
- No colour: the 4 steps are tones of one ink.
- A day with no amount: it has the palest step, and its hint says $0. It has no dashed edge.
- Hint on the top row: the hint is below the day, so it does not cover the block above.
- Empty, loading and error: each state keeps the grid, so the block keeps its place and its size. The plate is never wider than the grid.
- Reduced motion: no change, because nothing moves.

#### Notes

- Use this variation when the range is short and the block is one of many on a page. Use the base states when the reader goes back through many weeks.
- The label column is 32 px, and the gap between 2 days is 4 px. A day takes the rest of the width in equal parts and keeps its square shape.
- The block has no title, total, period or key, because the hint gives the exact amount of a day and the grid has an accessible name. The dashboard or the page names the block.
- The amounts, the weeks and the dates are sample content.

## Notes

- The label column is 40 px. A cell is 44 to 48 px wide and 44 px high. The drawn square is 4 px inside the cell, so two squares have a gap of 8 px. A short grid does not stretch its cells to fill the box.
- The drawn bar is 10 px high in a hit area of 44 px.
- The hint text is 13 px, with 6 px by 10 px of padding and a 6 px arrow.
- Keep these parts when the look changes: the open at the newest end, the bar that always shows, the sticky labels, and the wheel rule that gives the page the wheel at an end.
- The dates and counts are sample content. The title "Activity" and the word "events" stand for the count of any product.
