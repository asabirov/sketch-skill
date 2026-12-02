# Answered mark

Captured: 2026-12-01, recorded by an agent
Best for: a question forum where a reader wants to know first if a question has an accepted answer, and who gave it.
Row opens: no rows. The mark takes the reader to the accepted answer on the same page.
Related: `communication/comment-thread` is the library pattern of the comments under the question. It has no state of a thread. `communication/answer-excerpt` shows the start of the answer under the question. `communication/accepted-answer` is the comment that the mark leads to. `communication/sticky-thread-head` shows the mark again when the title is out of view. `communication/thread-closed-note` says that a thread takes no more messages.

## States

- `answered`: under the title of the question, a pill with a check icon and the words "Answered by" with the name of the member. After it, one line says who asked the question and in which category. Opens on: the page of a question with an accepted answer.
- `unanswered`: a mark with the word "Unanswered" and no icon takes the place of the pill. It is not a control. Opens on: the page of a question with no accepted answer.
- `jumped`: the page shows the accepted answer near the top of the window. Opens on: a click on the pill.

## Transitions

- `answered` to `jumped`. Trigger: a click on the pill. Moves: the page scrolls to the accepted answer with the smooth scroll of the browser. About 1500 ms on the long page of the source. The browser sets the time from the distance. measured with a frame timer at 1280, 768 and 390 px. The capture script reads no CSS transition for a scroll, so `transitions.json` has no entry.
- `unanswered` to `answered`. Trigger: the author of the question, or a member of the team, marks a comment as the answer. The capture has no sign-in, so it shows no such change. estimated: the pill shows at once.

## Hard cases

- Narrow screen: the pill has its own line under the title, and the line with the author goes below it.
- Long name: the pill gets wider and stays on one line.
- The reader asks for less motion: the page goes to the answer at once.
- The answer is taken back: the capture does not show it. The mark "Unanswered" is the state of a question with no answer.

## Notes

- The mark stands directly under the title, before the author. A reader who comes from a search sees the state of the question first.
- The pill names the member who gave the answer, and it is the way to the answer. The mark "Unanswered" has no icon and no fill, so the 2 states differ in more than colour.
- The 2 states are 2 different questions in the sketch, so the widths of the marks differ.
- The source shows the pill in green. The sketch has one ink.
- The address of the page does not change after the jump.
- Parts of other patterns are plain boxes: the question, the comments and the accepted answer.
