# Assistant dock

Captured: 2026-12-01, recorded by an agent
Best for: a business tool with an assistant that answers questions about the person's own data. The assistant is a small window on each page, so a question does not take the person away from the page.
Row opens: no rows. The assistant holds a talk, and it holds no records.
Related: `communication/assistant-page` holds the example questions and their rules. This window draws its own real questions, because a click on one starts the states that this window owns. `communication/message-box` is the field where a person writes. This sketch draws the field as one frame with an attach button and a send button. `communication/assistant-history` is the list of past conversations of the full page. `layouts/app-frame` holds the assistant button on each page and the link to the full page.
Opens: `communication/assistant-page`. The button in the head of the window opens the same conversation as a full page.

## States

- `launcher`: a page of the product with the assistant button at the bottom right. The button is a square with round corners, and it has the mark of the assistant. The button stays at that place on each page. Opens on: each page of the product, and the minimise button of the window.
- `dock-open`: a small window at the bottom right, over the page. Its head has the name of the conversation, a pale "Beta" badge, a button that opens the full page and a minimise button. The body has one greeting line and a column of 5 example questions, at the bottom of the body. Each example is a pale chip with an icon. The field is at the foot. It is one frame with an attach button, the input and a round send button with an arrow up. The assistant button is not on the screen. Opens on: a click on the assistant button.
- `prompt-clicked`: the example questions and the greeting are gone. The question shows as the message of the person at the right. Below it, one muted line says that the assistant writes an answer. The field is empty and stays usable. The source shows no such state, because the capture sent no question. The sketch draws this state. Opens on: a click on an example question, or Enter in the field.
- `answered`: the answer is below the question, at the left. The answer has text and a block with the person's own data. The muted line is gone. The source shows no such state. The sketch draws this state. Opens on: the answer of the assistant.
- `page-open`: the window and the page of the product are gone. The same conversation fills the screen as a full page. The sketch draws that page as a plain box with the name `communication/assistant-page`. One button at the top right makes the page a window again. The source shows no such state, because the capture did not click the button. The sketch draws this state. Opens on: the button "Open as a page" in the head of the window.

## Transitions

- `launcher` to `dock-open`. Trigger: a click on the assistant button. Moves: the window goes from clear to solid and from hidden to visible, and it moves to its place (opacity 200 ms, ease. visibility 200 ms, ease-out. transform 200 ms, ease). measured. The start place of the window is estimated, because the capture read the timing and not the frames.
- `launcher` to `dock-open`. Trigger: the same click. Moves: the assistant button gets smaller until it is gone (transform 400 ms, cubic-bezier(0.5, 0, 0.3, 1)). measured duration and easing. The movement is estimated.
- `dock-open`, `prompt-clicked` or `answered` to `launcher`. Trigger: the minimise button, or Escape. Moves: the window goes and the assistant button shows at once. 0 ms, none. estimated. The capture did not close the window.
- `dock-open` to `prompt-clicked`. Trigger: a click on an example question, or Enter in the field. Moves: the questions and the greeting go, and the question shows as a message at once. A click sends the question with no second step. 0 ms, none. estimated. The capture did not click a question.
- `prompt-clicked` to `answered`. Trigger: the answer of the assistant comes. Moves: the muted line goes, and the answer shows at once. 0 ms, none. estimated. The sketch waits 600 ms for the answer. That time is a sample load time, and it is not a motion value.
- `answered` to `prompt-clicked`. Trigger: a second question. Moves: the new question takes the place of the conversation in the sketch. 0 ms, none. estimated. A product puts the new question below the last answer.
- `dock-open`, `prompt-clicked` or `answered` to `page-open`. Trigger: the button "Open as a page" in the head. Moves: the window and the page of the product go, and the full page shows at once. 0 ms, none. estimated. The capture did not click the button, so the source motion is not known. A motion for this change is a proposal for a round of its own.
- `page-open` to `dock-open`, `prompt-clicked` or `answered`. Trigger: the button "Make the page a window". Moves: the page of the product and the window show at once, in the state before. The window does not play its open motion, because it was open. 0 ms, none. estimated.

## Hard cases

- Narrow screen: the window takes the full width and almost the full height. The button that opens the full page stays.
- A page with its own controls at the bottom right: the assistant button lies over the page, so the page keeps a free space at the end of each list.
- Slow answer: the answer shows as text that grows. The field stays usable, and the send button becomes a stop button.
- No data for an answer: the assistant says what it did not find, and it gives one example of a question that it can answer.
- A click on a question while an answer loads: the sketch starts the new question and drops the old wait.
- Empty field: Enter and the send button do nothing.
- Screen reader: the body of the conversation is a live region, so the question and the answer are read when they show.
- Reduced motion: the window and the assistant button show and go at once.

## Notes

- The example questions are real questions about the person's data. They show what the assistant can do, and one click sends one.
- The window and the full page are one talk. The button in the head moves the same talk between the two sizes.
- The word "Beta" next to the name sets the right level of trust for the answers.
- This window owns the states that go across its parts: the click on a question, the question as a message, and the answer. The click and the message are one state, `prompt-clicked`, because a click sends at once.
- The full page is its own pattern, `communication/assistant-page`. The state `page-open` shows only where the button leads. The full page owns each state of the page.
- What moves: nothing. The window lies over the page, and the page below it stays in its place.
- Local components: `sketch-chip soft` is the pale chip of an example question. `sketch-badge soft` is the "Beta" badge. `sketch-icon-button soft` is the round send button. `sketch-input-group` with `sketch-addon` is the field with the attach button before the input. Glyphs: `prompt`, `expand`, `collapse`, `arrow-up`, `document`.
- Parts of the source that the sketch leaves out: the name of the source's assistant and its example questions.
