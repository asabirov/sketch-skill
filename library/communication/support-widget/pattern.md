# Support widget

Captured: 2026-12-01, from public pictures. The pictures are frames of a public video of 1920 by 1080 px at 30 frames in a second.
Best for: a product whose support team answers its customers inside the product. A customer starts a chat, opens an earlier conversation or sends a ticket form, and stays on the page of the product.
Row opens: in place. A row changes the content of the window, and a back arrow returns to the first screen.
Related: `communication/assistant-dock` is a small window of an assistant on each page. `communication/conversation-pane` draws the messages of a conversation. `communication/message-box` is the field for a message. `tasks/task-form` is the form that the window shows in one column. `data/filterable-list` lists the same conversations as tickets on a full page. `docs/help-center-home` is a full page of help.

## States

- `closed`: the page of the product, with no window. The rail of the product has a help button. Opens on: each page of the product.
- `home-first`: a window stands at the bottom left, above a round button with a chevron. The head of the window is a pale block with the logo of the team and a greeting with the name of the team. One row starts a new chat. One more part, "Send a ticket", has one row for each form. Opens on: a click on the help button, for a customer with no earlier conversation.
- `home`: the same window with one more part between the 2 others: "Past conversations", with a link "See all" and the newest conversation. The row shows the avatar of the person who answered, the title, the name, the age and the ticket number. The title is bold, and a filled count at the end of the row gives the number of unread answers. The round button shows the count of unread answers of each conversation. Opens on: a click on the help button, for a customer with an earlier conversation.
- `chat`: the window is taller. Its head has a back arrow. The body shows a greeting of the team, then the messages as bubbles. A message box is at the bottom. Opens on: a click on the row "Start a new chat".
- `ticket`: the same layout. The head has the back arrow and the ticket number. The messages of the customer are at the right, and the answers of the team are at the left with the name and the time. Opens on: a click on a past conversation.
- `form`: the head has the back arrow and the name of the form. The body shows the fields of the form in one column that scrolls. Opens on: a click on a row of "Send a ticket".

## Transitions

- `home` to `chat`. Trigger: a click on the row "Start a new chat". Moves: the window gets taller at once. The content of the chat goes from clear to solid (opacity). 150 ms, ease. estimated from the video. The frames show a time of 130 to 170 ms. They do not show the easing, so "ease" is the choice of the agent.
- `home` to `ticket`. Trigger: a click on a past conversation. Moves: nothing. The window is empty for a few frames, then the content shows at once. estimated from the video. The empty time is a load time.
- `closed` to `home`. Trigger: a click on the help button. Not known. The editor of the video zooms in at this moment, so the frames do not show the change. The sketch changes at once.
- `home` to `form`, and each back arrow. Not measured. The sketch changes at once.

Each value of this record comes from frames of a 1920 by 1080 video at 30 frames in a second. One frame is 33 ms, so each time can be wrong by 33 ms.

## Hard cases

- No earlier conversation: the part "Past conversations" does not show. The 2 other parts keep their order.
- Long title of a conversation: one line, cut with 3 dots.
- More than one form: one row for each form in "Send a ticket". The source has one form.
- Slow network: the window of a ticket is empty until the messages arrive.
- Narrow screen: the video is 1920 px wide, so the source is not known. Below 600 px the window of the sketch takes the width of the screen above the round button.

## Notes

- The first screen offers 3 ways in one place: a chat now, an earlier conversation and a form. A customer does not leave the page of the product.
- A conversation of the window and a ticket of the portal are the same record. The row of a past conversation shows the ticket number.
- In the source, the help button of the product opens the window. The round button shows only while the window is open, and it closes the window. The corner of the window is the choice of the product: the source uses the bottom left, next to its rail.
- The row "Start a new chat" of the source shows the avatars of the team with a small dot for "a person is here now". The sketch leaves this dot out, because one ink does not show its colour.
- Drawn by the agent, because the source is not known: Escape closes the window, the pressed look of the help button of the rail, and the layout below 600 px. The capture did not press "See all", and the sketch shows a short message there.
- Parts of other patterns are plain boxes: the messages (`communication/conversation-pane`), the message box (`communication/message-box`) and the form (`tasks/task-form`). The message box of the source has a row of format tools. `communication/message-box` does not draw them, and the owner decided that the patterns keep only attach.
- Left out, because only the source has it: the foot line with the logo of the vendor, and the small help mark on each avatar.
- The head and the unread mark have kit parts only. The pale block of the head lies inside the frame of the window, and "[Logo]" stands for the mark of the team. The source marks an unread answer with a red dot on the avatar. The sketch shows the count of the kit, because one ink does not show a red dot.
- Local components: none. Glyph: `help`, for the help button of the rail. New glyph: `ticket`.
