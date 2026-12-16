# Swipe back

Captured: 2026-11-20, recorded by an agent
Best for: a phone app where a person goes into a record and comes back with one thumb, without a reach to the top of the screen.
Row opens: on the record's own page
Related: `navigation/swipe-back` starts the drag at each point of the page. `navigation/swipe-back` shows the name of the list on the Back button. `communication/messenger` draws the list.

## States

- `list`: a list whose rows open a page. A plain box stands for the list. Opens on: Back, or the release of a long drag.
- `detail`: the page of one row, with Back at the top left. A plain box stands for the rest of the page. Opens on: tap on a row, the release of a short drag, or the release of a long drag from the deeper page.
- `deeper`: a page that opens from the detail page, with Back at the top left. A plain box stands for the rest of the page. Opens on: tap on the detail page.
- `dragging`: the detail page is under the finger and moves with it. The list shows under the page. The list is 48 px to the left of its position and dimmed. Opens on: a drag to the right that starts within 24 px of the left edge.
- `deeper-dragging`: the deeper page is under the finger and moves with it. The detail page shows under it. The detail page is 48 px to the left of its position and dimmed. Opens on: a drag to the right on the deeper page that starts within 24 px of the left edge.

## Transitions

- `list` to `detail`. Trigger: tap on a row. Moves: the list leaves to the left with `push-exit`, and the page comes in from the right with `push-enter`. 520 ms, linear(0 0%, 0.009 1.05%, 0.035 2.1%, 0.141 4.4%, 0.281 6.7%, 0.723 12.9%, 0.938 16.7%, 1.017 18.6%, 1.077 20.5%, 1.121 22.4%, 1.149 24.3%, 1.159 25.7%, 1.163 27.1%, 1.161 28.5%, 1.154 29.9%, 1.129 32.8%, 1.051 39.6%, 1.017 43.1%, 0.991 47.05%, 0.977 51%, 0.974 53.8%, 0.975 57.1%, 0.997 69.8%, 1.003 76.9%, 1 100%). measured.
- `detail` to `list`. Trigger: tap on Back. Moves: the page leaves to the right with `back-exit`, and the list comes in from the left with `back-enter`. 520 ms, the same `linear()` spring. measured.
- `detail` to `dragging`. Trigger: a drag to the right from the left edge. Moves: the page, by the distance of the finger. The list moves from 48 px left to its position, and its dim goes from full to none, in step with the page. This move has no duration.
- `detail` to `deeper`. Trigger: tap on the detail page. Moves: the detail page leaves to the left with `push-exit`, and the deeper page comes in from the right with `push-enter`. 520 ms, the same `linear()` spring. measured.
- `deeper` to `detail`. Trigger: tap on Back. Moves: the deeper page leaves to the right with `back-exit`, and the detail page comes in from the left with `back-enter`. 520 ms, the same `linear()` spring. measured.
- `deeper` to `deeper-dragging`. Trigger: a drag to the right from the left edge. Moves: the deeper page, by the distance of the finger. The detail page moves from 48 px left to its position, and its dim goes from full to none, in step with the deeper page. This move has no duration.
- `deeper-dragging` to `detail`. Trigger: a release after one third of the screen width. Moves: the `transform` of the deeper page to the right edge, the `transform` of the detail page to its position, and the `opacity` of the dim to 0. 520 ms, the same `linear()` spring. measured.
- `deeper-dragging` to `deeper`. Trigger: a release before one third of the screen width. Moves: the same three properties, back to the start. 520 ms, the same `linear()` spring. measured.
- `dragging` to `list`. Trigger: a release after one third of the screen width. A flick also goes back, if it is longer than 24 px and faster than 0.5 px in a millisecond. Moves: the `transform` of the page to the right edge, the `transform` of the list to its position, and the `opacity` of the dim to 0. 520 ms, the same `linear()` spring. measured.
- `dragging` to `detail`. Trigger: a release before one third of the screen width. Moves: the same three properties, back to the start. 520 ms, the same `linear()` spring. measured.

## Hard cases

- Start outside the edge: a drag that starts more than 24 px from the left edge does not move the page.
- Sheet: an open sheet does not move sideways. A drag down on its head closes it, as `navigation/bottom-sheet` shows.
- Stopped gesture: if the system stops the gesture, the page goes back to its position.
- Wide screen: from 736 px, the source keeps the list beside the page.
- Reduced motion: the page still follows the finger. After the release, the source shows the end position at once.
- Empty, error and slow network: the source shows no such state for this gesture.

## Notes

- The Back button and the drag open the same screen. Keep both. The button is the way for a keyboard and for a screen reader.
- The list under the page shows where the gesture goes before the finger lifts. Keep the list visible during the drag.
- The page stays under the finger with no delay. The person can stop and let the page go back.
- One third of the width, or a short fast flick, is sufficient. A full drag across the screen is not necessary.
- The stack is three levels: a list, the page of a row, and a page deeper in the stack. Each page swipes back one level.
- The gesture works on each page of the app, not only on the first page after a list. A page that opens from another page swipes back to it.
- The owner asked in round `rev_0461b7890abe` for three levels, to try the gesture on a phone, and for the gesture on every screen.
- The list and the content of the page are not part of this pattern. The sketch draws each as a plain box. A tap on the box of the list opens the page.

## Variations

### `full-width` — Swipe back from the full width
File: sketch-full-width.html

Best for: a phone app where a person comes back from a record with one thumb, and the page has no part that takes a sideways swipe.

Row opens: on the record's own page

Related: `navigation/swipe-back` starts the drag only at the left edge. `navigation/swipe-back` shows the name of the list on the Back button. `communication/messenger` draws the list.

#### States

- `full-width-list`: a list whose rows open a page. A plain box stands for the list. Opens on: Back, or the release of a long drag.
- `full-width-detail`: the page of one row, with Back at the top left. A plain box stands for the rest of the page. Opens on: tap on a row, the release of a short drag, or the release of a long drag from the deeper page.
- `full-width-deeper`: a page that opens from the detail page, with Back at the top left. A plain box stands for the rest of the page. Opens on: tap on the detail page.
- `full-width-dragging`: the detail page is under the finger and moves with it. The list shows under the page. The list is 48 px to the left of its position and dimmed. Opens on: a drag to the right that starts at each point of the page. The source starts the drag only within 24 px of the left edge.
- `full-width-deeper-dragging`: the deeper page is under the finger and moves with it. The detail page shows under it. The detail page is 48 px to the left of its position and dimmed. Opens on: a drag to the right on the deeper page that starts at each point of the page.

#### Transitions

- `full-width-list` to `full-width-detail`. Trigger: tap on a row. Moves: the list leaves to the left with `push-exit`, and the page comes in from the right with `push-enter`. 520 ms, linear(0 0%, 0.009 1.05%, 0.035 2.1%, 0.141 4.4%, 0.281 6.7%, 0.723 12.9%, 0.938 16.7%, 1.017 18.6%, 1.077 20.5%, 1.121 22.4%, 1.149 24.3%, 1.159 25.7%, 1.163 27.1%, 1.161 28.5%, 1.154 29.9%, 1.129 32.8%, 1.051 39.6%, 1.017 43.1%, 0.991 47.05%, 0.977 51%, 0.974 53.8%, 0.975 57.1%, 0.997 69.8%, 1.003 76.9%, 1 100%). measured.
- `full-width-detail` to `full-width-list`. Trigger: tap on Back. Moves: the page leaves to the right with `back-exit`, and the list comes in from the left with `back-enter`. 520 ms, the same `linear()` spring. measured.
- `full-width-detail` to `full-width-dragging`. Trigger: a drag to the right from each point of the page. Moves: the page, by the distance of the finger. The list moves from 48 px left to its position, and its dim goes from full to none, in step with the page. This move has no duration.
- `full-width-dragging` to `full-width-list`. Trigger: a release after one third of the screen width. A flick also goes back, if it is longer than 24 px and faster than 0.5 px in a millisecond. Moves: the `transform` of the page to the right edge, the `transform` of the list to its position, and the `opacity` of the dim to 0. 520 ms, the same `linear()` spring. measured.
- `full-width-dragging` to `full-width-detail`. Trigger: a release before one third of the screen width. Moves: the same three properties, back to the start. 520 ms, the same `linear()` spring. measured.

#### Hard Cases

- Sideways swipe: a part of the page that scrolls sideways, or a row that takes a swipe, stops this drag. Use `navigation/swipe-back` for such a page.
- Sheet: an open sheet does not move sideways. A drag down on its head closes it, as `navigation/bottom-sheet` shows.
- Stopped gesture: if the system stops the gesture, the page goes back to its position.
- Wide screen: from 736 px, the source keeps the list beside the page.
- Reduced motion: the page still follows the finger. After the release, the source shows the end position at once.
- Empty, error and slow network: the source shows no such state for this gesture.

#### Notes

- The Back button and the drag open the same screen. Keep both. The button is the way for a keyboard and for a screen reader.
- The list under the page shows where the gesture goes before the finger lifts. Keep the list visible during the drag.
- The page stays under the finger with no delay. The person can stop and let the page go back.
- One third of the width, or a short fast flick, is sufficient. A full drag across the screen is not necessary.
- The list and the content of the page are not part of this pattern. The sketch draws each as a plain box. A tap on the box of the list opens the page.
- The designer drew this pattern from `navigation/swipe-back`. The source starts the drag only at the left edge. The stack has the same three levels as the base: a list, the page of a row, and a deeper page.

### `labelled` — Swipe back with a labelled Back button
File: sketch-labelled.html

Best for: a phone app where a page opens from more than one screen, and the person must know where Back goes.

Row opens: on the record's own page

Related: `navigation/swipe-back` has a Back button with no name. `navigation/swipe-back` starts the drag at each point of the page. `communication/messenger` draws the list.

#### States

- `labelled-list`: a list whose rows open a page. A plain box stands for the list. Opens on: Back, or the release of a long drag.
- `labelled-detail`: the page of one row. The Back button at the top left shows the name of the list. A plain box stands for the rest of the page. Opens on: tap on a row, the release of a short drag, or the release of a long drag from the deeper page. The source shows Back with no name.
- `labelled-deeper`: a page that opens from the detail page. The Back button at the top left shows the name of the detail page. A plain box stands for the rest of the page. Opens on: tap on the detail page.
- `labelled-dragging`: the detail page is under the finger and moves with it. The list shows under the page. The list is 48 px to the left of its position and dimmed. Opens on: a drag to the right that starts within 24 px of the left edge.
- `labelled-deeper-dragging`: the deeper page is under the finger and moves with it. The detail page shows under it. The detail page is 48 px to the left of its position and dimmed. Opens on: a drag to the right on the deeper page that starts within 24 px of the left edge.

#### Transitions

- `labelled-list` to `labelled-detail`. Trigger: tap on a row. Moves: the list leaves to the left with `push-exit`, and the page comes in from the right with `push-enter`. 520 ms, linear(0 0%, 0.009 1.05%, 0.035 2.1%, 0.141 4.4%, 0.281 6.7%, 0.723 12.9%, 0.938 16.7%, 1.017 18.6%, 1.077 20.5%, 1.121 22.4%, 1.149 24.3%, 1.159 25.7%, 1.163 27.1%, 1.161 28.5%, 1.154 29.9%, 1.129 32.8%, 1.051 39.6%, 1.017 43.1%, 0.991 47.05%, 0.977 51%, 0.974 53.8%, 0.975 57.1%, 0.997 69.8%, 1.003 76.9%, 1 100%). measured.
- `labelled-detail` to `labelled-list`. Trigger: tap on Back. Moves: the page leaves to the right with `back-exit`, and the list comes in from the left with `back-enter`. 520 ms, the same `linear()` spring. measured.
- `labelled-detail` to `labelled-dragging`. Trigger: a drag to the right from the left edge. Moves: the page, by the distance of the finger. The list moves from 48 px left to its position, and its dim goes from full to none, in step with the page. This move has no duration.
- `labelled-dragging` to `labelled-list`. Trigger: a release after one third of the screen width. A flick also goes back, if it is longer than 24 px and faster than 0.5 px in a millisecond. Moves: the `transform` of the page to the right edge, the `transform` of the list to its position, and the `opacity` of the dim to 0. 520 ms, the same `linear()` spring. measured.
- `labelled-dragging` to `labelled-detail`. Trigger: a release before one third of the screen width. Moves: the same three properties, back to the start. 520 ms, the same `linear()` spring. measured.

#### Hard Cases

- Start outside the edge: a drag that starts more than 24 px from the left edge does not move the page.
- Sheet: an open sheet does not move sideways. A drag down on its head closes it, as `navigation/bottom-sheet` shows.
- Stopped gesture: if the system stops the gesture, the page goes back to its position.
- Wide screen: from 736 px, the source keeps the list beside the page.
- Reduced motion: the page still follows the finger. After the release, the source shows the end position at once.
- Empty, error and slow network: the source shows no such state for this gesture.

#### Notes

- The Back button and the drag open the same screen. Keep both. The button is the way for a keyboard and for a screen reader.
- The list under the page shows where the gesture goes before the finger lifts. Keep the list visible during the drag.
- The page stays under the finger with no delay. The person can stop and let the page go back.
- One third of the width, or a short fast flick, is sufficient. A full drag across the screen is not necessary.
- The list and the content of the page are not part of this pattern. The sketch draws each as a plain box. A tap on the box of the list opens the page.
- The designer drew this pattern from `navigation/swipe-back`. The source shows a Back button with no name. The stack has the same three levels as the base: a list, the page of a row, and a deeper page.
