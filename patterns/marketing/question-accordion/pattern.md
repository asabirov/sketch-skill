# Question accordion

Captured: 2026-12-01, recorded by an agent
Best for: a visitor reads a list of 6 to 15 questions and opens only the answers that the visitor needs.
Platforms: web
Row opens: in place. A question opens its answer below it.
Patterns: none
Related: `marketing/pricing-feature-matrix` opens groups of table rows in the same way. `communication/channels` opens levels of a tree. `data/fact-cards` shows short facts with no control.

A narrow column of questions is below a title. Each question is a row that opens its answer in place.

## States

- `closed`: a title in the middle, then one narrow column of 6 questions. A rule is above each question and below the last question. A question is one row with its text at the start and a chevron down at the end. No answer is open. Opens on: page load, or a click on each open question.
- `faq-open`: the first question is open. Its chevron points up, and its answer is below it in muted text. Opens on: the first question.
- `faq-open-2`: the first and the second question are open together. Opens on: the second question while the first question is open.
- `second-open`: only the second question is open. The source shows no such state. The agent drew it from the 2 states before it. Opens on: the first question while the 2 questions are open.

## Transitions

- Answer closed to open, and back. Trigger: click on the question. Moves: the answer grows down from the question, and it closes up to the question. grid-template-rows: 300 ms, cubic-bezier(0, 0, 0.2, 1). measured.
- The chevron turns over 300 ms, cubic-bezier(0.4, 0, 0.2, 1). measured. In the source the 2 lines of the chevron turn. In the sketch the icon turns.

## Hard cases

- Layout shift: an open answer moves the questions below it down. This is the purpose of the control. The question, its chevron and the column do not move.
- More than one open: an open answer stays open when the visitor opens a second question.
- Long question: the text wraps to 2 lines, and the chevron stays in the middle of the row height.
- Small button: on some pages of the source a small soft button "See all questions" is below the title. It opens the page of all questions.
- Round chevron: one page of the source draws the chevron in a round button. The row works in the same way.
- Narrow screen: the column takes the full width. The agent drew this, because the capture has no phone picture of this section.
- Keyboard: each question is a button in a heading. A closed answer takes no focus, and a screen reader does not read it.
- Reduced motion: an answer opens and closes at once.
- Slow network and errors: the section loads with the page. The source shows no loading state and no error state.

## Notes

- Make the whole row the control, not only the chevron.
- Keep an answer to one short paragraph. A long answer is a link to a help page.
- The row is the kit class `sketch-disclosure`: one button with the label and a chevron, and the part below it opens in place.
- The record is in the category `content`, because the same list is on product pages and on the pricing page.
- The words, the names and the numbers are sample content. The pictures of the source are not in the sketch.
