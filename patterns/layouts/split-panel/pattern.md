# Split panel

Captured: 2026-12-04, recorded by an agent, from the app of `prototypes/communication/channels`. An agent split the frame of the channel view into this pattern.
Best for: a product where a person reads one main column and opens a panel beside it for one record, and a drag on the line between them sets the width of the panel.
Row opens: no rows. The panel opens and closes in place, and the main column keeps its scroll position.
Related: `communication/thread-panel` fills the panel slot of the channel view. `layouts/app-frame` is the frame of a whole product with sections.

## States

- `closed`: the main column alone, at the full width of the window. Opens on: the page loads, or the close button of the panel.
- `open`: the panel stands beside the main column, 400 px wide at the start, and the plain line between them is the resize line. The main column is narrower, and it keeps its scroll position. Below 1000 px the panel takes the place of the main column, and the main column is hidden. Opens on: a click that opens one record.
- `resized`: the panel is 520 px wide after a drag on the resize line, and the main column is narrower. The panel stays between 300 px and the width that leaves the main column 360 px. Opens on: a drag on the resize line, or an arrow key on the focused line.

## Transitions

- `closed` to `open`, and back. Trigger: a click that opens the record, or the close button of the panel. Moves: the panel shows or goes at once, and the main column gets narrower or wider at once. 0 ms, none. estimated. The app has no transition value for the panel.
- `open` to `resized`. Trigger: a drag on the resize line, or an arrow key on the focused line. Moves: the line follows the pointer or the key with no duration, and the 2 columns take the widths at once. No value. estimated.

## Hard cases

- Narrow screen: below 1000 px the panel takes the place of the main column, and the main column keeps its scroll position. The resize line is not on the page.
- The main column at its least width: the panel can grow until the main column keeps 360 px, and then the line stops.
- A long panel: the panel scrolls on its own, and the main column does not move.
- Keyboard: the resize line is a separator in the tab order. Arrow keys set the width by 16 px, and with Shift by 64 px. Home and End set the least and the greatest width.
- A record with no panel: the main column is alone, as in `closed`.

## Notes

- The line between the 2 columns is plain. On hover and in a drag it gets thicker, and the focus draws a dashed box around it.
- The panel is 400 px at the start, as in the app of `prototypes/communication/channels`.
- The main column and the panel each have a bar and a foot, and their content scrolls between them. The bar and the foot stay.
- The panel content of the channel view is `communication/thread-panel`. The sketch draws it as a plain box, because this pattern is the frame.
- The main column is one channel of `prototypes/communication/channels`. The sketch draws its messages and its message box, but no control acts, because the channel is not this pattern.
