# Starter prompts

Captured: 2026-12-01, recorded by an agent
Best for: an assistant in a business tool, where a new person does not know what to ask. An empty conversation shows some example questions about the person's own data, and one click asks one of them.
Row opens: no rows. A click on an example question sends it in place. This is the designer's choice, because the capture did not click a question.
Related: `communication/assistant-page` and `communication/assistant-dock` are the 2 places of these questions. Each of the 2 owns the states from the click on a question to the answer, and draws the real questions. `communication/message-box` is the field where the person writes, and this sketch draws it as a plain box.

## States

- `row`: a wide page with the field in the middle. Below the field, one muted line says "Try one of these examples:". Below the line, 4 example questions stand in one centred row. Each question is a pale chip with an icon before its words. Opens on: the full page of the assistant with an empty conversation.
- `column`: a small window. One greeting line with the name of the person is at the bottom of the body. Below it, 5 example questions stand in a column at the left edge, directly above the field. Opens on: the small window of the assistant with an empty conversation.
- `prompt-clicked`: the example questions and the line above them are gone. The question shows as the message of the person at the right, and the answer comes below it at the left. The field stays. The source shows no such state, because the capture sent no question. The sketch draws this state, and the answer is a plain box. Opens on: a click on an example question.

## Transitions

- `row` or `column` to `prompt-clicked`. Trigger: a click on an example question, or Enter on it. Moves: the questions go, and the message of the person shows at once. 0 ms, none. estimated. The capture did not click a question.

## Hard cases

- Narrow screen: the row wraps to more lines and stays centred. No chip is cut, and the page does not scroll sideways.
- Long question: the chip gets a second line in the column, and the icon stays at the first line.
- A person without the right for an action, such as "Add a team member": the list leaves that question out. A question that fails teaches nothing.
- A conversation with a message: the example questions do not show. They are a start, and they do not come back in the same conversation.
- Keyboard: each question is a button. In the row, the Tab key goes to the field first. In the column, it goes to the questions first, because they are above the field.
- Screen reader: the line above the questions is the name of the group. After a click, the focus goes to the question that was sent.

## Notes

- Each example is a real question or command that the assistant can do now, in the words of the person, such as "Show unpaid invoices". It is not a topic name.
- The first question is always "Show what the assistant can do". It answers the question that each new person has.
- One question leads out of the assistant to human support. It is the last one in the row.
- The icon of a chip says the kind of the result: the mark of the assistant, a document, a person, a help mark.
- The page shows 4 questions and the window shows 5. In the source, 2 of the 4 questions changed between 2 visits of the page, and the first one and the last one stayed.
- Form `row`: use it on a wide page, where the field is the centre and the questions are a quiet offer below it.
- Form `column`: use it in a small window. The questions stand directly above the field, so the pointer is near the field after a click.
- The chips have less weight than the field: a wash, small text and no outline. The field stays the main control.
- Local components: `sketch-chip soft` is the pale chip of an example question. The chip is 32 px high, and a clear area makes its target 44 px. Glyphs: `prompt`, `document`.
- Parts of the source that the sketch leaves out: the name of the source's assistant and the words of its example questions.
