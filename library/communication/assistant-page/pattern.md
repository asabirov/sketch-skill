# Assistant page

Captured: 2026-12-01, recorded by an agent
Best for: a business tool with an assistant that answers questions about the person's own data and does commands. The assistant has its own page for long work, and the empty page gives the person one clear place to start.
Row opens: no rows. The page holds one conversation.
Related: the example questions are a part of this page, and this page holds their rules. A click on one starts the states that this page owns. `communication/message-box` is the field where the person writes. `layouts/app-frame` holds the link to this page.
Opens: `communication/assistant-history`. The history button at the top left opens the past conversations.
Opens: `communication/assistant-dock`. The button at the top right shows the same conversation as a small window on the page before.

## States

- `empty`: the page has no title and no search field. A history button is at the top left. A pale "Beta" badge and a button that makes the page a window are at the top right. In the middle of the page, a heading asks where to start. Below it, the field is one frame with an attach button, the input and a round send button with an arrow up. Below the field, one muted line and 5 example questions in one row. The field has the focus. Opens on: the link of the assistant in the side list, and the button in the head of the small window.
- `asking`: the heading, the muted line and the example questions are gone. The question shows as the message of the person at the right, at the top of a column of text. Below it, one muted line says that the assistant is asking the data. The field is at the foot of the page, and it is empty. The source shows no such state, because the capture sent no question. The sketch draws this state. Opens on: a click on an example question, or Enter in the field.
- `answering`: the answer streams in below the question, at the left. The muted line is gone. The answer is the first sentence of the answer, and the rest comes in the next state. Opens on: the assistant reaches the data. The sketch shows this state 700 ms after `asking`, as a sample load time.
- `answer-action`: the full answer is below the question. When the answer has an action, a button stands below the text, and the block of the person's own data stands above it at the full width of the column. The button opens the result. Opens on: the answer of the assistant. The sketch shows this state 900 ms after `answering`.
- `error`: the question is at the top, and an error box is below it. The box says that the assistant cannot reach the data, and a button below it says to try again. The button sends the question once more. Opens on: the assistant cannot reach the data. The sketch reaches this state from the example question "Show the report for last week".
- `history`: a long conversation of many questions and answers reads from the top, and the field is at the foot of the page. The answers that have an action keep their button, and the answers with data keep their block. The column of messages scrolls, and the field stays. Opens on: a conversation that grew over many turns. The source shows no such state. The sketch draws this state.
- `history-open`: a small list window is below the history button, and the button has a wash. The sketch draws the list as a plain box with the name `communication/assistant-history`. The page behind it does not change. The sketch draws the page of the state `empty` behind the list. Opens on: a click on the history button.
- `window-open`: the page of the assistant is gone. A page of the product shows, with the same conversation as a small window at the bottom right. The sketch draws the window as a plain box with the name `communication/assistant-dock`. One button in the window opens the page again. The source shows no such state, because the capture did not click the button. The sketch draws this state. Opens on: the button "Make the page a window".

## Transitions

- `empty` to `asking`. Trigger: a click on an example question, or Enter in the field. Moves: the heading and the questions go, the question shows as a message, and the field goes to the foot of the page, all at once. A click sends the question with no second step. 0 ms, none. estimated. The capture did not click a question.
- `asking` to `answering`. Trigger: the assistant reaches the data. Moves: the muted line goes, and the first sentence of the answer shows at once. 0 ms, none. estimated. The sketch waits 700 ms for it. That time is a sample load time, and it is not a motion value.
- `answering` to `answer-action`. Trigger: the rest of the answer comes. Moves: the rest of the answer shows, with its action and its data block when the answer has them, at once. 0 ms, none. estimated. The sketch waits 900 ms for it.
- `asking` to `error`. Trigger: the assistant cannot reach the data. Moves: the error box and the try-again button show at once. 0 ms, none. estimated.
- `error` to `asking`. Trigger: a click on the try-again button. Moves: the error box goes, and the muted line shows again, at once. 0 ms, none. estimated.
- `answer-action` to `asking`. Trigger: a second question. Moves: the new question shows as a message, and the field empties, at once. 0 ms, none. estimated. A product puts the new question below the last answer, and the conversation grows into `history`.
- Each state of the page to `history-open`. Trigger: a click on the history button. Moves: the list window shows at once. 0 ms, none. estimated. `communication/assistant-history` has the measured change of the field frame. A motion for the window is a proposal for a round of its own.
- `history-open` to the state before. Trigger: the Escape key, a click outside, or a second click on the button. Moves: the list window goes at once. 0 ms, none. estimated.
- Each state of the page to `window-open`. Trigger: the button "Make the page a window". Moves: the page goes, and the page of the product shows with the window, at once. 0 ms, none. estimated. The capture did not click the button, so the source motion is not known. A motion for this change is a proposal for a round of its own.
- `window-open` to the state before. Trigger: the button "Open as a page" of the window. Moves: the page shows at once. 0 ms, none. estimated.

## Hard cases

- Narrow screen: the heading wraps and stays centred. The field takes the full width, and the example questions wrap to more lines.
- Long work: the conversation needs the full width for tables and lists. This is the reason for a page, and the small window has a button that opens it.
- A long history: the column of messages scrolls, and the field stays at the foot, so the person can write from any place in the history.
- A person who comes for an old answer: the history button is the only control at the top left, so the person finds it without a search.
- Slow answer: the field stays usable, and the send button becomes a stop button. estimated. The capture sent no question.
- An error: the error box names the cause and gives one button that sends the question again. The person does not need to type it again.
- Keyboard: the page opens with the focus in the field. Enter sends the question. The Tab key goes to the example questions next.
- Empty field: Enter and the send button do nothing.
- A click on a question while an answer loads: the sketch starts the new question and drops the old wait.
- Screen reader: the conversation is a live region, so the question and the answer are read when they show.

## Notes

- The page is almost empty for a reason. The heading, the field and the examples are the 3 things that a new person needs, in the order in which the eye reads them.
- The heading is a question or an offer to the person, not the name of the feature.
- Each example is a real question or command that the assistant can do now, in the words of the person. It is not a topic name.
- The first question is always "Show what the assistant can do". It answers the question that each new person has. One question leads out to human support, and it is the last one.
- The icon of a chip says the kind of the result: the mark of the assistant, a document, a person, a help mark.
- The field is in the middle of the page at the start, not at the bottom. An empty conversation has nothing above the field to read.
- The page and the small window are one conversation. The button at the top right moves it to the window, and the button of the window moves it back.
- The word "Beta" at the top right sets the right level of trust for the answers.
- The attach button opens the file window of the system. It opens no menu.
- This page owns the states that go across its parts: the click on a question, the question as a message, the answer, the action of the answer, the error, and the long history. A click sends at once.
- The field is in the middle of an empty page and at the foot of a page with a message. This is the designer's choice, because the capture sent no question.
- The list of past conversations and the small window have their own patterns. The states `history-open` and `window-open` show only where the 2 buttons lead.
- Local components: `sketch-chip soft` is the pale chip of an example question. `sketch-badge soft` is the "Beta" badge. `sketch-icon-button soft` is the round send button. `sketch-input-group` with `sketch-addon` is the field with the attach button before the input. Glyphs: `prompt`, `collapse`, `expand`, `history`, `arrow-up`, `document`, `chart`.
- Parts of the source that the sketch leaves out: the side list of the product, the name of the source's assistant and its example questions.
