# Forum

Captured: 2026-11-20, from public pictures.
Best for: a product where each post starts a discussion that members come back to. A member finds a discussion, reads it, answers in it, or starts a new one.
Row opens: on the record's own page. The page of the post takes the place of the list. A back link returns to the list, at the place where the member left it.
Related: `communication/feed` has short posts with no title. `communication/comment-thread` draws comments with replies in one level. `notifications/follow-menu` draws a follow menu with more than 2 levels. `communication/reaction-bar` holds the rules of the reactions.

## States

One file holds the full flow. The list, the search, the form of a new post and the page of a post are one forum with one set of posts. A new post, a comment and a reaction stay when the member goes on.

- `list`: the title, a search field and a New post button. Then a sort control and the tags as chips, and the posts as cards. Each card has its tag, a title and two lines of the text with the name of the author. A card of a post with a picture has a small plain box at its right. A card of a post with a video has a small plain box with a play mark. Its last row has the most used reaction as an emoji with the count of the reactions, a comment icon with the count of the comments, a mark for new comments and the age. A count has no word. The first card is the pinned post, with a badge that has a pin and the word "Pinned". Opens on: the forum, the back link of a post, and Cancel in the form.
- `sorted`: the sort control shows "Date posted", and the cards stand in that order. The age of each card is the age of the post. The pinned post stays first. Opens on: a choice in the sort control.
- `tag-filter`: one tag chip is pressed, and the list shows only the cards with that tag. A second click on the chip removes the filter. Opens on: a click on a tag chip.
- `search`: the search field has words, and the list shows only the posts with these words in the title or in the text. The filter applies with each letter. Opens on: text in the search field.
- `search-none`: no post has the words. A heading says so, and a button starts a new post with the words as its title. Opens on: text in the search field that no post has.
- `post`: the page of one post takes the place of the list. It has a back link and a copy link button. Then the tag, the title, the author with the avatar and the age, the full text and the picture as a plain box. Then a row with the reactions, an add reaction button and a Follow chip. A reaction is a chip with an emoji and a count, and no word. A click on a chip adds or removes the reaction of the member. The add reaction button opens 4 emoji. Then the comments: a heading with the count, a button that shows 10 earlier comments, and the comments from old to new. Each comment has the avatar, the name, the age, the text, a thumbs up and a Reply button. A comment of the author of the post has the mark "Author". The comment field with its Send button is at the end. Opens on: a click on a card.
- `comment-sent`: the comment of the member is the last comment, and the count is one more. The field is empty and has the focus. The Follow chip says "Following". Opens on: the Send button, or Cmd+Enter or Ctrl+Enter in the field.
- `new-post`: the form of a new post stands in the place of the search field. It has a heading, a title field with the focus, a message field, the tags as chips with one pressed, an attach button, Cancel and Post. Each field has a label and stays inside the frame of the form. Post is off until the title has text. The list stays under the form. Opens on: the New post button, and the button of `search-none`.
- `posted`: the form is gone, and the new post is the first card after the pinned post. The card has the mark "Your post" and the focus. A toast says that the post is sent. The sort, the tag filter and the search go back to their start values, so the member sees the new post. Opens on: the Post button, or Cmd+Enter or Ctrl+Enter in the form.
- `empty`: a heading, one sentence and a New post button. The source shows no empty state. Opens on: a forum with no posts.

## Transitions

Each motion with a name is a motion of the kit's motion library. The source is a picture, and a picture shows no motion. So each value is estimated. With reduced motion, each change shows at once.

- `list` to `post`. Trigger: a click on a card. Moves: the page of the post settles with `layout`. The page starts at its top, and the focus goes to the back link.
- `post` to `list`. Trigger: the back link. Moves: the list settles with `layout` at the place where the member left it, and the focus goes to the card of the post.
- `list` to `sorted`, `tag-filter`, `search` or `search-none`. Trigger: a choice in the sort control, a click on a tag chip, or a letter in the search field. Moves: the cards settle with `layout`.
- `list` to `new-post`. Trigger: the New post button. Moves: the form settles with `layout` in the place of the search field.
- `new-post` to `posted`. Trigger: the Post button. Moves: the form goes at once, and the new card settles with `layout`.
- `new-post` to `list`. Trigger: Cancel. Moves: the form goes at once, and the cards settle with `layout`.
- `post`. Trigger: a click on a reaction chip, on the thumbs up of a comment or on the Follow chip. Moves: the chip plays `push`, and its count or its word changes at once.
- `post`. Trigger: the button that shows earlier comments. Moves: each loaded comment settles with `layout`.
- `post` to `comment-sent`. Trigger: the Send button. Moves: the new comment settles with `layout`, and the page scrolls until the comment shows.

## Hard cases

- Empty: the `empty` state. It is the designer's choice.
- Pinned post: it is the first card in each order and with each tag filter that holds it. The owner found the pin mark too small in round `rev_8b8c32be5ec2`. The badge now has the pin and the word "Pinned", at the height of a tag.
- Long text: a card shows two lines of the text and cuts the rest with 3 dots. The page shows the full text. The card has no "Show more" button, because the whole card opens the post.
- Long title: the title wraps on a card and on the page.
- Picture and video: a card shows a small box for a picture, and a small box with a play mark for a video. The page shows the picture at the width of the text.
- Many comments: the page shows the 3 newest comments and loads the earlier ones in groups of 10. The focus goes to the same button, or to the first comment after the last group.
- An unsent comment: each post keeps its own unsent comment. The comment stays when the member goes back to the list and opens the same post again, and only Send clears it.
- A tag with no post: a heading names the tag, and a button starts the first post.
- The form of a new post: the owner found a message field that was wider than the form in round `rev_8b8c32be5ec2`. Each field now has a visible label and its own frame inside the frame of the form.
- Narrow screen: at 390 px the search field and the New post button share one line, the sort control and the tags wrap to two rows, and each card takes the full width. The page of the post takes the place of the list at every width, so the member reads one thing at a time.
- Wide screen: the list keeps a column of 1080 px in the middle. The page of the post and the form keep a line of 760 px that reads well.
- The way back: the list keeps its order, its tag, its search and its scroll position while the member reads a post.
- Keyboard: each card is one stop of the Tab key, and the Enter key opens it. The Escape key empties the search field. In the comment field and in the form, the Enter key adds a line, and Cmd+Enter or Ctrl+Enter sends.
- Screen reader: a line that only a screen reader reads gives the count of the posts that a filter found. The comments are a live region. Each count on a card has a full name, such as "89 comments".
- Failed load and slow network: not seen.

## Notes

- Job: the member finds a discussion or starts one. The title and the tag carry the subject, so a card needs only two lines of the text.
- The owner asked for one strong flow in round `rev_8b8c32be5ec2`. This pattern holds what the pattern `communication/forum-list` and its variation `rows` held before. The 2 sketches were almost the same, so the flow has one card and no variation.
- Until that round, the page of a post drew a plain box for the comments, for the reaction picker and for the follow menu, with the name of the pattern of each part. A flow needs controls that work, so this sketch draws a small live form of each part. The patterns of the parts keep their rules.
- The comments have one level here. The Reply button puts the name of the member in the comment field. `communication/comment-thread` has replies below a comment.
- A card has no more button. The copy link button is on the page of the post.
- The search field only searches. The New post button starts a post. When a search finds no post, the button below the heading starts a post with the searched words.
- A member who writes a post or a comment follows the post.
- The owner asked for these parts in earlier rounds: reactions as emoji with no word, a pinned post at the top, a post with a picture and a post with a video. The sketch has one ink, so it draws each emoji in grey.
- The picture shows the cards with their tags, the field with its button and the sort control. The other parts are the designer's choice.
- No fact of this pattern was checked in a real app.
- Keep these parts when the look changes: the title and the tag on each card, the counts with no word, the pinned post at the top, and the "Row opens" value.
- The sketch keeps no brand, colour, text or picture of the source. The sample posts are fabricated.
