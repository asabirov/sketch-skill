# Vote control

Captured: 2026-11-20, from public pictures. An agent split this part from the library record on 2026-12-01. The agent recorded the second public page on 2026-12-01.
Best for: a product where members sort the comments of a post by their worth, and a reader gives one vote to a comment or a question.
Row opens: no rows. A vote changes the control in place.
Related: `communication/reply-tree` is the library pattern that this part comes from. `communication/reaction-bar` shows more than one kind of mark for each comment, and it does not sort the comments. `communication/comment-sort` is the control that sorts the comments by their votes.

## States

- `votes`: an up arrow, the points and a down arrow, in the row of actions under a comment. Opens on: the page loads.
- `voted-up`: the up arrow is in a filled circle, and the points are 1 more. Opens on: a click on the up arrow.
- `voted-down`: the down arrow is in a filled circle, and the points are 1 less. Opens on: a click on the down arrow.
- `up-only`: one pill with an up arrow and the count of the votes. It stands at the start of the foot line of a comment, before the reactions. Form `up-only`. Opens on: the page loads.
- `up-only-voted`: the pill is filled, and the count is 1 more. Opens on: a click on the pill. The source shows no such state, because the capture has no sign-in. The agent drew it from the pressed chip of the kit.

## Transitions

- `votes` to `voted-up` or to `voted-down`, and back. Trigger: a click on an arrow. Moves: the arrow fills and the points change at once. 0 ms, none. estimated. The library record has no transition value.
- `up-only` to `up-only-voted`, and back. Trigger: a click on the pill. Moves: the pill fills and the count changes at once. 0 ms, none. estimated. The capture did not vote.

## Hard cases

- A reader with no account: the second public page sends a click on the pill to the sign-in page.
- A vote in the other direction: one click moves the vote from up to down, and the points change by 2.
- Large count: the points keep a fixed width for 2 digits. A larger count makes the control wider.
- Narrow screen: the control keeps its size, and each target is 44 px.

## Notes

- Form `up-only`: use it where a member can only agree, such as a question page. Use the 2 arrows where the product sorts the comments by points.
- The points stand between the 2 arrows, so the control is one group.
- The count has digits of one width, so a vote does not move the parts after the control.
- On hover, the second public page changes the fill and the colour of the pill in 100 ms. The sketch leaves this out, because hover is not a state.
- Parts of other patterns are plain boxes: the comment, the other actions of the row, and the reactions.
