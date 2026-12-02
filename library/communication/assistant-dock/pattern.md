# Assistant dock

Captured: 2026-12-01, recorded by an agent
Best for: a business tool with an assistant that answers questions about the person's own data. The assistant is a small window on each page, so a question does not take the person away from the page.
Row opens: no rows. The assistant holds a talk, and it holds no records.
Related: `communication/assistant-page` is the full page of the same assistant, for long work. `communication/starter-prompts` are the example questions and hold their rules. `communication/assistant-history` is the list of past conversations of the full page. `communication/message-box` is the field where a person writes. This sketch draws the field as one frame with an attach button and a send button. `layouts/app-frame` holds the assistant button on each page and the link to the full page.

## States

- `launcher`: a page of the product with the assistant button at the bottom right. The button is a square with round corners, and it has the mark of the assistant. The button stays at that place on each page. Opens on: each page of the product, and the minimise button of the window.
- `dock-open`: a small window at the bottom right, over the page. Its head has the name of the conversation, a pale "Beta" badge, a button that opens the full page and a minimise button. The body has one greeting line and a column of 5 example questions, at the bottom of the body. Each example is a pale chip with an icon. The field is at the foot. It is one frame with an attach button, the input and a round send button with an arrow up. The assistant button is not on the screen. Opens on: a click on the assistant button.
- `asked`: the window with the question of the person at the right, and the answer below it at the left. The answer has text and a block with the person's own data. The example questions are gone. Drawn by the agent, because the capture sent no question. Opens on: a click on an example question, or Enter in the field.

## Transitions

- `launcher` to `dock-open`. Trigger: a click on the assistant button. Moves: the window goes from clear to solid and from hidden to visible, and it moves to its place (opacity 200 ms, ease. visibility 200 ms, ease-out. transform 200 ms, ease). measured. The start place of the window is estimated, because the capture read the timing and not the frames.
- `launcher` to `dock-open`. Trigger: the same click. Moves: the assistant button gets smaller until it is gone (transform 400 ms, cubic-bezier(0.5, 0, 0.3, 1)). measured duration and easing. The movement is estimated.
- `dock-open` or `asked` to `launcher`. Trigger: the minimise button, or Escape. Moves: the window goes and the assistant button shows at once. 0 ms, none. estimated. The capture did not close the window.
- `dock-open` to `asked`. Trigger: a click on an example question, or Enter in the field. Moves: the question and the answer show at once. 0 ms, none. estimated.
- `dock-open` or `asked` to the full page. Trigger: the button in the head. Moves: the screen changes at once to `communication/assistant-page`. 0 ms, none. estimated. The sketch shows a message.

## Hard cases

- Narrow screen: the window takes the full width and almost the full height. The button that opens the full page stays.
- A page with its own controls at the bottom right: the assistant button lies over the page, so the page keeps a free space at the end of each list.
- Slow answer: the answer shows as text that grows. The field stays usable, and the send button becomes a stop button.
- No data for an answer: the assistant says what it did not find, and it gives one example of a question that it can answer.
- Reduced motion: the window and the assistant button show and go at once.

## Notes

- The example questions are real questions about the person's data. They show what the assistant can do, and one click sends one.
- The window and the full page are one talk. The button in the head moves the same talk between the two sizes.
- The word "Beta" next to the name sets the right level of trust for the answers.
- The full page is its own pattern, `communication/assistant-page`. This sketch no longer has the state `page`.
- What moves: nothing. The window lies over the page, and the page below it stays in its place.
- Local components: `sketch-chip soft` is the pale chip of an example question. `sketch-badge soft` is the "Beta" badge. `sketch-icon-button soft` is the round send button. `sketch-input-group` with `sketch-addon` is the field with the attach button before the input. Glyphs: `prompt`, `expand`, `arrow-up`, `document`.
- Parts of the source that the sketch leaves out: the name of the source's assistant and its example questions.
