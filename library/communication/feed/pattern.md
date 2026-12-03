# Feed

Captured: 2026-11-20, from public pictures.
Best for: a product where members post short messages many times a day and the feed has no end. A member sees what happens now and decides on each post in a few seconds.
Row opens: on the record's own page. A click on a row opens the page of the post. The reply button of a row opens the same page with the focus in the reply field.
Related: `communication/forum` has a card with a title for each post, and its card opens the page of the post. `communication/comment-thread` draws replies below a reply. `communication/message-box` is the field where the member writes a post.

## States

One file holds the full flow. The feed and the page of a post are one product with one set of posts. A new post, a like and a reply stay when the member goes on.

- `feed`: one centred column, at most 640 px. First the composer of `communication/message-box`: a field for a new post with a picture button and a Post button. Post is off until the field has text. Then the posts. Each post is a row with the author's avatar at the left. One line has the name, the age and a more button. The text stands under that line, and each post has a hairline border under it, so the rows read as separate posts. The name, the age and the text are plain text, and none of them is a link. A row with a picture shows a plain box under the text, and a row with a video shows a plain box with a play button and the length of the video. A long text shows its first 3 lines and a "Show more" button. Then an action row with a reply button, a like button, the reaction chips of `communication/reaction-bar`, and a share button. The reply and the like are an icon and a number with no frame and no word; each reaction chip has a grey emoji and a number. The action row wraps on a narrow screen. The first row is the pinned post, with a pin and the word "Pinned" above the name. The row has no reply field. Opens on: the product, and the back link of a post.
- `text-open`: the long row shows its full text and a "Show less" button. The rows below move down. Opens on: a click on "Show more".
- `liked`: the like button of a row is pressed. Its heart is filled, its number is bold, and its count is one more. A click on the button removes the like. A reaction chip fills and its count is one more in the same way. Opens on: a click on the like button.
- `posted`: the post of the member is the first row after the pinned post, and it has the focus. The composer is empty. A toast says that the post is sent. Opens on: the Post button, or Cmd+Enter or Ctrl+Enter in the composer.
- `post`: the page of one post. A back link to the feed, then the author with the avatar, the name, the age and the more button. Then the text in a larger size, the picture or the video, and the action row between 2 hairlines. Below it, the reply field of `communication/message-box`: a drawn frame with a borderless text area, a picture button and a Reply button. Reply is off until the field has text, and the field grows with its text. Then the replies, the newest first. Each reply has the avatar, the name, the age, the text and a like button. A button loads more replies in groups of 5. Opens on: a click on a row, and the reply button of a row. The reply button puts the focus in the reply field.
- `reply-sent`: the reply of the member is the first reply, and the reply count of the post is one more. The field is empty and keeps the focus. A toast says that the reply is sent. Opens on: the Reply button, or Cmd+Enter or Ctrl+Enter in the field.
- `empty`: the composer, a heading "No posts yet" and one sentence. The source shows no empty state. Opens on: a feed with no posts.

## Transitions

Each motion with a name is a motion of the kit's motion library. The source is a set of pictures, and a picture shows no motion. So each value is estimated. With reduced motion, each change shows at once.

- `feed` to `post`. Trigger: a click on a row, or on the reply button of a row. Moves: the page of the post comes in from the right with `move-in`. The page starts at its top.
- `post` to `feed`. Trigger: the back link. Moves: the feed settles with `layout` at the place where the member left it. The row of the post shows the new counts, and it has the focus.
- `feed` to `text-open`. Trigger: a click on "Show more". Moves: the full text settles with `layout`.
- `feed` to `liked`. Trigger: a click on the like button or a reaction chip. Moves: the button or the chip plays `push`, and its count changes at once.
- `feed` to `posted`. Trigger: the Post button. Moves: the new row settles with `layout`.
- `post` to `reply-sent`. Trigger: the Reply button. Moves: the new reply settles with `layout`.
- `feed`. Trigger: the reader reaches the end of the list. Moves: a line says that more posts load. After 700 ms, 3 posts settle with `layout`. The 700 ms are a sample load time, and they are no motion value.
- `feed`. Trigger: "Hide the post" in the menu of a row. Moves: the row goes with `dismiss`.

## Hard cases

- Empty: the `empty` state. It is the designer's choice. The first post of the member shows as the first row.
- Long text: the row shows the first 3 lines of a long post and a "Show more" button. The button opens the full text in place, and "Show less" closes it. The owner asked for this in round `rev_7719a47974c2`. The page of the post shows the full text.
- Picture and video: a picture stands under the text of its row. A video is a box with a play button and its length, and it plays in place. The button changes between Play and Pause. The sketch draws each as a plain box.
- Long reply: the reply field grows with its text to 240 px. Then the text scrolls in the field.
- Many replies: the page shows the first 3 replies of a post and loads more in groups of 5.
- Pinned post: it is the first row, also when newer posts exist. A new post of the member comes after it.
- End of the feed: the sketch loads the next posts on its own when the reader reaches the end, so the feed has no end. This is the designer's choice. The pictures show no such load.
- The row menu: the more button opens a menu with 3 actions: hide the post, mute the member, and report the post. When the page scrolls, the menu moves with its post, so it stays on the same row.
- The way back: the feed keeps its loaded posts and its scroll position while the member reads a post.
- Narrow screen: the layout is one column at each width. At 390 px each row takes the full width, and the action row wraps. The Reply button stays in the reply field of the message box. A large screen keeps the same centred column.
- Keyboard: each row is one stop of the Tab key before its buttons, and the Enter key opens the post. In the composer and in the reply field, the Enter key adds a line, and Cmd+Enter or Ctrl+Enter sends.
- Screen reader: each count button and each reaction chip has a full name, such as "Like, 31 likes" or "Thumbs up, 14 members". The replies are a live region.
- Failed load and slow network: not seen.

## Notes

- Job: the member sees what happens now. A post is short, so each row holds the whole post, and the member decides on each row in a few seconds. The counts on each row show how other members reacted. The replies do not fit in the row, so the row opens the page of the post.
- The owner asked for these changes in round `rev_8b8c32be5ec2`: the name `communication/feed`, one flow, and the reply on the page of the post and not in the feed. Until that round, the reply button of a row opened a reply field under the row. Now the reply button opens the page of the post with the focus in the reply field, so the member reads the replies before the answer.
- Until that round, the page of a post drew a plain box for the replies, and the menu of a row was a plain box. A flow needs controls that work, so this sketch draws the replies in one level and a menu with 3 actions. `communication/comment-thread` keeps the rules of replies below a reply.
- Each row is live: its like button, its reaction chips, its reply button, its menu and its link to the page.
- The pictures show the rows, the more button, a round compose button, and 2 tabs. The owner removed the tabs in round `rev_7719a47974c2`. These parts are the designer's choice: the pressed like button, the reply field, the empty state and the loading of more posts.
- The owner asked for these changes in round `rev_4b4cb0185c58`: a better post row from the references, no side column with search and trends, and a pinned post at the top. The row follows the pictures: icons with numbers and no frame.
- The owner asked for these changes in round `rev_8a5e6cdad54e`: the composer is the kit message box of `communication/message-box` and not a round compose button; the rows get a hairline border under each of them; the row menu moves with its post when the page scrolls; the feed loads more posts on its own at the end; and the large screen is the same centred column with no side column.
- The owner asked for these changes in round `rev_d36367b7e626`: the text of a post keeps an inner margin of 12 px on its right side at every width, so it does not run into the border or the more button; the reply field is the kit message box of `communication/message-box`; and the action row drops the repost count and the view count, and shows the reaction chips of `communication/reaction-bar` instead.
- The source needs a sign-in for the home timeline, and the capture never signs in. So no fact of this pattern was checked in the real app. The sketch shows the display name only, because a sample handle can be the handle of a real account.
- The owner asked in round `rev_7719a47974c2` for no plain text as a link. A link with no text covers the row, so a click on a row opens the page, and each button of the row stays a button.
- Keep these parts when the look changes: the whole post in the row, the action row with the reply count, the like count and the reaction chips on each row, the reply field on the page of the post, the composer above the rows, the pinned post at the top, and the "Row opens" value.
- The sketch keeps no brand, colour, text or picture of the source. The sample rows are fabricated.
