# Accepted answer

Captured: 2026-12-01, recorded by an agent
Best for: a question forum where one comment is the accepted answer, and a reader who scrolls the thread finds that comment at once.
Row opens: no rows. The answer is a comment in its place in the thread.
Related: `communication/comment-thread` is the library pattern of the thread that holds the answer. `communication/comment-row` draws the author line and the text of the comment. `communication/answer-excerpt` and `communication/answered-mark` lead to this comment. `communication/vote-control` and `communication/reaction-bar` draw the marks after the badge.

## States

- `answer`: the thread of the accepted answer has a thicker frame than each other thread. The foot line of the comment starts with a badge: a check icon and the words "Marked as answer". After the badge come the votes and the reactions, and the count of the replies is at the right. The replies stand in the same frame, on a pale ground. Opens on: the page of a question with an accepted answer.

## Transitions

- No state change. The frame has no animation and no transition after the jump to the answer. measured.

## Hard cases

- Narrow screen: the badge has its own line, and the votes, the reactions and the count of the replies stand below it.
- The answer is far down the page: `communication/answer-excerpt` and `communication/answered-mark` lead to it.
- A reader who can mark an answer: the capture has no sign-in. So it shows no control that marks a comment or takes the mark back.
- A second answer: the capture shows one accepted answer for each question.

## Notes

- The answer keeps its place in the order of the thread. The frame and the badge make it easy to find.
- The badge is words with an icon, so the mark does not depend on colour. The source shows the frame and the badge in green.
- The badge stands before the votes. A comment with no mark starts its foot line with the votes.
- Parts of other patterns are plain boxes: the author line and the text, the votes, the reactions and the replies.
- Local components: `sketch-frame strong` is the thicker frame. `sketch-badge soft` with `sketch-badge glyph` is the badge.
