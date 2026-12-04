# Discussions prototype

File: `discussions-prototype.html`. It is the forum part only, with 19 states. It is one column, with no side list. It has no channels and no link to channels. The chat part is a separate prototype: `channels-prototype.html`. Both prototypes use the same design system.

## Design system

This is the same design system as v3 and as the channels prototype.

### Type scale

| Step | Size | Use |
| --- | --- | --- |
| Meta | 12 px | time, counts, badges, the line under a title, group labels |
| Body | 14 px | message text, buttons, tabs, fields |
| Title | 16 px | the title of a list row, the text of the post |
| Heading | 20 px | a section heading, such as "3 comments" |
| Page | 28 px | the title of a page |

### Spacing scale

4, 8, 12, 16, 24 and 32 px. Each gap and padding of the prototype is one of these values.

### Components

Each screen uses only these components, and each component has one look.

1. **App bar.** The name of the product.
2. **Tab row.** The categories, as a quiet filter above the list. The current tab is bold and has a line under it. Below 600 px the row wraps to a second line. This component takes the place of the side list in this prototype. The channels prototype keeps its side list.
3. **Buttons.** Primary (New discussion, Comment, Reply, Start discussion). Secondary (Follow, Cancel, Clear the search). Text button (Reply under a message, Show more replies). Icon button (reaction, more, attach, close). All have a target of 44 px.
4. **Avatar.** Initials in a circle: 32 px, and 24 px below 600 px.
5. **Badge.** The category of a discussion, and the role "Author".
6. **List row.** One discussion: the avatar, the title, the category badge, who started it and when, and the count of comments and replies.
7. **Message.** One component for the post, a comment and a reply. It has the avatar, the name, a badge, the time link, the words, the files and one row of actions: the reaction chips, the reaction button, Reply and More.
8. **Composer.** One message box for a comment, a reply and a new discussion. The text grows with the words, Ctrl+Enter (Cmd+Enter) sends, the clip adds a file, and the send button names its act. The reply composer also has Cancel.
9. **Reaction chip and reaction picker.** A chip toggles your reaction. The picker adds one of 4 reactions.
10. **Menu.** One menu for every message: Copy link, Quote reply and Report.
11. **Follow button.** Follow and Following, with the bell.
12. **Search field.** It filters the list as you type and marks the word. × or Escape clears it.
13. **Mark.** A grey wash on the name line and the first words of a message. It shows the message that a time link names and a message that you just sent.
14. **Toast.** A short line at the foot of the window after an act. A tap goes through it.

The thread summary and the divider are components of the channels prototype only.

## Patterns that it uses

- `layouts/app-frame`: the app bar and the main region. This prototype does not use the side slot.
- `communication/reply-tree`, with one indent, no vote box, the line under the avatar, the time link that marks, and the composer under the message that you answer.
- `communication/message-box`: the composer.

## Rules of the prototype

- A discussion reads as one conversation. Comments are not boxed cards.
- Replies stand under their comment with one indent. A reply to a reply goes into the same group, right after that reply, and starts with "@name".
- There is one composer for each context. The comment composer is at the end of the discussion. The reply composer opens only under the message that you answer, and only one at a time.
- "Reply" always leads to the composer of its context. On a comment or a reply, it opens the reply composer under that message. On the post, it goes to the comment composer.
- "Quote reply" does what Reply does, and it also puts the quoted words in the composer.
- You follow a discussion when you start it, comment on it or reply in it. Follow turns it on or off.
- The back link of a discussion goes to the list, with the tab of that category.
- A row shows the category badge only in "All", where the rows have different categories.
- The prototype has no votes, no sort control, no accepted answer and no closed discussion.
- The look and the behaviour follow GitHub Discussions. I took them from my knowledge of the public pages. I opened no site and did not sign in.

## States

| # | State id | What it shows |
| --- | --- | --- |
| 1 | `d01-discussions` | The list of all discussions, with the pinned post first. |
| 2 | `d02-category-questions` | The tab Questions filters the list to that category. |
| 3 | `d03-search` | A search for "seed" marks the word in the titles. |
| 4 | `d04-search-no-match` | A search with no match, and a button that clears it. |
| 5 | `d05-category-empty` | A category with no discussions, and New discussion. |
| 6 | `d06-new-discussion` | The form of a new discussion: category, title and message. |
| 7 | `d07-new-discussion-ready` | The new discussion has a title, a message and a file. |
| 8 | `d08-discussion-started` | The new discussion is open, and a toast says that you follow it. |
| 9 | `d09-discussion` | A discussion: the post, the comments with their replies, and the comment composer. |
| 10 | `d10-reply-open` | The reply composer opens under the comment that you answer. |
| 11 | `d11-reply-typed-with-file` | The reply composer has text and a file, and Reply is on. |
| 12 | `d12-reply-sent` | The reply stands under the comment, after its last reply, with the mark. |
| 13 | `d13-reply-to-a-reply` | A reply to a reply starts with the name of that member. |
| 14 | `d14-comment-typed` | The comment composer at the end has text. |
| 15 | `d15-comment-sent` | The new comment is the last comment. |
| 16 | `d16-reaction-picker` | The reaction picker of a comment. |
| 17 | `d17-message-menu` | The menu of a message: Copy link, Quote reply and Report. |
| 18 | `d18-quote-reply` | Quote reply puts the quoted words in the reply composer. |
| 19 | `d19-comment-linked` | The time link of a comment marks that comment. |

After the start, every control works in place. A typed discussion, comment and reply appears. The data of a state comes back when the address changes to that state.
