# Thread panel

Captured: 2026-12-04, recorded by an agent, from the app of `prototypes/communication/channels`. An agent split the thread part of the channel view into this pattern.
Best for: a product where a message of a main column starts a thread, and the thread opens in a panel beside that column.
Platforms: all
Row opens: no rows. The panel shows the first message, a line with the number of replies, the replies and the box that writes a reply.
Patterns: communication/message-box
Related: `layouts/split-panel` is the frame that holds this panel beside the main column.

## States

- `thread`: the panel shows the first message of the thread, then a line with "2 replies", then the 2 replies, and the box that writes a reply at the foot. The bar has Back, the name of the thread, the line "Thread in #tools", Follow, More and Close. Follow is off. Opens on: a click on the thread in the main column.
- `followed`: Follow is on, and the bell is filled. Opens on: a click on Follow.
- `reply-typed`: the reply box has one line of text, and "Reply" is on. Opens on: the first character in the field that is not a space.
- `reply-sent`: the new reply is the last reply, with the name "You" and the age "now", and the line says "3 replies". The reply box is empty, and Follow is on. Opens on: a click on "Reply" in the box, or Control with Enter in the field. On a Mac, the keys are Command with Enter.
- `menu-open`: the menu of the panel is open at More, with "Open in full view". Opens on: a click on More.
- `full`: the same content in one centred column of 760 px. The bar has Back, the name of the thread, the line "Thread in #tools" with the channel name as a link back to the channel, and Follow. There is no More and no Close. Opens on: "Open in full view", or a click on the thread in the side list.

## Transitions

- `thread` to `followed`, and back. Trigger: a click on Follow. Moves: the bell fills or empties at once, and no part moves. 0 ms, none. estimated.
- `thread` to `reply-typed`, and back. Trigger: the first character in the field, or the removal of the last character. Moves: "Reply" turns on or off at once, and no part moves. 0 ms, none. estimated. The record of `communication/message-box` has no transition value.
- `reply-typed` to `reply-sent`. Trigger: a click on "Reply" in the box, or Control with Enter in the field. Moves: the box empties, and the new reply shows at once after the last reply. The line changes to "3 replies". 0 ms, none. estimated.
- `thread` to `menu-open`, and back. Trigger: a click on More, a click outside the menu, or Escape. Moves: the menu shows and goes at once, above the page. 0 ms, none. estimated.
- `menu-open` to `full`. Trigger: a click on "Open in full view". Moves: the panel fills the main area at once, the channel name becomes a link, and More and Close go. 0 ms, none. estimated.

## Hard cases

- A thread with no reply: the line says "No replies yet", and the replies are not on the page.
- A long thread: the messages scroll in the middle, and the bar and the reply box stay.
- Narrow screen: below 1000 px the thread is a page of its own over the main column, and the full view is a page at each width. `navigation/swipe-back` draws the gesture that drags the page back.
- Follow on a phone: the same button, and the bell fills the same way.
- A reply of many lines: the reply box grows from one line to 240 px, and then it scrolls.

## Notes

- The panel is the thread part of the channel view of `prototypes/communication/channels`. The main column is the channel, and this panel stands beside it.
- The bar of the panel has Back, More and Close, as the app draws them. The full view has no More and no Close, because it is a page, not a panel.
- The channel name in the full view is a link back to the channel, because a person who opened the full view from the side list needs a way back to the channel.
- Follow is a quiet bell with no grey box. It is filled when you follow.
- The reply box is the box of `communication/message-box`, with the hint "Reply in the thread".
- The sketch gives the messages no row of actions, because the message is one component of the app and this pattern is the panel. The chips of a message show where the app has reactions.
- In the sketch, "Open in full view" opens the state `full`, and Back and Close do not act, because the channel is not this pattern.
