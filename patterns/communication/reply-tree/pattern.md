# Reply tree

Captured: 2026-11-20, from public pictures. An agent took a picture of the public page at 1280 px. An agent split this part from the library record on 2026-12-01. An agent changed it to the app of `prototypes/communication/discussions` on 2026-12-04.
Best for: a product where many members answer one post, and an answer gets its own answers. A reader sees each reply, and a line shows which comment a reply answers.
Row opens: in place. A reply box opens under its comment, and a click on the age of a comment marks that comment.
Related: `communication/message-box` draws the 2 fields of this pattern: the box for a new comment and the reply box. `communication/reaction-bar` draws the reaction chips in the foot line of a comment.

## States

- `tree`: the box for a new comment stands above the comments. It is the message box of `communication/message-box`, in one frame. It has the hint "Add a comment", the attach button at the left and the button "Comment" at the right. "Comment" is off. The comments are a tree, and each reply shows in one level below its comment. A line runs down from the avatar of a comment, at the left of its text and of its replies, and it stops at its last reply. The age of a comment, such as "3 h", is a link to that comment. Each comment shows its reaction chips and the button that adds a reaction. The first comment also has the button "Reply" and "More". Opens on: the page loads.
- `comment-typed`: the box for a new comment has text, and "Comment" is on. This is the state `typed` of `communication/message-box`. Opens on: the first character in the field that is not a space.
- `attach-menu`: a menu with "Files" and "Images" is open at the attach button. This is the state `attach-menu` of `communication/message-box`. Opens on: a click on the attach button.
- `file-attached`: a card with the name of a file and a remove button stands above the field, and "Comment" is on. This is the state `file-attached` of `communication/message-box`. Opens on: a click on "Files" in the menu.
- `reply-form`: the reply box stands under the row of actions of the first comment, above its replies. It is the same message box, with the hint "Write a reply". Its field is one line high. "Cancel" and "Reply" stand at the right, on the line of the attach button. The field has the focus, and "Reply" is off. Opens on: a click on "Reply" in the row of actions.
- `reply-typed`: the reply box has one line of text, and "Reply" is on. Opens on: the first character in the field that is not a space.
- `reply-long`: the reply box has a long text. The field is at its limit of 240 px, and the text scrolls in it. Opens on: a text that is higher than the limit.
- `reply-sent`: the new reply is the first reply of the comment, with the name "You" and the age "now". The reply box is closed. Opens on: a click on "Reply" in the box, or Control with Enter in the field. On a Mac, the keys are Command with Enter.
- `comment-linked`: the age of the reply by Noor Haddad is marked. A wash stands behind its author line and its first line of text. Opens on: a click on the age of that reply.
- `message-menu`: the menu of the first comment is open at its "More" button. It has "Copy link", "Quote reply" and "Report". Opens on: a click on "More".

## Transitions

- `tree` to `comment-typed`, and back. Trigger: the first character in the field, or the removal of the last character. Moves: "Comment" turns on or off at once, and no part moves. 0 ms, none. estimated. The record of `communication/message-box` has no transition value.
- `tree` to `attach-menu`, and back. Trigger: a click on the attach button, a click outside the menu, or Escape. Moves: the menu shows and goes at once, above the page. 0 ms, none. estimated.
- `attach-menu` to `file-attached`. Trigger: a click on "Files". Moves: the menu goes and the card shows at once. The tree moves down by the height of the card. 0 ms, none. estimated.
- `tree` to `reply-form`, and back. Trigger: a click on "Reply" in the row of actions, or "Cancel". Moves: the box shows and goes at once, and the replies move by its height. 0 ms, none. estimated.
- `reply-form` to `reply-typed`, and back. Trigger: the first character in the field, or the removal of the last character. Moves: "Reply" turns on or off at once, and no part moves. 0 ms, none. estimated.
- `reply-typed` to `reply-long`, and back. Trigger: a text that wraps, Enter, or the removal of a line. Moves: the field grows or gets smaller by one line at once, and the replies move by that line. At 240 px, the field stops and no part moves. 0 ms, none. estimated.
- `reply-typed` or `reply-long` to `reply-sent`. Trigger: a click on "Reply" in the box, or Control with Enter in the field. Moves: the box goes, and the new reply shows at once in its place. 0 ms, none. estimated.
- `tree` to `comment-linked`, and back. Trigger: a click on the age of a reply. Moves: the wash shows or goes at once behind the author line and the first line of text. 0 ms, none. estimated. The app has no transition value for the mark.
- `tree` to `message-menu`, and back. Trigger: a click on "More", a click outside the menu, or Escape. Moves: the menu shows and goes at once, above the page. 0 ms, none. estimated.

## Hard cases

- One level: a reply stands one level below its comment, and it has no replies of its own. A product that lets a member answer a reply puts that answer in the same level.
- Many replies: each reply shows, so a long thread makes a long page. This pattern has no control that hides replies.
- Narrow screen: the avatars get smaller, so a level moves less to the right and the text keeps its width. The row of actions of the first comment takes 2 lines.
- A comment with no reply: it has no line.
- Empty box: the send button is off until the box has a card or a character that is not a space. Control with Enter sends nothing from an empty box.
- Long text: the reply field grows from one line to 240 px, and then it scrolls. The field for a new comment grows from 80 px to 240 px. The tree moves down by the growth of a field.
- A reply of many lines: the sent reply keeps the lines of its writer.
- Send error, slow send, a pasted file and a dropped file: `communication/message-box` has a state for each. This pattern uses those states and does not draw them.
- A marked reply: the wash covers the author line and the first line of text only, and the age keeps its mark until a click on another age.
- A reaction: the chips and the add button are the part of `communication/reaction-bar`. This pattern shows them and does not draw their picker.

## Notes

- The line shows which comment a reply answers. The replies stand in one level, as in the app of `prototypes/communication/discussions`.
- The age of a comment is a link, because the owner asked for it. The link has the look of the muted words. It gets an underline with the pointer on it and a focus line with the keyboard. Its address has the id of the comment.
- In the sketch, a click on the age keeps the state and marks the comment with a wash. The address bar of the sketch holds the state, so it does not change. In the app, the age of a message marks that message and moves the page to it.
- The owner removed the vote box from this pattern, because the app of `prototypes/communication/discussions` has no votes. The reaction chips of `communication/reaction-bar` take its place in the row of actions.
- The 2 fields are the message box of `communication/message-box`, because the owner asked for that pattern in these 2 places. No picture shows the box in this tree, so the agent drew it there.
- The owner decided that a pattern keeps only the attach button of the message box. So the 2 boxes have no format tools and no voice button. They also have no hint beside the send button, because the owner calls that hint an invented part.
- The owner asked for a reply field that grows with its text. So the reply field starts at one line. The field of `communication/message-box` starts at 80 px, and the box for a new comment keeps that height.
- The owner asked for Control with Enter as the send key of the reply box. Enter adds a line. `communication/message-box` sends with Enter. The agent gave the box for a new comment the same keys, so one page has one send key.
- The boxes show no key hint, because `communication/message-box` has none. Each send button names the keys for a screen reader.
- The box for a new comment stands above the comments, as the field of the library sketch does. The reply box has "Cancel", because it closes. The box for a new comment does not close.
- The sketch gives the button "Reply" to the first comment only. A product gives it to each comment.
- The menu of the first comment has "Copy link", "Quote reply" and "Report", as the app of `prototypes/communication/discussions` draws it. The menu items are sample actions and do not act.
- In the sketch, "Files" and "Images" add a sample card, and no file dialog opens. "Comment" shows a short message, and the comment does not join the tree, as in the library sketch.
