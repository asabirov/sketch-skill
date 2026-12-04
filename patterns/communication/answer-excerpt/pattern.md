# Answer excerpt

Captured: 2026-12-01, recorded by an agent
Best for: a question forum with long threads, where a reader gets the accepted answer directly under the question and does not read each comment.
Row opens: no rows. The link of the box takes the reader to the full answer on the same page.
Related: `communication/comment-thread` is the library pattern of the comments between the question and the answer. `communication/answered-mark` is the mark under the title. `communication/accepted-answer` is the full answer in the thread. `communication/comment-row` draws the question.

## States

- `excerpt`: a box with a pale fill at the foot of the question, in the same frame. Its first line has a check icon, the words "Answered by" with the name, and the date of the answer. Then the start of the answer, and the link "View full answer" with a down arrow. Opens on: the page of a question with an accepted answer.
- `jumped`: the page shows the full answer near the top of the window. Opens on: a click on "View full answer".

## Transitions

- `excerpt` to `jumped`. Trigger: a click on "View full answer". Moves: the page scrolls to the accepted answer with the smooth scroll of the browser. About 1500 ms on the long page of the source. The browser sets the time from the distance. measured with a frame timer at 1280, 768 and 390 px. The capture script reads no CSS transition for a scroll, so `transitions.json` has no entry.

## Hard cases

- No accepted answer: the question has no box at its foot.
- Long answer: the answer of the capture is one line, and the box shows it in full. The capture does not show where the source cuts a long answer.
- Narrow screen: the box keeps its parts in the same order, and the date goes below the name when the line is full.
- The reader asks for less motion: the page goes to the answer at once.

## Notes

- The box is a part of the question, so the reader gets the question and its answer as one unit.
- The box shows the start of the answer with its links and mentions. The link below it says that the thread has more.
- The source shows the box on a pale green fill. The sketch has one ink, so the fill is a pale grey.
- The address of the page does not change after the jump.
- Parts of other patterns are plain boxes: the question, the comments and the accepted answer.
- Local components: `sketch-link` is "View full answer".
