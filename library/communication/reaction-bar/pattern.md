# Reaction bar

Captured: 2026-11-20, recorded by an agent. An agent split this part from the library record on 2026-12-01.
Best for: a product where a member answers a post or a comment with one mark, and sees which marks other members gave, without a new comment.
Row opens: no rows. A reaction changes its chip in place, and the picker opens at its button.
Related: `communication/doom-scrolling-feed` is the library pattern that this part comes from. It draws the reaction picker. `communication/comment-thread` shows the same chips in the foot line of a comment. `communication/vote-control` gives one kind of mark and sorts the comments by it.

## States

- `bar`: one chip for each kind of reaction, with its emoji and the count of the members. After the last chip, a button with a face adds a reaction. Opens on: the page loads.
- `reacted`: the first chip is filled, and its count is 1 more. Opens on: a click on a chip. A second click takes the reaction back.
- `picker-open`: the reaction picker shows at the add button. It is a plain box. Opens on: a click on the add button.
- `reaction-added`: a new filled chip with the count 1 stands after the last chip, and the add button stands after it. Opens on: a choice in the picker.

## Transitions

- `bar` to `reacted`, and back. Trigger: a click on a chip. Moves: the chip fills and its count changes at once. 0 ms, none. estimated. The library record has no value for the chip.
- `bar` to `picker-open`. Trigger: a click on the add button. Moves: the picker shows. Its values are in `communication/doom-scrolling-feed`.
- `picker-open` to `reaction-added`. Trigger: a choice in the picker. Moves: the new chip shows at once after the last chip, and the add button moves one chip to the right. 0 ms, none. estimated.

## Hard cases

- Many kinds of reaction: the chips wrap to a second line, and the add button stays after the last chip.
- The last member takes a reaction back: the chip goes, and the chips after it move to the left.
- No reaction: the comment thread of the library shows no chip, and its add button is in the author line of the comment.
- Narrow screen: each chip is 32 px high with a target of 44 px.

## Notes

- A chip is a button. It shows the reaction of the reader with a fill, so one look says what the reader gave.
- The count has digits of one width, so a reaction does not change the width of its chip.
- A new kind of reaction makes a new chip, and the add button moves one chip to the right. The source does the same. It is the one move in this pattern.
- The sketch has one ink, so each emoji is grey. The name of the emoji is in the label of the chip.
- In the sketch, the picker is a plain box with one sample button, "Choose Party". The button is a part of the sketch only.
