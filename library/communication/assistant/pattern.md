# Assistant

Captured: 2026-12-01, recorded by an agent
Best for: a business tool with an assistant that answers questions about the person's own data and does commands. One conversation shows as a full page for long work, and as a small window on each other page for a short question.
Row opens: on the record's own page. A row of the past conversations opens that conversation on the page of the assistant, in the place of the open one. The source shows no row, so this is the designer's choice.
Related: `communication/message-box` is the field where the person writes. `layouts/app-frame` holds the assistant button on each page and the link to the page of the assistant. `communication/support-widget` is a window where a person of the support team answers. `communication/conversation-pane` shows the conversations in a list beside the open one, at all times.

## States

One file holds the full flow. The page, the past conversations and the small window are one assistant with one conversation. A question, its answer and the list of past conversations stay the same from state to state. Each state of the page below is for a narrow screen. From 1000 px, the page has a wide layout: the past conversations are a side list at the left, 300 px wide, that stays open. It has the search field and one row for each conversation, and the open conversation has a wash. The history button is gone. The column of the conversation is at the right of the list and takes up to 1040 px, so a table has room for its columns. The field of an empty page is 720 px wide. A click on a row opens that conversation in the column. The `history`, `history-filtered` and `history-empty` states show this list in place of the popover.

- `empty`: the page has no title. A history button is at the top left. A pale "Beta" badge and a button that makes the page a window are at the top right. In the middle of the page, a heading asks where to start. Below it, the field is one frame with an attach button, the input and a round send button with an arrow up. Below the field, one muted line and 5 example questions. The field has the focus. Opens on: the link of the assistant, the button "New conversation", and the button "Open as a page" of an empty window.
- `thinking`: the heading and the example questions are gone. The question is the message of the person at the right, and the field is at the foot of the page. Below the question, the steps of the work show one after one. A done step has a check. The step that runs has a still mark. The send button is a stop button. Opens on: a click on an example question, the Enter key in the field, the send button, and the button "Try again".
- `answering`: the steps are gone. The answer comes in word by word below the question, with a caret at its end. The send button is a stop button. Opens on: the last step of the work ends.
- `answered`: the full answer is below the question. When the answer has data, a table or a picture stands below the text at the full width of the column. When the answer has an action, a button stands below it. The send button is back. A button "New conversation" stands next to the history button. Opens on: the last word of the answer, and the stop button.
- `error`: the question is at the top, and an error block with a thick frame is below it. A warning icon and a bold line name what the assistant did not get. The steps of the work show below it, with a cross at the step that failed. One line says that the question is kept and that the data did not change. The button "Try again" sends the question once more. The button "Change the question" puts the question back in the field. Opens on: a step of the work fails. The sketch reaches this state from the example question "Show the report for last week", and the second try gives the answer.
- `long`: a conversation of 5 questions and answers reads from the top. The column of messages scrolls, and the field stays at the foot of the page. Each answer keeps its table, its picture and its button. Opens on: a conversation that grew over more than 3 turns.
- `history`: a small list is below the history button, over the page, and the button has a wash. Its first line is a search field. Below it, each row has the title of a conversation and its date. The open conversation has a wash. The focus is in the search field. Opens on: a click on the history button.
- `history-filtered`: the search field has a word, and the list shows only the conversations with that word in the title. When no title has the word, one muted line says so. Opens on: text in the search field.
- `history-empty`: the list has the search field and one muted line: "No recent conversations". Opens on: a click on the history button, for a person with no past conversation.
- `launcher`: a page of the product with the assistant button at the bottom right. The button is a square with round corners, and it has the mark of the assistant. Opens on: each page of the product, the minimise button of the window, and the Escape key in the window.
- `window`: a small window at the bottom right, over the page of the product. Its head has the name of the conversation, the "Beta" badge, a button that opens the full page and a minimise button. The body has the heading and the 5 example questions in a column, and the field is at the foot. Opens on: a click on the assistant button, and the button "Make the page a window" of an empty page.
- `window-conversation`: the same window with the open conversation. The head has the first question as the name. The messages scroll, and the field stays at the foot. A table of an answer keeps its rows, with the amount at the right. Opens on: a question in the window, and the button "Make the page a window" of a page with a conversation.

## Transitions

Each motion with a name is a motion of the kit's motion library. With reduced motion, each change shows at once, and the answer shows in one piece.

- `empty` to `thinking`. Trigger: a click on an example question, the Enter key or the send button. Moves: the send button plays `push`. The message of the person settles with `layout`. The heading and the examples go at once, and the field settles at the foot with `layout`. A click on an example sends it with no second step. estimated.
- `thinking`. Trigger: each step of the work starts. Moves: the new step settles with `layout`. The mark of the step that runs settles with `layout` once and stays still. estimated. The sketch shows each step for 650 ms. That time is a sample load time, and it is not a motion value.
- `thinking` to `answering`. Trigger: the last step ends. Moves: the steps go at once. Each word of the answer comes in with `open`. The sketch adds one word each 45 ms, as a sample load time. estimated.
- `answering` to `answered`. Trigger: the last word. Moves: the caret goes. The table or the picture settles with `layout`, and then the action button settles with `layout`, 120 ms later. estimated.
- `thinking` to `error`. Trigger: a step fails. Moves: the error block settles with `layout`. estimated.
- `error` to `thinking`. Trigger: the button "Try again". Moves: the error block goes at once, and the first step settles with `layout`. estimated.
- `answered` to `thinking`. Trigger: a second question. Moves: the same motions as the first question. The new message comes in below the last answer, and the column scrolls to it. estimated.
- `thinking` or `answering` to `answered`. Trigger: the stop button. Moves: the text that came stays, and one muted line says that the person stopped the answer, at once. 0 ms, none. estimated.
- Each state of the page to `history`. Trigger: a click on the history button. Moves: the list shows with `open`, and the focus goes to the search field. estimated. The frame of the question field goes from its focus look to its rest look, because the field loses the focus (border-color 200 ms, ease-in-out). measured.
- `history` to `history-filtered`. Trigger: each typed letter. Moves: the rows that do not match go at once. 0 ms, none. estimated.
- A page that crosses 1000 px. Trigger: a change of the width of the window. Moves: the past conversations change at once between the popover and the side list, and the popover is closed. 0 ms, none. estimated.
- `history` to the state before. Trigger: the Escape key, a click outside, or a second click on the button. Moves: the list goes with `close`. estimated.
- `history` to `answered` or `long`. Trigger: a click on a row. Moves: the list goes at once, and the conversation of the row settles with `layout`. estimated.
- `launcher` to `window` or `window-conversation`. Trigger: a click on the assistant button. Moves: the window fades in and rises (opacity 200 ms, ease, and transform 200 ms, ease), and the assistant button gets smaller until it is gone (transform 400 ms, cubic-bezier(0.5, 0, 0.3, 1)). measured.
- `window` or `window-conversation` to `launcher`. Trigger: the minimise button, or the Escape key. Moves: the window goes with `dismiss`, and then the assistant button shows with `open`. estimated. The capture did not close the window.
- A state of the page to `window` or `window-conversation`, and back. Trigger: the button "Make the page a window", or the button "Open as a page". Moves: the conversation settles in its new frame with `layout`. estimated. The capture did not click these buttons.

## Hard cases

- Wide screen: a page that is one narrow column has large empty areas at its sides. The owner marked them on a laptop width. So from 1000 px the side list takes the left area, and the column takes the rest. The small window does not change, and it has no side list.
- Narrow screen: on the page, the heading wraps and the example questions wrap to more lines. The small window takes the width of the screen, with a strip of the page above it.
- Long work: a table needs the full width of the column. This is the reason for the page, and the window has a button that opens it.
- A long conversation: the column of messages scrolls, and the field stays at the foot, so the person can write from each place of the conversation.
- Slow answer: the steps tell the person what the assistant does now. The field stays usable for text, and the send button is a stop button until the answer ends.
- A stopped answer: the text that came stays, and the table, the picture and the action button do not show, because the answer is not complete.
- An error: the block names the step that failed and says what is safe. The person does not type the question again.
- A second error in one conversation: only the last error has its 2 buttons. An earlier error keeps its text.
- A question while the past conversations are open: a click outside the list closes it first.
- A conversation that the person leaves while an answer comes: the answer stops, and the conversation shows it as stopped when the person opens it again.
- Empty field: the Enter key and the send button do nothing.
- Keyboard: the page opens with the focus in the field. The Enter key sends the question. In the past conversations, the Arrow Down key and the Arrow Up key go from the search field through the rows. The Escape key closes the list first, and then it minimises the window.
- Screen reader: the conversation is a live region, so a question and an answer are read when they show. The answer has `aria-busy` while it comes. The history button says if the list is open.
- Reduced motion: no message slides. The answer shows in one piece after one load time.
- The address: each state has its own address, so a reviewer can open it. A state that opens from its address shows a sample at rest, and it starts no load.

## Notes

- The owner asked for one flow in round `rev_8b8c32be5ec2`. This pattern holds what the 3 patterns for the page, the small window and the past conversations of the assistant held before.
- The message of the person settles with `layout`, a calm motion with no overshoot. The owner asked for a calm motion after the spring of `move-in` passed its endpoint.
- The owner found the error state empty. The error block now names the failure, shows the step that failed, says what is safe and gives 2 ways on.
- The empty page is almost empty for a reason. The heading, the field and the examples are the 3 things that a new person needs, in the order in which the eye reads them.
- The heading is a question to the person, not the name of the feature.
- Each example is a real question or command that the assistant can do now, in the words of the person. The first one is always "Show what the assistant can do".
- The icon of a chip says the kind of the result: the mark of the assistant, a document, a person, a chart.
- The field is in the middle of an empty page and at the foot of a page with a message. An empty conversation has nothing above the field to read.
- The word "Beta" sets the right level of trust for the answers.
- The attach button opens the file window of the system. It opens no menu.
- The owner marked the empty areas at the left and the right of the page at a laptop width in round `rev_f0aa489babfa`. The side list uses the left area. The past conversations are a place that a person goes back to, so they stay open when there is room.
- The window has no history button. The past conversations need the page, and the window has a button that opens it.
- The steps of the work, the stop button, the stopped answer and the second button of the error are the designer's choices, because the capture sent no question.
- Local components: `sketch-chip soft` is the pale chip of an example question. `sketch-badge soft` is the "Beta" badge. `sketch-icon-button soft` is the round send button. `sketch-input-group` with `sketch-addon` is the field with the attach button before the input. The list of past conversations and the error block are local frames. Glyphs: `prompt`, `collapse`, `expand`, `history`, `arrow-up`, `stop`, `document`, `chart`.
- A motion that repeats, such as the mark of a step that runs, is a proposal for a later kit issue.
- Parts of the source that the sketch leaves out: the side list of the product, the name of the source's assistant and its example questions.
