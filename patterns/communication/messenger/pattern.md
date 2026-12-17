# Messenger

Captured: 2026-11-20, recorded by an agent
Best for: an app where a person talks with people, groups and agents in separate chats. The person picks one chat from all their chats, reads it, answers, and goes back to the list.
Platforms: all
Row opens: on the record's own page. On a phone, a tap on a row opens the chat on the full screen. From 600 px, the chat opens beside the list.
Patterns: none
Related: `communication/message-box` is the field where the person writes a message. `communication/voice-message` is a spoken message in a chat. `communication/conversation-pane` is the list of conversations of a team chat. `navigation/swipe-back` is the drag that goes back from a chat on a phone. `navigation/bottom-sheet` is the sheet that the Menu button opens on a phone.

## States

One file holds the full flow, for each screen size. The list and the chat are one product with one set of chats. A sent message, a read chat and a text in the message field stay when the person goes on.

- `list`: the list of chats, with the title "Chats". Each row has an avatar, a name, one line of the last message and a time. A row with new messages has a bold name and a filled count under the time. The avatar of the main assistant has a star at its bottom right, and that chat is the first row. Then the chat with the newest message. A Menu button and a Search field are at the bottom. On a phone, the list fills the screen. From 600 px, the list is a column at the left, and the pane at the right asks the person to choose a chat. Opens on: the start of the app, or Back.
- `chat`: the open chat. A bar has the avatar, the name and one line with the status. Then the messages, with a line for each day. A message of the person is filled and at the right, and it has its time and a mark: 1 check for sent, 2 checks for read. A message in a group has the name of its writer. The message field is at the foot, with a button that adds a file and a Send button. Send is off until the field has text. On a phone, the chat fills the screen and has a Back button. From 600 px, the chat is at the right of the list, and its row is filled. The count of the row goes away. Opens on: tap on a row.
- `sent`: the message of the person is the last message, with 1 check. The status line says that the other person writes. The row of the chat shows "You:" and the message, and it moves up in the list. The field is empty and keeps the focus. Opens on: the Send button, or the Enter key.
- `answered`: the answer is the last message. Each message of the person has 2 checks. The row shows the answer. Opens on: the answer, 1400 ms after the message in the sketch.
- `search`: the Search field has text, and the list shows only the chats with that text in the name or in a message. A row that matches by a message shows that message. A button in the field clears the text. Opens on: a key in the Search field.
- `search-none`: the list has one sentence that says no chat has this text. The Search field keeps its text. Opens on: text that no chat has.
- `rail`: from 600 px, the list is a narrow rail of avatars, and the open chat gets the width. Each avatar has its name under it, the star at its bottom right and the count at its top right. The Search field becomes a Search button, which makes the list wide again and puts the focus in the field. Below 600 px, this state shows the full list. Opens on: the button at the top of the list.
- `empty`: one sentence that says the list has no chats, and a New chat button. The source shows no empty list. Opens on: an account with no chats.

## Transitions

Each motion with a name is a motion of the kit's motion library. With reduced motion, each change shows at once.

- `list` to `chat`. Trigger: tap on a row. Moves: while the finger is down, the row shrinks to `scale(0.96)` and its `background-color` becomes a soft fill. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured.
- `list` to `chat` on a phone. Trigger: the same tap. Moves: the chat comes in from the right with `move-in`. estimated.
- `list` to `chat` from 600 px. Trigger: the same tap. Moves: the messages show with `open`. The source plays no push at this width. estimated.
- `chat` to `list` on a phone. Trigger: tap on Back. Moves: the list settles with `layout` at the place where the person left it. estimated.
- `chat` to `sent`. Trigger: the Send button. Moves: the message comes in from the right with `move-in`, and the Send button plays `push`. estimated.
- `sent` to `answered`. Trigger: the answer. Moves: the answer settles with `layout`. The checks change at once. estimated.
- `list`. Trigger: an answer in a chat that is not open. Moves: the row moves up and settles with `layout`, and its count is one more. estimated.
- `list` to `rail`, and back. Trigger: the button at the top of the list. Moves: the list settles with `layout`. estimated.
- `list` to `search`. Trigger: a key. Moves: the rows change at once. This move has no duration.

## Hard cases

- Screen size: below 600 px, the list or the chat fills the screen. From 600 px, the 2 are side by side, and the list is between 280 px and 400 px wide. On a large screen, the messages and the message field keep a width of 760 px in the centre of the pane, so a line of text stays short.
- Long text: a last message that is longer than the row ends with an ellipsis. It stays on one line. A long message in a chat takes at most 80% of the width and goes on more lines.
- Large count: a count of more than 99 shows as "99+". The sample has one such chat.
- Draft: a text that the person did not send stays with its chat. Its row shows "Draft:" and the text until the person opens the chat again.
- A message in a chat that is not open: the row moves up and its count grows. The open chat does not change.
- The way back: on a phone, the Back button and the Back button of the browser go to the list. The list keeps its scroll position, and the row of the chat has the focus. From 600 px, the list stays, and the Escape key closes the chat.
- Search: the search ends when the person opens a chat. The Escape key clears the Search field.
- Rail: a name that is longer than the rail ends with an ellipsis. The count of the "99+" chat stays inside the rail.
- Keyboard: the Enter key sends the message, and Shift+Enter adds a line. Each row is one stop of the Tab key.
- Screen reader: the messages are a log, so a new message is read and the earlier ones are not read again. The status line is a live region. Each mark of a message has a name: "Sent" or "Read". A count has a full name, such as "4 new messages".
- Empty: the source shows no empty list. The `empty` state is drawn.
- Error and slow network: the source shows no such state.

## Notes

- Job: the person has many chats and wants one of them. The list answers 3 questions for each chat: who, what was said last, and if something is new. The chat answers what was said and if the other person read the answer.
- The owner asked for these changes in round `rev_8b8c32be5ec2`: the name `communication/messenger`, each screen size, the whole flow of a messenger, and no tab bar. The pattern had the name `communication/chat-list` before. It drew a phone column at each width, and the page of a chat was a plain box.
- That round removes the 3 variations. The variation with a tab bar had the menu that the owner removed. The variation with a filter in place is now the search of the flow, because a search screen has no place beside an open chat. The variation with a rail of avatars is now the `rail` state.
- The marks on an avatar keep one meaning and one corner each. The star says which chat is the main one, at the bottom right. The count says that messages wait, at the top right in the rail and under the time in a row. The earlier rail had a dot for one person and a count for a group. One mark for one meaning is easier to read, so the dot is gone.
- The Search field and the Menu button are at the bottom, where the thumb reaches them. Keep them there when the look changes.
- A row shows only what helps the person choose: who, the last line and when. Keep the row at one line of text for each.
- The whole row is the target. The press feedback starts when the finger goes down, before the chat opens.
- The owner asked in round `rev_0461b7890abe` for no New chat button on the list, and for a cleaner open. So only the empty list has a New chat button.
- The sketch leaves out the account button of the source, the face pictures and the colours. It shows initials. The Menu button opens a menu with 3 sample items. On a phone, a product opens the sheet of `navigation/bottom-sheet`.
- The sketch adds the title "Chats". The source shows no title on this screen.
- The answers in the sketch are samples. Each chat gives 2 answers in turn, 1400 ms after a message. This time is no motion value.
- Keep these parts when the look changes: the list beside the chat from 600 px, one line for each part of a row, the marks and their corners, the message field at the foot, and the "Row opens" value.
