# Row swipe actions

Captured: 2026-12-18, from public pictures
Best for: a product with a list of records, where a person does the most frequent action on one record with one move of the thumb on a touch device, or from a menu on the row on a pointer device, and does not open the record.
Platforms: all
Row opens: on the record's own page. The source shows no row that opens. This is the designer's choice, and the sketch opens nothing.
Layer: region
Patterns: none
Related: `data/bulk-action-bar` gives many records the same change in one step, and this pattern changes one record. `notices/toast` is the message at the foot of the screen, such as the message with Undo. `navigation/swipe-back` is a swipe from the edge of the screen that goes back, and this pattern is a swipe on one row.

## States

- `rest`: the list. Each row shows a name and a time. No action shows. Opens on: the page of the list.
- `revealed`: one row is 152 px to the right. 2 actions show at its left: Done, with a dark fill, and Later. Each action has an icon above its word. Opens on: a drag to the right of 40 px or more on a row, or the Right key on a row.
- `action-menu`: the row stays open. A menu with a title and 4 times is under the row, next to Later. Opens on: tap on Later.
- `revealed-end`: one row is 88 px to the left. One action shows at its right: Delete. Opens on: a drag to the left of 40 px or more on a row, or the Left key on a row. The source shows no drag to the left. The designer drew it.
- `full-swipe`: the row is more than 60% of its width to the side. The action that is nearest to the edge fills the open space, and the other action does not show. A release here does that action. Opens on: a drag of 60% of the row width or more. The source shows no full swipe. The designer drew it, and the 60% is the designer's choice.
- `deleted`: the row is not in the list. A message at the foot of the screen says "Task deleted" and has an Undo button. Opens on: tap on Delete, or a release of a full swipe to the left. The source shows no delete and no Undo. The designer drew both.

The inbox states show the same job on a second list, with the actions by device. A touch device uses the swipe, a pointer device shows a menu button on each row, and the 2 never show at the same time.

- `pointer`: an inbox of 4 messages on a pointer device. Each row has the first letters of the sender, the name, the time, the subject, one line of the text and a "more" button. The button opens a menu with Snooze and Delete. The row does not move. Opens on: the page of the list on a device with a mouse. The source shows no such state. The designer drew it.
- `touch`: the same inbox on a touch device. No menu button shows. A line above the list says "Swipe a row to the left to snooze or delete." Opens on: the page of the list on a phone or a tablet.
- `touch-revealed`: one row is 152 px to the left. 2 actions show at its right, 76 px each: Snooze, and Delete with a dark fill. Each action is a word with no icon. Opens on: a drag to the left of 40 px or more on a row, or the Left key on a row.
- `empty`: the list has no message. The bar says "0 remaining". A block says "Nothing in the inbox" and "New messages show here.", with a button "Check again". Opens on: an inbox with no message, or the delete of the last message. The source shows no empty state. The designer drew it.
- `error`: the row is open again. An error line above the list says "Error: Release checklist was not deleted. Try again." Opens on: a delete whose request fails. The source shows no error state. The designer drew it.
- `narrow-screen`: the column is 300 px wide and one row is open. The 2 actions keep 76 px each, and the rest of the row stays in view. Opens on: a narrow screen. The source shows no narrow screen. The designer drew it.
- `slow-network`: the row stays open. Delete says "Deleting…", and the 2 actions are off. A line above the list says "Still deleting. The row stays until the answer comes." Opens on: a delete whose answer takes more than 1 second. The 1 second is the designer's choice. The source shows no slow network state. The designer drew it.
- `focus`: the pointer form, with a ring around the "more" button of the first row. Opens on: the Tab key. The source shows no focus state. The designer drew it.
- `undone`: the deleted row is in its first place again. A line above the list says "Restored Mira Chen." Opens on: click on Undo after a delete. The source shows no delete and no Undo. The designer drew it.

## Transitions

- `rest` to `revealed`, to `revealed-end` and to `full-swipe`. Trigger: a drag on a row. Moves: the row, by the distance of the finger. The actions do not move. This move has no duration. estimated: in the source, the row follows the finger.
- A drag past 60% of the row width. Trigger: the row passes 60% of its width to either side. Moves: the first action grows over the other actions, and its icon and word move to the edge. The change uses `flex-grow`, `opacity`, `left` and `transform`. 160 ms, cubic-bezier(0.2, 0.8, 0.2, 1). estimated, the designer's choice. The same change applies to both sides of the task list and to the inbox list. When the drag goes back below 60%, the change runs in reverse.
- A drag to `revealed` and to `revealed-end`. Trigger: a release between 40 px and 60% of the row width. Moves: the row goes to its open place with `row-settle`. 470 ms, cubic-bezier(0.2, 0.8, 0.2, 1). estimated duration. The easing and the 40 px are the designer's choice.
- `revealed` to `action-menu`. Trigger: tap on Later. Moves: the menu grows from the action and fades in with `menu-open`. 180 ms, ease-out. estimated: the source shows 130 to 230 ms.
- `action-menu` to `rest`. Trigger: tap on a time. Moves: the menu gets small and fades with `menu-close`. 130 ms, ease-in. Then the row closes over the actions with `row-return`. 800 ms, cubic-bezier(0.215, 0.61, 0.355, 1). estimated: in the source, 90% of the way is done after 430 ms.
- `action-menu` to `revealed`. Trigger: a touch outside the menu, or Escape. Moves: `menu-close`. estimated, the designer's choice.
- `revealed` and `revealed-end` to `rest`. Trigger: a touch outside the open row, a tap on the open row, Escape, or tap on Done. Moves: `row-return`. estimated. The source shows this move only after a choice in the menu.
- A drag to `rest`. Trigger: a release before 40 px. Moves: `row-return`. estimated, the designer's choice.
- `revealed-end` and `full-swipe` to `deleted`. Trigger: tap on Delete, or the release of a full swipe to the left. Moves: the row goes out to the left with `row-out`. 200 ms, ease-in. Then the rows below close the space with `row-collapse`, and the message comes up with `toast-in`. 200 ms, ease-out, 200 ms after the action. estimated, the designer's choice.
- `deleted` to `rest`. Trigger: tap on Undo. Moves: the space of the row opens with `row-expand`. 200 ms, ease-out. estimated, the designer's choice.
- `full-swipe` to `rest`. Trigger: the release of a full swipe to the right. Moves: the row gets the mark "Done", and `row-return`. estimated, the designer's choice.
- `touch` to `touch-revealed`. Trigger: a release of a drag to the left between 40 px and 60% of the row width, or the Left key on a row. Moves: the row goes to its open place with `row-open`. 500 ms, cubic-bezier(0.2, 0.8, 0.2, 1). estimated.
- `touch-revealed` to `touch`. Trigger: a touch outside the open row, a tap on the open row, a drag back to the right, Escape, the Right key, or tap on Snooze. Moves: the row closes over the actions with `row-close`. 300 ms, cubic-bezier(0.4, 0, 0.2, 1). After Snooze, the line above the list says "Snoozed: Release checklist." estimated.
- `touch-revealed` to `touch`, with one row less. Trigger: tap on Delete, or the release of a drag of 60% of the row width or more. Moves: the row goes out to the left with `row-out`, 200 ms, ease-in. Then the rows below close the space with `row-collapse`, 200 ms, ease-out, 200 ms after the action. The line above the list says "Deleted Mira Chen." and gets an Undo button. estimated.
- `pointer`, the menu. Trigger: click on the "more" button of a row. Moves: the kit menu opens under the button. Delete in the menu removes the row with `row-out` and `row-collapse`. estimated, the designer's choice.
- A delete to `undone`. Trigger: click on Undo. Moves: the space of the row opens with `row-expand`. 200 ms, ease-out. estimated.

## Hard cases

- Full swipe: `full-swipe`. One action fills the space before the release, so the person sees which action a release does.
- Undo: `deleted`. A delete needs no question first, because the person can take it back. In a product, the message goes away after 5 s. The 5 s is the designer's choice. The sketch keeps the message.
- Short drag: the row goes back, and no action shows.
- Second row: a touch on a second row closes the open row first. Only one row is open at a time.
- Scroll: a drag that goes more up or down than sideways scrolls the list and moves no row.
- Tap on an open row: the row closes, and the record does not open.
- Keyboard in the first 6 states: a swipe has no keyboard form. On a row with the focus, the Right key and the Left key open the actions of each side, and the first action takes the focus. Escape closes the row.
- Mouse: in the sketch, a mouse drags a row the same as a finger, so the prototype works on a laptop. The pattern itself is for touch.
- Screen reader: each action is a button with its word as the name. A status line says the result, such as "Moved to: Tomorrow".
- Menu near the foot of the screen: the menu opens above the row when it has no room below.
- Long text: the name of a row wraps in its row, and the actions get the height of the row.
- Narrow screen: one column. In the first 6 states, the open actions leave at least half of the row on the screen.
- Empty, error and slow network: the task list of the first 6 states shows no such state. The inbox states show them: `empty`, `error` and `slow-network`.
- Loading: the source shows no such state, and the designer drew none.
- Focus: each action and each row has a focus ring.
- Reduced motion: the row still follows the finger. After a release, the end position shows at once.
- Actions by device: `pointer` and `touch`. A touch device has the swipe and no menu button. A pointer device has the menu button and no swipe. The state decides the form in the sketch. In a product, the kind of the first pointer of the device decides it.
- Keyboard on a pointer device: `focus`. The "more" button of each row takes the focus, and Enter opens the menu. The arrow keys move in the menu, and Escape closes it.
- Keyboard on a touch device: the row takes the focus. The Left key opens the actions, and the first action takes the focus. Escape and the Right key close the row. The face of an open row takes no focus.
- Empty inbox: `empty`. The count says 0, and the block gives one action.
- Failed delete: `error`. The row comes back open, and the line names the message.
- Slow delete: `slow-network`. The row stays until the answer comes, and the action says that it works.
- Narrow column: `narrow-screen`. The 2 actions keep their width at 300 px.
- Undo in the inbox: `undone`. The line above the list keeps Undo until the next action. The row comes back to its first place, not to the end of the list.

## Notes

- The actions that a person does most are one move away. The row does not open, and the list keeps its place.
- The action that a full swipe does is nearest to the edge and has the dark fill. The same action is first in both ways of use.
- An action that needs one more choice, such as Later, opens a small menu next to the row. The row stays open, so the person sees which record the menu is for.
- The source lets the person set the action of each side: none, complete, schedule, reminders or delete. Keep such a setting when people use the list in different ways.
- Put an action that removes a record on the right side, away from the actions that people do most. Give it Undo, and ask no question before it.
- A swipe is hidden: nothing on the row says that it moves. Give each action a second way, such as the page of the record or the keys.
- In the source, the row goes a little past its open place and comes back. The sketch leaves this out.
- The source shows only the drag to the right, the 2 actions, the menu and the return. The designer drew `revealed-end`, `full-swipe` and `deleted`.
- The words of an inbox action have no icon above them, and the result line is above the list. No text is under an icon or a control. The first 6 states keep their look.
- The source of the inbox states shows the swipe on 2 rows. It shows no delete, no Undo and no menu button. The designer drew them.
- The inbox line in the source names an archive action that its rows do not have. The sketch names the 2 actions that the rows have.
- In the `full-swipe` picture, the face of the open row takes no focus, because most of it is past the edge of the row.
- Local components: the row with its actions, and the menu of an action.
