# Comment row

Captured: 2026-11-20, from public pictures. An agent split this part from the library record on 2026-12-01. The agent read the second public page on 2026-12-01.
Best for: a product where members write comments on a post or a question, and a reader sees who wrote each comment, when, and with which role.
Row opens: no rows. The comment does not open. Its menu opens at the more button.
Related: `communication/comment-thread` is the library pattern that this part comes from. It draws the row with its replies and its reply field in one box. `communication/reply-list` draws the replies under the row. `communication/reaction-bar` draws the reactions in the foot line. `communication/doom-scrolling-feed` draws the reaction picker. `communication/accepted-answer` is this row with the mark of an answer.

## States

- `row`: one comment in a box. The author line has the avatar, the name and the age at the left. At the right, it has a button that adds a reaction and a more button. The text has the full width of the box. The foot line has the reactions at the left and the count of the replies at the right. The reactions and the replies are plain boxes. Opens on: the page loads.
- `role-mark`: the author line has a role mark after the age, such as "Author" for the person who wrote the post. Form `role-mark`. Opens on: the page loads with a comment of that person.
- `comment-menu`: a menu at the more button with "Copy link", "Quote" and "Report". Opens on: a click on the more button.

## Transitions

- `row` to `comment-menu`, and back. Trigger: a click on the more button, a click outside, or Escape. Moves: the menu shows and goes at once. 0 ms, none. estimated. The library record has no transition value.

## Hard cases

- Long name: the name is cut with an ellipsis, and the age and the buttons keep their place.
- Narrow screen: the row keeps one author line. The role mark stays after the age.
- A reader with no account: the second public page shows the menu with 2 copy actions only, and no button that adds a reaction.
- A comment that was changed: the second public page shows the word "edited" before the more button. The sketch leaves it out.

## Notes

- The 2 buttons stand at the right end of the author line, so a new reaction or a longer text moves no button.
- The count of the replies is words at the right of the foot line, as on the second public page. The library pattern shows a reply icon and a number.
- Form `role-mark`: use it for the author of the post and for a member of the team. The second public page has the marks "Author" and "Maintainer".
- On the second public page, the menu shows a loading mark for a short time before its items. The record has that mark with 1000 ms, linear. The sketch leaves it out.
- Parts of other patterns are plain boxes: the reactions, the replies and the reaction picker.
