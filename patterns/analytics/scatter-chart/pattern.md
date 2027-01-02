# Scatter chart

Captured: 2026-12-31
Best for: a small block of a dashboard or a report that compares 2 numbers of each item, such as return against risk, in a few named sets.
Platforms: all
Row opens: no rows.
Patterns: none
Related: `analytics/time-chart` shows one value over the periods of a range. `analytics/dashboard-grid` holds blocks such as this one. `analytics/summary-card` is a block with one number and no chart.

## States

- `chart`: a label, "Portfolio", and the main number, "7%", with its change in a pale badge. A period select is at the top right. It has no frame at rest, only its words and an arrow, which ends on the right edge of the chart, and it takes a pale ground on hover. Below them, 10 small dots. The place of a dot from left to right is its risk score, and its height is its return. The chart has one line, at zero. The values of the return stand at the left, and the values of the risk score stand below the line. Each axis has its name in words: "Return" above the left values, and "Risk score" below the right end. 3 sets differ in their mark: a full dot, an open dot, and an open dot with a point in it. A key below the chart names each mark and gives the return of its set, such as "Stocks 8%". Opens on: the address of the page.
- `empty`: the main number is a dash. A pale block in the place of the chart says "No data yet" and "Add a transaction to fill this chart." The axis name, the key and the dots are gone. The period select stays. Opens on: a period with no item.
- `narrow`: the block in a column of 390 px. The chart draws again at the width of the column, so the dots keep their size and the text keeps its size. The period select stays at the right of the main number. Opens on: a narrow column.

## Transitions

The sketch has no transition, and `transitions.json` is empty.

- `chart` with a hint. Trigger: the pointer on a dot, or the keyboard focus on a dot. Moves: nothing. A ring shows around the dot, and a dark hint with the set and the 2 numbers shows at once. estimated.
- The hint hides at once when the pointer leaves the dot, when the focus leaves the dot, or on Escape. Escape also hides the hint when the focus is on the page body. After Escape, a dot with the keyboard focus keeps its ring. estimated.
- A new period. Trigger: a choice in the period select. Moves: nothing in the sketch. It names the period in a toast.
- A change of width. Trigger: the column gets wider or narrower. Moves: nothing. The chart draws again at the new width at once. estimated.

## Hard cases

- No colour: the sets differ in the mark, and the key names each mark. Use at most 3 sets. A fourth mark of one ink is hard to tell from the others at this size.
- Dots that touch: 2 items with almost the same 2 numbers touch or cover each other. The open marks have a ground of the page, so a covered dot still shows its edge. The hint gives the exact numbers of the dot under the pointer.
- Hint near the top: the hint is above its dot. When the room above the dot is less than the hint, it is below the dot. Its left edge stays inside the block.
- One item far from the others: the scale goes to the largest value, so the other dots move to one corner. Say the range of each axis in its values.
- Negative values: the zero line moves up, and the values below it have a minus sign. The sketch has no negative value.
- Touch screen: a tap on a dot shows its hint. A dot is smaller than a touch target, so the area that takes the tap is larger than the dot.
- Keyboard: each dot is one Tab stop, in the order of the key. A screen reader gets each dot with its set and its 2 numbers, and a table of the same data is in the page for it.
- Empty: the block keeps the height of the chart, so the page below it does not jump.
- Reduced motion: no change, because nothing moves.

## Notes

- Each item is a small dot of one size. One size keeps the block easy to read.
- The axis names are words next to the values, not a turned text at the side.
- The block has only one line, at zero. It has no grid, because the hint gives the exact numbers.
- The header is the header of each block of the dashboard: a label, the main number with its change, and a period select.
- The period select is the kit quiet select (`sketch-input quiet`). It has no frame at rest, and the keyboard focus still shows the kit focus outline.
- A drawn dot has a radius of 5 px. The area that takes the pointer has a radius of 12 px. The ring of the chosen dot has a radius of 9.5 px.
- The sets, the numbers and the period are sample content.
