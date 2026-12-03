# Replies in one level

Captured: 2026-11-20, from public pictures. An agent split this part from the library record on 2026-12-01. The agent read the second public page on 2026-12-01.
Best for: a product where members answer a comment, and each answer stays next to its comment. A reader sees the newest answers first and gets the earlier ones when the talk matters.
Row opens: in place. The earlier replies of a comment open in the list.
Related: `communication/comment-thread` is the library pattern that this part comes from. `communication/reply-tree` is a list where a reply has its own replies. `communication/comment-row` draws the comment above the list. `communication/message-box` draws the field below the list.

## States

- `replies`: the replies of one comment, in one level. A line at the left joins them. A comment with 5 replies shows the control "Show 3 previous replies" and the 2 newest replies. Each reply has a small avatar, the name, a role mark, the age, a more button and the text. Opens on: the page loads.
- `replies-all`: the control is gone, and the 3 earlier replies stand above the 2 newest ones. Opens on: a click on "Show 3 previous replies".
- `no-replies`: a comment with no reply has no list and no line. The reply field stands directly under the comment. Opens on: the page loads with such a comment.

## Transitions

- `replies` to `replies-all`. Trigger: a click on "Show 3 previous replies". Moves: the earlier replies show at once, and the newest replies and the reply field go down. 0 ms, none. measured. The record has only the colour change of the control, 80 ms, which the sketch leaves out.

## Hard cases

- Many replies: the list shows the newest ones and one control with the count of the others. The source loads them in one step.
- Narrow screen: the line and the avatars move nearer to the left edge, and the text keeps its width.
- Slow network: the source keeps the control in its place while the earlier replies load. The capture shows no loading mark there.
- Long reply: the text wraps in the column at the right of the avatar.

## Notes

- The list has one level. A reply to a reply goes to the end of the same list, so the page does not get narrow.
- The earlier replies open above the newest ones. The comment above the list keeps its place, and the parts below go down.
- The line at the left shows which comment the replies belong to. Keep it when the look changes.
- The more button of a reply opens the menu that `communication/comment-row` draws. In the sketch, it shows a note.
- Parts of other patterns are plain boxes: the comment and the reply field.
