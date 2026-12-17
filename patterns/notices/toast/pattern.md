# Toast

Captured: 2026-12-03, recorded by an agent
Best for: a product where an action of the person takes effect at once, and the person can take it back for a short time. One short message at the foot of the screen says what just happened on this page. A failed action gets a message that stays, and an action that takes time gets one message that turns into its result.
Platforms: all
Row opens: no rows
Layer: part
Patterns: none
Related: `notices/inline-notice` gives a fact that stays on the page, next to the part that it is about. This toast is the result of one action, and it leaves. `notifications/notification-panel` shows a toast about an event in a different place, with its own place and time. `data/loading-state` shows the wait for content.

## States

- `stack`: 3 toasts as a closed stack, in the form of a pile. The newest toast is in front. Each toast behind it is 26 px higher and 5% smaller, and it takes the height of the front toast. Its first line shows above the toast in front of it, and its buttons, its mark and its second line do not show. Each toast behind has a wash, so it reads as a card. The front toast has a count of the toasts behind it at its end, such as "+2". The pile is from the owner's UI kit. The wash, the count and the first line that shows are drawn by the agent. Opens on: a second toast while the first one shows. It is the first state, so the sketch opens with it.
- `stack-open`: the stack is a list. The count and the wash are gone. Each toast of the stack shows in full, with its own height. The newest toast is at the foot, and each older toast is 14 px above the toast in front of it. Opens on: the pointer on the stack, the focus in the stack, or a tap on it. On a screen with no pointer, a tap opens the list.
- `none`: the page with no toast. Opens on: the end of the time of a toast, or the close button of an error.
- `plain`: one toast in the end corner at the foot of the screen. It has one short sentence, and no mark and no button. It leaves after 4 s. Opens on: an action with no way back, such as a copied link.
- `undo`: the toast has one sentence, the button "Undo" and a close button. The Undo button starts with a ring that shows the time that is left. The ring is full when the toast comes, and it is empty when the time ends. The sentence has no number of seconds. The ring and the time stop while the pointer or the focus is in the stack. The change on the page shows at once, before the time ends. The toast leaves after 10 s in the sketch. The ring, the close button and the stop are from the owner's UI kit. Opens on: an action that the person can take back.
- `undone`: the toast is gone, and the page shows the item as before the action. The first source shows the toast that leaves. Its demo page has no item, so the agent drew the item that comes back. Opens on: the button "Undo".
- `error`: the toast has an error mark, a sentence that says what failed and what to do next, and a close button. It has no time, so it stays until the person closes it. Opens on: an action that failed.
- `loading`: the toast has 3 small circles and words that name the work. The circles go up and down in turn, as the mark of a button that works in `data/loading-state`. The owner asked for them. The toast has no time. Opens on: an action that takes time.
- `loading-done`: the same toast shows the result. The 3 circles become a done mark, and the words change. It leaves after 4 s. Opens on: the result of the action. In the sketch it opens 2 s after `loading`.

## Transitions

- `none` to `plain`, `undo`, `error` or `loading`. Trigger: an action. Moves: the toast comes from its own height below its place (transform 400 ms, ease) and fades in (opacity 400 ms, ease). measured.
- `loading` to `loading-done`. Trigger: the result of the action. Moves: the toast keeps its place. The 3 circles fade out (toast_mark_out 200 ms, ease), and the done mark fades in (toast_mark_in 300 ms, ease). The words change at once. measured.
- In `loading`. Trigger: time. Moves: each circle goes 4 px up and back (toast_dot 1000 ms, ease-in-out, with no end), and each circle starts 150 ms after the circle before it. estimated, the values of `data/loading-state`. The first source draws 12 short lines that fade in turn.
- In `undo`. Trigger: time. Moves: the ring of the Undo button goes from full to empty (toast_ring 10000 ms, linear). estimated. It stops while the pointer or the focus is in the stack.
- `undo` to `stack`. Trigger: a second toast. Moves: the new toast comes from below with the values of a new toast (transform 400 ms, opacity 400 ms, ease). Each older toast moves 26 px up and gets 5% smaller (transform 400 ms, ease), and its parts other than the first line fade out (opacity 400 ms, ease). measured values. The 26 px is the choice of the designer.
- `stack` to `stack-open`, and back. Trigger: the pointer, the focus or a tap. Moves: each toast moves to its place (transform 400 ms, ease), takes its own height (height 400 ms, ease), and shows its words (opacity 400 ms, ease). measured.
- `undo` to `undone`. Trigger: the button "Undo". Moves: the toast goes down and fades out (transform 400 ms, opacity 400 ms, ease). It is gone 200 ms after the start. measured.
- `plain`, `undo`, `loading-done` or `error` to `none`. Trigger: the end of the time, or the close button. Moves: the same values as `undone`. measured.

## Hard cases

- Many toasts: the stack shows 3 at most. In the owner's UI kit a fourth toast closes the oldest one. In the first source the older toasts stay in the stack, and they do not show. The capture saw 5 toasts. The sketch does not play a fourth toast.
- The person reads slowly: the time of each toast, and the ring of each Undo, stop while the pointer or the focus is in the stack. The capture held the pointer on a toast for 5 s, and the toast left 5 s later than a toast with no pointer on it.
- Keyboard: Alt and T moves the focus to the toasts and opens the stack. The region of the toasts names these keys for a screen reader. Tab then moves to each button of each toast. Escape closes the toast with the focus, and the focus goes to the next button of the stack, as in the owner's UI kit. With no toast in focus, Escape closes the open stack.
- Screen reader: the region of the toasts is polite. In the sketch an error is an alert. The second source says to use an alert only for an error that stops the work.
- Long text and a second line: the toast grows. A toast with a second line was 74 px high, and a toast with one line was 54 px.
- Narrow screen: at 390 px the toast is as wide as the screen, less 16 px on each side, and it is 16 px above the foot. The stack has the same shape.
- Touch screen: a screen with no pointer cannot open a pile under the pointer, so a tap opens it. the owner's UI kit shows the list at all times on such a screen. The sketch keeps the pile there too, so that a reviewer on a phone sees the stack.
- Time of Undo: each toast of the first source leaves after 4 s, also a toast with a button. The second source says that Undo stays 5 to 10 s, and its Undo toast stayed for the 13 s of the capture. The sketch uses 10 s.
- An error in the first source leaves after 4 s, as each other toast. The pattern takes the error that stays from the second source.
- A toast that works and then fails: not seen. The capture saw only a good result.
- Reduced motion: no toast moves or fades in the sketch, and the 3 circles do not move. The ring of Undo moves one step each second, as in the owner's UI kit, so it still shows the time that is left. The capture did not check the first 2 sources with reduced motion.
- A toast behind the front one whose time ends: it fades where it is. The sketch does not play this.
- An action that fails after the person left the page: not seen.

## Notes

- Job: the person acts and goes on. The toast confirms the act without a dialog, and Undo is the safety net. So the page does not ask "Are you sure?" before an act that the person can take back.
- The newest toast is in front, because it is the result of the last act. A stack keeps the foot of the screen small. The person opens it only to read an older toast.
- One toast for one action that takes time. The toast that works turns into its result. Do not show a second toast for the result.
- An error has no time. It can come when the person looks away, so it stays until the person closes it. Its words end with the next step, such as "Try again".
- The words: one sentence that names the thing and what happened to it, such as "Invoice 1042 archived". The button has the word "Undo". Offer Undo only when the act can be taken back safely. These rules are from the second source.
- The times are sketch values. The 4 s and the 2 s of the sample action are measured. The 10 s of Undo is the designer's choice in the range of the second source. In `stack`, `stack-open`, `error` and `loading` no toast leaves on its own, so a reviewer can look at them.
- Changes from the record of 2026-12-02, which had a different source, are that the toast stands in the end corner, not in the middle. The newest toast is in front. A toast leaves with motion. `loading` and `loading-done` are new.
- The stack is the first state. The owner did not find the stack in an earlier round, when it was the eighth state. In the sketch, "Archive" on the first row and then "Copy link" make the stack, and the pointer, the focus or a tap opens it. In a stack, "Copy link" keeps the stack.
- In one round the owner asked about "notification stacking", and chose a clearer stack. The closed stack of the first source is 2 thin edges behind the front toast, which is easy to miss. So the sketch adds the count and the wash. The count says how many toasts are behind the front one. It is a picture with the name "2 more notices" for a screen reader.
- In another round the owner did not see the stack. The review page had no list of states, so the owner saw only the first view. In that view the 2 toasts behind were 2 edges of about 10 px in the far corner of the frame, with no words. So each toast behind is now 26 px higher, not 14 px, and its first line shows. The 5% of the first source stays. The open list keeps the gap of 14 px. The owner also asked for an Undo as in the owner's UI kit, and for "dancing circles" in `loading`.
- The stack keeps one list of records: one for each toast, and one for the row that Undo puts back. `stack` and `stack-open` draw their toasts and the count "+2" from that list, and every state draws the row of Invoice 1042 from it. So the row stays archived in `error`, `loading` and `loading-done`, until the person clicks Undo. A state that the person opens from outside starts from its own records. A second click on the control of the open state plays its toast again and keeps the records. So a toast that the person closes stays closed when the stack opens or closes, and the count falls with each toast that leaves.
- Glyphs: `done` and `failed`. New parts: `toast_ring` is the ring of the Undo button, and `toast_dots` is the mark of 3 circles. The kit toast, `sketch-toast`, gives the box. The stack gives it its place.
- Parts of the sources that the sketch leaves out: the marks for information and for a warning, the close button on each toast, the 5 other places of the stack, and the filled colour of an error. The page of the sketch is a sample list.
- The sketch keeps no brand, colour, text or picture of the sources. The frames are not committed.
