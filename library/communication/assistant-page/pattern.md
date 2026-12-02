# Assistant page

Captured: 2026-12-01, recorded by an agent
Best for: a business tool with an assistant that answers questions about the person's own data and does commands. The assistant has its own page for long work, and the empty page gives the person one clear place to start.
Row opens: no rows. The page holds one conversation.
Related: `communication/assistant-dock` is the same assistant as a small window on each other page. `communication/starter-prompts` are the example questions and hold their rules. `communication/assistant-history` is the list of past conversations behind the history button. `communication/message-box` is the field where the person writes. `layouts/app-frame` holds the link to this page.

## States

- `start`: the page has no title and no search field. A history button is at the top left. A pale "Beta" badge and a button that makes the page a window are at the top right. In the middle of the page, a heading asks where to start. Below it, the field is one frame with an attach button, the input and a round send button with an arrow up. Below the field, one muted line and 4 example questions in one row. The field has the focus. Opens on: the link of the assistant in the side list, and the button in the head of the small window.
- `second-visit`: the same page with a different heading and 2 different example questions in the middle of the row. The first question and the last question are the same. Opens on: a later visit of the page.

## Transitions

- `start` to `second-visit`. Trigger: a new visit of the page. Moves: nothing moves. The page shows the new words when it opens. 0 ms, none. estimated.
- A question that is sent: the capture sent no question, so this record has no state with an answer and no value for it.

## Hard cases

- Narrow screen: the heading wraps and stays centred. The field takes the full width, and the example questions wrap to more lines.
- Long work: the conversation needs the full width for tables and lists. This is the reason for a page, and the small window has a button that opens it.
- A person who comes for an old answer: the history button is the only control at the top left, so the person finds it without a search.
- Slow answer: the field stays usable, and the send button becomes a stop button. estimated. The capture sent no question.
- Keyboard: the page opens with the focus in the field. Enter sends the question. The Tab key goes to the example questions next.

## Notes

- The page is almost empty for a reason. The heading, the field and the examples are the 3 things that a new person needs, in the order in which the eye reads them.
- The heading is a question or an offer to the person, not the name of the feature. It changes between visits, so the page does not look like a fixed form.
- The field is in the middle of the page at the start, not at the bottom. An empty conversation has nothing above the field to read.
- The page and the small window are one conversation. The button at the top right moves it to the window, and the button of the window moves it back.
- The word "Beta" at the top right sets the right level of trust for the answers.
- The attach button opens the file window of the system. It opens no menu.
- The history button and the example questions have their own patterns. In this sketch, the history button shows a message, and a question that is sent shows a message.
- Local components: `sketch-chip soft` is the pale chip of an example question. `sketch-badge soft` is the "Beta" badge. `sketch-icon-button soft` is the round send button. `sketch-input-group` with `sketch-addon` is the field with the attach button before the input. Glyphs: `prompt`, `collapse`, `history`, `arrow-up`, `document`, `chart`.
- Parts of the source that the sketch leaves out: the side list of the product, the name of the source's assistant and its example questions.
