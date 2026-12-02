# Assistant history

Captured: 2026-12-01, recorded by an agent
Best for: an assistant where a person starts many short conversations and sometimes needs an old answer again. One button of the assistant page opens the past conversations with a search, and the page keeps its place.
Row opens: on the record's own page. A past conversation opens on the page of the assistant, in the place of the open one. The source shows no row, so this is the designer's choice.
Related: `communication/assistant-page` holds the history button, and its `Opens` line names this pattern. Its state `history-open` shows where this list opens. `communication/conversation-pane` shows the conversations in a list beside the open one, at all times. `communication/chat-list` is a full screen of chats on a phone. `communication/starter-prompts` are the example questions of the page, and this sketch draws them as a plain box.

## States

- `closed`: the page of the assistant with the history button at the top left. The button is an icon of a clock with an arrow. The question field has the focus. Opens on: the page of the assistant, the Escape key, a click outside the list, and a second click on the button.
- `empty`: a small list window below the button, at the left edge of the page. Its first line is a search field with a search icon and the words "Search past conversations". Below a thin line, one muted line says "No recent conversations". The button has a wash. Opens on: a click on the history button, for a person with no past conversation.
- `list`: the same window with 5 past conversations below the search field. Each row has the title of the conversation and its date at the right. The open conversation has a wash. The source shows no list, because the account has no past conversation. The sketch draws this state. Opens on: a click on the history button, for a person with past conversations.
- `filtered`: the search field has a word, and the list shows only the 2 conversations with that word in the title. The source shows no such state. The sketch draws this state. Opens on: text in the search field.

## Transitions

- `closed` to `empty` or `list`. Trigger: a click on the history button. Moves: the list window shows at once, and the focus goes to the search field. 0 ms, none. estimated. The recorder read no transition on the window.
- `closed` to `empty` or `list`. Trigger: the same click. Moves: the frame of the question field goes from its focus look to its rest look, because the field loses the focus (border-color 200 ms, ease-in-out). measured.
- `list` to `filtered`. Trigger: each typed letter. Moves: the rows that do not match go at once. 0 ms, none. estimated.
- `empty`, `list` or `filtered` to `closed`. Trigger: the Escape key, a click outside, or a second click on the button. Moves: the window goes at once. 0 ms, none. estimated. The capture did not close the window.

## Hard cases

- No past conversation: the window still opens and still shows the search field, with "No recent conversations" below it. The button is not disabled, so the person learns what it does.
- No match: the list is empty, and one line says "No conversation has these words". The search field keeps the text.
- Long title: the title wraps to a second line, and the date stays at the right.
- Many conversations: the list scrolls inside the window, and the search field stays at the top.
- Narrow screen: the window keeps its place below the button and is not wider than the screen.
- Keyboard: the focus starts in the search field. The Arrow Down key goes to the first conversation and then to the next one. Enter opens a conversation. Escape closes the window and gives the focus back.
- Reduced motion: the frame of the question field changes at once.

## Notes

- The history is a small window on the button, not a column of the page. The page stays one calm surface for the question, and the old conversations are one click away.
- The search field is the first line and has the focus. A person who opens the history usually looks for one conversation.
- The title of a conversation is its first question in short form. The date is the second fact, and the row has no more.
- The window lies over the page, and nothing below it moves.
- Drawn by the agent: the rows, the mark of the open conversation, the filter and the line for no match. The capture shows only the empty window.
- Local components: `sketch-icon-button soft` is the round send button of the field. `sketch-input-group` with `sketch-addon` is the question field. Glyphs: `history`, `arrow-up`.
- Parts of the source that the sketch leaves out: the side list of the product and the tip that was open below the window in the capture.
