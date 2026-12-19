# Row swipe actions

Captured: 2026-12-18, from public pictures
Best for: a phone app with a list of records, where a person does the most frequent action on one record with one move of the thumb, and does not open the record.
Platforms: mobile app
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

## Transitions

- `rest` to `revealed`, to `revealed-end` and to `full-swipe`. Trigger: a drag on a row. Moves: the row, by the distance of the finger. The actions do not move. This move has no duration. estimated: in the source, the row follows the finger.
- A drag to `revealed` and to `revealed-end`. Trigger: a release between 40 px and 60% of the row width. Moves: the row goes to its open place with `row-settle`. 470 ms, cubic-bezier(0.2, 0.8, 0.2, 1). estimated duration. The easing and the 40 px are the designer's choice.
- `revealed` to `action-menu`. Trigger: tap on Later. Moves: the menu grows from the action and fades in with `menu-open`. 180 ms, ease-out. estimated: the source shows 130 to 230 ms.
- `action-menu` to `rest`. Trigger: tap on a time. Moves: the menu gets small and fades with `menu-close`. 130 ms, ease-in. Then the row closes over the actions with `row-return`. 800 ms, cubic-bezier(0.215, 0.61, 0.355, 1). estimated: in the source, 90% of the way is done after 430 ms.
- `action-menu` to `revealed`. Trigger: a touch outside the menu, or Escape. Moves: `menu-close`. estimated, the designer's choice.
- `revealed` and `revealed-end` to `rest`. Trigger: a touch outside the open row, a tap on the open row, Escape, or tap on Done. Moves: `row-return`. estimated. The source shows this move only after a choice in the menu.
- A drag to `rest`. Trigger: a release before 40 px. Moves: `row-return`. estimated, the designer's choice.
- `revealed-end` and `full-swipe` to `deleted`. Trigger: tap on Delete, or the release of a full swipe to the left. Moves: the row goes out to the left with `row-out`. 200 ms, ease-in. Then the rows below close the space with `row-collapse`, and the message comes up with `toast-in`. 200 ms, ease-out, 200 ms after the action. estimated, the designer's choice.
- `deleted` to `rest`. Trigger: tap on Undo. Moves: the space of the row opens with `row-expand`. 200 ms, ease-out. estimated, the designer's choice.
- `full-swipe` to `rest`. Trigger: the release of a full swipe to the right. Moves: the row gets the mark "Done", and `row-return`. estimated, the designer's choice.

## Hard cases

- Full swipe: `full-swipe`. One action fills the space before the release, so the person sees which action a release does.
- Undo: `deleted`. A delete needs no question first, because the person can take it back. In a product, the message goes away after 5 s. The 5 s is the designer's choice. The sketch keeps the message.
- Short drag: the row goes back, and no action shows.
- Second row: a touch on a second row closes the open row first. Only one row is open at a time.
- Scroll: a drag that goes more up or down than sideways scrolls the list and moves no row.
- Tap on an open row: the row closes, and the record does not open.
- Keyboard: a swipe has no keyboard form. On a row with the focus, the Right key and the Left key open the actions of each side, and the first action takes the focus. Escape closes the row.
- Mouse: a mouse drags the row the same as a finger, on the primary button only. The words of a row are not selectable, so a drag does not select the text.
- Screen reader: each action is a button with its word as the name. A status line says the result, such as "Moved to: Tomorrow".
- Menu near the foot of the screen: the menu opens above the row when it has no room below.
- Long text: the name of a row wraps in its row, and the actions get the height of the row.
- Narrow screen: one column. The open actions leave at least half of the row on the screen.
- Wide screen: the column stays at most 440 px wide, in the centre.
- Empty, error, loading and slow network: the source shows no such state. An action changes the row at once, and the app saves it later. The sketch shows no empty list after the last delete: the source shows no such state, and the designer drew none.
- Hover and focus: each action and each row has a focus ring. A row has no hover look.
- Reduced motion: the row still follows the finger. After a release, the end position shows at once.

## Notes

- The actions that a person does most are one move away. The row does not open, and the list keeps its place.
- The action that a full swipe does is nearest to the edge and has the dark fill. The same action is first in both ways of use.
- An action that needs one more choice, such as Later, opens a small menu next to the row. The row stays open, so the person sees which record the menu is for.
- The source lets the person set the action of each side: none, complete, schedule, reminders or delete. Keep such a setting when people use the list in different ways.
- Put an action that removes a record on the right side, away from the actions that people do most. Give it Undo, and ask no question before it.
- A swipe is hidden: nothing on the row says that it moves. Give each action a second way, such as the page of the record or the keys.
- In the source, the row goes a little past its open place and comes back. The sketch leaves this out.
- The source shows only the drag to the right, the 2 actions, the menu and the return. The designer drew `revealed-end`, `full-swipe` and `deleted`, as the owner chose.
- Local components: the row with its actions, and the menu of an action.
