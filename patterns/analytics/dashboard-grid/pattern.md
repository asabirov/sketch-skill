# Dashboard grid

Captured: 2026-11-25, recorded by an agent
Best for: a dashboard where each person adds, removes and reorders cards across screen widths.
Platforms: all
Row opens: no rows. Each card shows a title and the body of its kind. The title of a card is a link that opens the detail page of that card.
Patterns: analytics/summary-card; analytics/time-chart
Related: the template `data/list-card-grid` shows records that people find by picture. `notices/toast` shows the toast of a message.

## Scenarios

- Put frequently used cards first.
- Remove a card and add it again from the library.
- Keep one card order across screen widths.
- Arrange cards with a pointer or keyboard.

## States

- `grid`: Home shows cards and Customize. Each card has a title with an info button, the body of its kind and the updated time. The title is a link. Customize opens the single edit mode. The grid has four columns from 960 pixels. Drawn.
- `tablet`: The page narrows to 820 pixels and shows two columns. Cards keep their order. Drawn.
- `phone`: The page narrows to 390 pixels and shows one column. Cards keep their order. Drawn.
- `loading`: Each card has its title and pulsing lines. The bar shows Loaded, which ends the load and opens `grid`. Opens on: the first load. Drawn.
- `error`: One line says "Could not load", and a soft Try again button follows it at the same left edge. Try again opens `loading`. Opens on: a failed load. Drawn.
- `partial-error`: The Actions card failed, and each other card shows its data. The body of the Actions card says only "Could not load", with a soft Try again button at its left edge. Its title is plain text, and it has no updated time. Customize stays. Opens on: a failed load of one card. Drawn.
- `auto-edit`: The header shows + Card and Done. Each card has a light shadow. Its title line ends with 2 icon buttons: settings and remove. One dashed + Card box follows the last card. Opens on: Customize. Done ends edit mode. Drawn.
- `card-settings`: A popover with the card title opens next to the settings button of its card. The page is not dimmed. Every field label has one style: Size, Period and Region. The option label of the checkbox has regular text weight. The labels, the controls and the buttons start on one left edge, with 16 px between the groups. Size, Period and Region are selects with a pale fill, no outline and an arrow at the right edge. For a line card, it also shows a Compare with previous period checkbox. Apply is the first button, at the left, and Cancel follows it. Opens on: the settings button in edit mode. Drawn.
- `card-resized`: The first card spans the full row. Opens on: Large and Apply in card settings. Drawn.
- `card-filtered`: The first card shows the values of 4 weeks for the North region. A soft badge names each filter that is not the default. Opens on: a filter and Apply in card settings. Drawn.
- `card-removed`: The Progress card is gone, and the next cards took its place. No toast shows. Opens on: the remove button of a card. Drawn.
- `add-dialog`: Add cards shows grouped previews and round selection buttons. Apply is the first button, at the left, and Cancel follows it. Each preview shows the body of its card kind, the updated time and a More details link. The first 2 groups show at once. Opens on: + Card. Drawn.
- `add-loading`: The library is near the end of its loaded cards. Skeleton bars in 3 card frames hold the place of the next group. This state holds the load. Opens on: a scroll near the end of the library. Drawn.
- `card-added`: The added card has a filled circle with a check in the library. Further selection changes wait for Apply. Drawn.
- `auto-done`: Done ends edit mode and keeps the added card. No question appears on leave. Drawn.
- `detail`: A sample detail page has the title "Card details", a short line below it and a soft Home button below the line. The line and the Home button start on the left edge of the title. Home opens `grid`. Opens on: the title of a card. Drawn.

## Cards

- A card has one of four kinds. Its body shows that kind on the dashboard and in the library.
- A line card shows the total, the change in percent and the total of the previous period. Its chart has a line for the current period and a thin line for the previous period. A key names the two lines.
- A list card shows three rows, each with a name and a value.
- A breakdown card shows a bar for the share of the first part, and one row for each part.
- A card with no data shows a dashed box with "No data". Its title is not a link, and it has no More details link.
- An info button follows each card title. It shows one line about the card on hover, on focus and on a press; a press outside the button or Escape closes it. Its mark is 20 px, and its invisible target is 44 by 44 px.
- The updated time is the last line of each card.
- A card whose data did not load keeps its place and its size. Its body says only "Could not load" with a soft Try again button at its left edge, and its title is plain text with no updated time. Try again loads only that card. A screen reader announces the failure, and then the loaded card.
- On the dashboard, the title of a card is a link to its detail page. In edit mode, the title is plain text, and the settings button and the remove button are at the right end of the title line.

## Edit mode

- Customize opens the same edit mode from every dashboard state.
- The header shows + Card next to Done. + Card opens the library.
- Each card has a light shadow while editing. The settings button and the remove button are at the right end of its title line. The title line keeps its height, so a card has the same size in each mode.
- A card has no move buttons. A drag or the keyboard changes the order.
- With a mouse, drag any part of a card except its buttons.
- With touch or a pen, drag the title line of a card. The handle is the top of the card, down to 8 px below the title line. A swipe on the rest of the card scrolls the page.
- The first touch on the body of a card shows a toast: "Drag the title line to move a card."
- A drag starts after the pointer moves 6 px. A click or a tap does not move a card.
- When a drag starts, the card lifts: it gets a deeper shadow and grows to a scale of 1.02. The lift is the same for a mouse, touch and a pen. The lifted card follows the pointer. A dashed box with a wash has the size of the card and marks the place where the card lands. The other cards move away from that place.
- Release puts the card in the marked place and gives it the focus. Escape during a drag puts the card back. In each case, the card drops back to a scale of 1 and to its light shadow.
- The drag uses pointer events with a pointer capture, not the HTML drag API. One code path serves a mouse, touch and a pen.
- The title line has `touch-action: none`, and it also cancels each touch move. So a browser that does not apply `touch-action` to this touch does not scroll the page during a drag.
- Focus a card, then press Alt + Up to move it earlier or Alt + Down to move it later. Focus follows the moved card. The first card cannot move earlier and the last card cannot move later.
- The first time a card gets keyboard focus in edit mode, a toast shows the 2 key shortcuts. A pointer does not show this hint.
- One dashed + Card box follows the last card. The whole box opens the library, with one focus ring and a pointer cursor.
- Each removal, size change and move saves at once in the current view. Done only ends edit mode.
- The sketch simulates saving. A reload restores the sample layout. A product needs its own persistence.
- The remove button removes its card at once. It asks no question, and it shows no Undo and no toast. Add cards puts a removed card back. A screen reader announces the removal.
- The settings button opens a kit popover next to it. The popover is not modal: the page is not dimmed, and the other cards stay in view. The popover title is the card title.
- The popover is at most 360 px wide and stays inside the window. On a phone, it leaves 8 px at each side.
- A second click on the settings button closes the popover. The settings button of another card moves the popover to that card.
- Size is a select with the 3 named options Small, Medium and Large, with no picture. Small spans one column, Medium spans two and Large spans four, limited by available columns.
- A line card (optional) has 3 filters in the popover: Period, Region and a Compare with previous period checkbox. The other card kinds show only the sizes.
- In card settings and in Add cards, Apply is the first button of the last row, at the left. Cancel follows it. Add cards stays a dialog.
- Apply saves the size and the filters at once and closes the popover. Cancel, Escape and a click outside the popover close it and discard them.
- A filter that is not the default shows as a soft badge above the card value.
- The 2 icon buttons appear on every card in edit mode. The original record also limited card settings to edit mode.
- Card fill and shadow follow the drawn outline. The rectangular card element has no background or shadow.
- No status line lies between the heading and the cards. The first row of cards starts one gap below the heading, in each mode.
- A move, a settings change, a library change, the shortcut hint and the touch hint show a toast at the bottom of the window for 4 s. The toast takes no room in the page, so no message moves the cards. A screen reader announces it.
- A toast stays while the pointer or the focus is in it.

## Card library

- + Card opens Add cards. The library uses 3 preview columns on a laptop, 2 on a tablet and 1 on a phone.
- Each preview has the same title, info button and body as its dashboard card.
- A round button shows a pale circle with a plus for an unselected card. It shows a filled circle with a check for a selected card. The circle has no outline.
- The round button is the kit `soft` icon button. Its circle is 32 px wide, and its target is 44 by 44 px. The part of the target outside the circle is invisible.
- The last line of a preview shows the updated time and a More details link.
- More details opens `detail` and closes the library. It discards pending selections, as Cancel does.
- The library has no search box.
- The library loads its cards in groups. The first 2 groups show at once.
- When the person scrolls to 160 px or less before the end, the next group loads. The same occurs when the keyboard focus moves there.
- During a load, skeleton bars in one frame for each card hold the place of the group. The loaded cards replace them. The cards above do not move.
- When the end is still near after a load, the next group loads at once.
- A selection stays through each load. A card of a group that is not loaded can be on the dashboard, and it shows as selected after its load.
- The sketch holds each load for 1000 ms. A product shows the cards when its data arrives.
- The preview area fills the available modal body and scrolls inside it. The heading and the footer remain visible.
- A click on a round button selects or clears its card and keeps the library open. Only Apply, Cancel, the close control and Escape close the library.
- When the library opens, focus goes to the first round button.
- Selection changes wait for Apply. Apply saves the selected cards at once and closes the library.
- Cancel, the close control and Escape discard pending library selections. They do not cancel dashboard changes.
- Library open and close take 0 ms, estimated.

## Transitions

- `auto-edit`: Reorder, resizing, removal and Apply move cards into place with the kit `layout` motion, 300 ms, cubic-bezier(0, 0, 0.2, 1), estimated.
- `phone`: A change in the column count moves cards into place with the kit `layout` motion, 300 ms, cubic-bezier(0, 0, 0.2, 1), estimated.
- `card-settings`: The popover opens with the kit `open` motion: opacity, 120 ms, cubic-bezier(0.23, 1, 0.32, 1), estimated. It closes in 0 ms, as each kit popover does.
- `loading`: Lines pulse with opacity over 1000 ms, ease, estimated.
- `add-loading`: The skeleton bars and their frames pulse with opacity over 1000 ms, ease, estimated.
- `partial-error`: Try again puts pulsing lines in the body of the card. The lines pulse with opacity over 1000 ms, ease-in-out, estimated. The sketch holds the load for 1200 ms. Then the card shows its data, its title link and its updated time. The other cards do not move.
- A toast shows and hides in 0 ms, estimated.
- During a drag, the card follows the pointer, and each card that gives its place moves with the kit `layout` motion. On release, the card settles with the kit `layout` motion, 300 ms, cubic-bezier(0, 0, 0.2, 1), estimated.
- The lift of a dragged card takes the time and the curve of the kit `push` motion: scale and shadow, 120 ms, cubic-bezier(0.23, 1, 0.32, 1), estimated. The drop after a release or Escape takes the same time and curve.
- With reduced motion, cards move at once, the popover opens at once, and loading lines and skeleton bars remain still. A dragged card gets its deeper shadow at once and keeps its size.

## Hard cases

- Two or more cards fail: each one shows its own message and its own Try again. When each card fails, show `error`, which has one message for the page.
- A card fails in edit mode: the card keeps its settings button and its remove button, so the person can remove it. A drag moves it as each other card.
- A small card that fails on a phone: the message wraps, and Try again stays below it at its full size.
- A card keeps its configured span, limited to the available columns. Its position in the order stays the same.
- The grid leaves gaps before wide cards. It does not move later cards into those gaps.
- When the last card is removed, + Card in the header and the one dashed + Card box remain.
- On a touch screen, only the title line has no page scroll, so the page scrolls from each card body. Within 48 px of the top or the bottom of the window, the page scrolls during a drag.
- The layout has no separate order for each screen width.
- A change of the window width, such as a device rotation, keeps the open popover or the open dialog and its pending choices. The popover moves with its settings button.
- The Period list and the Region list in the popover are the lists of the browser. A kit list is a layer of its own, and the kit shows one layer at a time, so a kit list closes the popover. Escape on an open list closes only that list.
- The popover keeps its place in the window when the page scrolls, as each kit popover does.
