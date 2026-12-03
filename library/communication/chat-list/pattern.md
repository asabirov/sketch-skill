# Phone chat list

Captured: 2026-11-20, recorded by an agent
Best for: a phone app where a person picks one chat from all their chats, or finds a chat by its text.
Row opens: on the record's own page
Related: `communication/chat-list` has a tab bar in place of the Menu button. `communication/chat-list` filters the list with no search screen. The marks on the avatars are the variation avatar-rail.

## States

- `list`: a list of chats. Each row has an avatar, a name, one line of the last message and a time. A Menu button and a Search field are at the bottom. Opens on: the start of the app, or Back.
- `chat`: the page of one chat, with Back and the name. A plain box stands for the rest of the page. Opens on: tap on a row.
- `search`: a search screen with Back, a search field that has the focus, and the rows that match the text. Opens on: tap on the Search field.
- `search-none`: the search screen with one sentence that says no chat matches. Opens on: text that no chat has.
- `empty`: one sentence that says the list has no chats, and a New chat button. Opens on: an account with no chats. The source shows no empty list.

## Transitions

- `list` to `chat`. Trigger: tap on a row. Moves: while the finger is down, the row shrinks to `scale(0.96)` and its `background-color` becomes a soft fill. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured.
- `list` to `chat`. Trigger: the same tap. Moves: the chat comes in from the right with `push-enter`. 300 ms, cubic-bezier(0.23, 1, 0.32, 1). estimated.
- `chat` or `search` to `list`. Trigger: tap on Back. Moves: the list comes in from the left with `back-enter`. 300 ms, cubic-bezier(0.23, 1, 0.32, 1). estimated.
- `list` to `search`. Trigger: tap on the Search field. Moves: the same `push-enter`. 300 ms, the same `cubic-bezier(0.23, 1, 0.32, 1)`. estimated.
- `search` to `search-none`. Trigger: a key. Moves: the rows change at once. This move has no duration.

## Hard cases

- Long text: a last message that is longer than the row ends with an ellipsis. It stays on one line.
- Empty: the source shows no empty list. The `empty` state is drawn.
- No match: the search screen of the source shows the words "No results" and no other control.
- Wide screen: from 736 px, the source keeps the list beside the open chat, and plays no push.
- Reduced motion: the source plays none of these animations. Each screen shows at once.
- Error and slow network: the source shows no such state.

## Notes

- The Search field and the Menu button are at the bottom, where the thumb reaches them. Keep them there when the look changes.
- A row shows only what helps the person choose: who, the last line and when. Keep the row at one line of text for each.
- The whole row is the target. The press feedback starts when the finger goes down, before the chat opens.
- The owner asked in round `rev_0461b7890abe` for no New chat button on the list, and for a cleaner open. The chat comes in with `push-enter` and the list with `back-enter`, and the screen before it leaves at once. 300 ms, cubic-bezier(0.23, 1, 0.32, 1). estimated. The earlier sketch slid both screens at once with a 520 ms spring.
- The sketch leaves out the account button of the source and the marks on the avatars. The marks are in the variation avatar-rail. The Menu button opens the sheet of `navigation/bottom-sheet`.
- The sketch adds the title "Chats". The source shows no title on this screen.
- The page of a chat is not part of this pattern. The sketch draws it as a plain box.

## Variations

### `filter-in-place` — Phone chat list with a filter in place
File: sketch-filter-in-place.html

Best for: a phone app with a short list of chats, where a search finds only chats.

Row opens: on the record's own page

Related: `communication/chat-list` opens a search screen. `communication/chat-list` has a tab bar in place of the Menu button. The marks on the avatars are the variation avatar-rail.

#### States

- `filter-in-place-list`: a list of chats. Each row has an avatar, a name, one line of the last message and a time. A Menu button and a Search field are at the bottom. Opens on: the start of the app, or Back.
- `filter-in-place-chat`: the page of one chat, with Back and the name. A plain box stands for the rest of the page. Opens on: tap on a row.
- `filter-in-place-search`: the same list. The Search field at the bottom has text, and only the rows with that text show. Opens on: a key in the Search field. The source opens a search screen.
- `filter-in-place-search-none`: the list has one sentence that says no chat has this text. Opens on: text that no chat has.
- `filter-in-place-empty`: one sentence that says the list has no chats, and a New chat button. Opens on: an account with no chats. The source shows no empty list.

#### Transitions

- `filter-in-place-list` to `filter-in-place-chat`. Trigger: tap on a row. Moves: while the finger is down, the row shrinks to `scale(0.96)` and its `background-color` becomes a soft fill. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured.
- `filter-in-place-list` to `filter-in-place-chat`. Trigger: the same tap. Moves: the chat comes in from the right with `push-enter`. 300 ms, cubic-bezier(0.23, 1, 0.32, 1). estimated.
- `filter-in-place-chat` to `filter-in-place-list`. Trigger: tap on Back. Moves: the list comes in from the left with `back-enter`. 300 ms, cubic-bezier(0.23, 1, 0.32, 1). estimated.
- `filter-in-place-list` to `filter-in-place-search`. Trigger: a key in the Search field. Moves: the rows change at once. This move has no duration.
- `filter-in-place-search` to `filter-in-place-search-none`. Trigger: a key. Moves: the rows change at once. This move has no duration.

#### Hard Cases

- Long text: a last message that is longer than the row ends with an ellipsis. It stays on one line.
- Empty: the source shows no empty list. The `filter-in-place-empty` state is drawn.
- No match: the list shows one sentence. The Search field keeps its text.
- Wide screen: from 736 px, the source keeps the list beside the open chat, and plays no push.
- Reduced motion: the source plays none of these animations. Each screen shows at once.
- Error and slow network: the source shows no such state.

#### Notes

- The Search field and the Menu button are at the bottom, where the thumb reaches them. Keep them there when the look changes.
- A row shows only what helps the person choose: who, the last line and when. Keep the row at one line of text for each.
- The whole row is the target. The press feedback starts when the finger goes down, before the chat opens.
- The sketch leaves out the account button of the source and the marks on the avatars. The marks are in the variation avatar-rail. The Menu button opens the sheet of `navigation/bottom-sheet`.
- The sketch adds the title "Chats". The source shows no title on this screen.
- The page of a chat is not part of this pattern. The sketch draws it as a plain box.
- The designer drew this pattern from `communication/chat-list`. The source opens a search screen.

### `in-tab-bar` — Phone chat list with a tab bar
File: sketch-in-tab-bar.html

Best for: a phone app with 3 to 5 sections that a person changes between many times a day. One section is the list of chats.

Row opens: on the record's own page

Related: `communication/chat-list` has a Menu button, and its Search field is at the bottom. `communication/chat-list` filters the list with no search screen. The marks on the avatars are the variation avatar-rail.

#### States

- `in-tab-bar-list`: a list of chats. Each row has an avatar, a name, one line of the last message and a time. A Search field is at the top. A tab bar with three sections is at the bottom. Opens on: the start of the app, or Back. The source shows no tab bar.
- `in-tab-bar-chat`: the page of one chat, with Back and the name. A plain box stands for the rest of the page. Opens on: tap on a row.
- `in-tab-bar-search`: a search screen with Back, a search field that has the focus, and the rows that match the text. Opens on: tap on the Search field.
- `in-tab-bar-search-none`: the search screen with one sentence that says no chat matches. Opens on: text that no chat has.
- `in-tab-bar-empty`: one sentence that says the list has no chats, and a New chat button. Opens on: an account with no chats. The source shows no empty list.

#### Transitions

- `in-tab-bar-list` to `in-tab-bar-chat`. Trigger: tap on a row. Moves: while the finger is down, the row shrinks to `scale(0.96)` and its `background-color` becomes a soft fill. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured.
- `in-tab-bar-list` to `in-tab-bar-chat`. Trigger: the same tap. Moves: the chat comes in from the right with `push-enter`. 300 ms, cubic-bezier(0.23, 1, 0.32, 1). estimated.
- `in-tab-bar-chat` or `in-tab-bar-search` to `in-tab-bar-list`. Trigger: tap on Back. Moves: the list comes in from the left with `back-enter`. 300 ms, cubic-bezier(0.23, 1, 0.32, 1). estimated.
- `in-tab-bar-list` to `in-tab-bar-search`. Trigger: tap on the Search field. Moves: the same `push-enter`. 300 ms, the same `cubic-bezier(0.23, 1, 0.32, 1)`. estimated.
- `in-tab-bar-search` to `in-tab-bar-search-none`. Trigger: a key. Moves: the rows change at once. This move has no duration.

#### Hard Cases

- Long text: a last message that is longer than the row ends with an ellipsis. It stays on one line.
- Empty: the source shows no empty list. The `in-tab-bar-empty` state is drawn.
- No match: the search screen of the source shows the words "No results" and no other control.
- Wide screen: from 736 px, the source keeps the list beside the open chat, and plays no push.
- Reduced motion: the source plays none of these animations. Each screen shows at once.
- Error and slow network: the source shows no such state.
- Tab bar: the tab bar does not show on the search screen and on the page of a chat.

#### Notes

- The tab bar is at the bottom, where the thumb reaches it. The Search field moves to the top of the list.
- A row shows only what helps the person choose: who, the last line and when. Keep the row at one line of text for each.
- The whole row is the target. The press feedback starts when the finger goes down, before the chat opens.
- The sketch leaves out the account button of the source and the marks on the avatars. The marks are in the variation avatar-rail.
- The sketch adds the title "Chats". The source shows no title on this screen.
- The page of a chat is not part of this pattern. The sketch draws it as a plain box.
- The designer drew this pattern from `communication/chat-list`. The source shows a Menu button in place of the tab bar, and its Search field is at the bottom.

### `avatar-rail` — Chat list with a rail of avatars
File: sketch-avatar-rail.html

Best for: a wide chat screen where a person knows each chat or bot by its avatar, and a narrow rail of avatars leaves the full width for the open chat. Each mark says which chat is the main one and which chats have new messages. For the owner to confirm.

Row opens: on the record's own page

Related: `communication/chat-list` draws the rows of the list on a narrow screen. `navigation/bottom-sheet` is the sheet that the Menu button opens.

#### States

- `avatar-rail-list`: a wide screen. A narrow rail of avatars stands at the left, one for each chat or bot. The avatar of the main assistant has a star at its bottom right. A plain box stands for the open chat at the right. Opens on: the start of the app on a wide screen.
- `avatar-rail-new-messages`: the avatar of a person with new messages has a dot at its bottom right. The avatar of a group has a count at its top right. Opens on: a new message.
- `avatar-rail-over-limit`: a count of more than 99 shows as "99+". Opens on: the 100th new message.

#### Transitions

- `avatar-rail-list` to `avatar-rail-new-messages`. Trigger: a new message. Moves: the mark shows at once. 0 ms, none. estimated.
- `avatar-rail-new-messages` to `avatar-rail-list`. Trigger: tap on an avatar that has a mark. Moves: while the finger is down, the avatar shrinks to `scale(0.96)` and its `background-color` becomes a soft fill. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured. The mark goes away at once when the chat opens.

#### Hard Cases

- Large count: a count of more than 99 shows as "99+", and the badge becomes wider. This case is drawn.
- Star and dot together: keep the star at the bottom right and the dot or the count at the top right. The sketch shows no avatar with the two marks.
- Narrow screen: below 736 px the rail becomes the full list of `communication/chat-list`. The marks keep their corners.
- Colour: the dot and the count have one accent colour. The star has the colour of the avatar ring.

#### Notes

- Each mark has one meaning and one corner. The star says which chat is the main one. The dot and the count say that messages wait. Keep the two corners when the look changes.
- A dot is enough for one person. A count is for a group, where the number helps the person choose.
- The rail holds one avatar for each chat or bot. A click on an avatar opens the chat, and the mark goes away.
- The sketch leaves out the face picture and the colours. It shows initials.
- This variation takes the marks from the earlier pattern avatar-badges, which this merge removes.
