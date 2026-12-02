# Thread card

Captured: 2026-11-24, recorded by the owner. An agent split this part from the library record on 2026-12-01.
Best for: a team chat with busy channels. In the channel, a person sees which message has a thread, how active the thread is, and its last reply.
Row opens: in a pane. A click on the card opens its thread in a pane at the right of the channel.
Related: `communication/channel-thread-panel` is the library pattern that this part comes from. It draws the message above the card and the pane with the thread. `communication/reply-list` shows the replies in place under a comment, with no card. the kit class for a quoted message joins a reply to an earlier message in the thread.

## States

- `count`: a card under a message, with a thin line from the message to the card. The first line of the card has the name of the thread and a link with the count of its messages. The second line has a note that the thread has no recent message, and the age of its last message. Form `count`. Opens on: the page loads with a quiet thread.
- `last-reply`: the link has the words "See thread". The second line has the author and the first words of the last reply on one line, and its age. Form `last-reply`. Opens on: the page loads with an active thread.
- `empty`: the second line has the note that the thread has no message yet, and no age. Opens on: a person makes a thread and sends no message.
- `unread`: a filled mark with the count of the new replies stands after the link, such as "2 new". The second line has the newest reply. Opens on: a reply from a different person comes while the thread is closed. The library record drew this state. Its pictures show no card with new replies.

## Transitions

- `last-reply` to `unread`. Trigger: a reply from a different person comes. Moves: the mark and the newest reply show on the card at once. 0 ms, none. estimated.
- Each card to the open thread. Trigger: a click on the card or on its link. Moves: the pane shows, as `communication/channel-thread-panel` says, and the mark of the card goes at once. estimated.

## Hard cases

- Long last reply: it stays on one line and is cut with an ellipsis. The age keeps its place.
- Long thread name: the name wraps, and the link goes to the next line.
- Narrow screen: the card takes the width of the message column.
- An archived thread with replies: the card has the form `count`. This is the choice of the library record.

## Notes

- The whole card opens the thread, and the link is its one control. A keyboard gets one stop for each card.
- The thin line joins the card to its message, so a reader sees which message the thread belongs to.
- Form `count`: use it for a quiet thread. Form `last-reply`: use it for a thread with a reply of the last days.
- The mark of new replies stands at the end of the first line, so it moves no other part of the card.
- In the sketch, a click on the card shows a note. The pane is a part of `communication/channel-thread-panel`.
- Parts of other patterns are plain boxes: the message above the card.
