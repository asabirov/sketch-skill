# Channels prototype

File: `channels-prototype.html`. It is the chat part only, with 27 states. It has no discussions, no categories and no link to the forum. The forum part is a separate prototype: `discussions-prototype.html`. Both prototypes use the same design system.

Related: `navigation/swipe-back` draws the back gesture of the thread page, the thread panel and the full view.

## Behavior

### The thread page on a phone

- Below 1000 px, a thread is a page of its own over the channel. It comes in from the right in 520 ms, with the move-in spring of the kit. Only the page moves, and the channel stays in place under it.
- Back slides the page out to the right in the same time. The channel under it does not move.
- The full view has Back below 1000 px too, before its name. The link back to the channel stays.
- With reduced motion, the page shows at once.

### The swipe back

- A drag to the right that starts within 24 px of the left edge of the thread page, the thread panel or the full view moves that page with the finger. The drag starts after 8 px. A move up or down first lets the list scroll.
- Below 1000 px, and under the full view at each width, the channel shows under the page. A grey shade dims it, and the shade gets lighter as the page moves.
- A release after one third of the width goes back to the channel. A short fast flick also goes back: longer than 24 px and faster than 0.5 px in a millisecond. A shorter drag lets the page go back to its place. Each of these moves takes 520 ms.
- From 1000 px, the thread panel stands next to the channel. A drag from its left edge moves only the panel to the right. The channel does not move, and it gets no shade, because the panel is not over it. The resize line keeps the 4 px on each side of the line.
- The release of a drag does not press the control under the pointer.
- A state can hold the page half way: c25 and c26. A drag from each point of a held page moves it on, and a tap on the shade goes back.
- Back stays on each thread page. It is the way for a keyboard and for a screen reader.
- With reduced motion, the page still follows the finger. After the release, the end position shows at once.

### The resize line

- A drag on the line sets the width of the panel. The arrow keys on the focused line do the same. The pointer is col-resize. The panel is 300 px to 640 px wide, and the channel keeps at least 360 px. The line draws no grip.
- The same resize line sets the width of the side list, from 180 px to 360 px.
- Keys on a focused resize line: Left and Right arrow move the line by 16 px, Shift with an arrow by 64 px, Home gives the smallest width and End the largest.
- On hover and in a drag the line gets thicker. The focus draws a dashed box.
- The width of each column stays while you work in the prototype. A new state gives the start widths again: 248 px and 400 px.
- Below 1000 px there is no resize line. The side list opens over the page, and the thread panel takes the place of the channel.

### Follow and the other bar controls

- Follow is a quiet icon button with a bell. The bell is filled when you follow.
- The accessible name is "Follow the thread", and aria-pressed tells the state. The tooltip says "Follow the thread" or "Following. New replies send you a notification."
- Back, More and Close in the bar are icon buttons with a tooltip.
- A tooltip shows on hover and on keyboard focus, under the button. It takes no space.

### The full view

- A thread that opens from the side list is the full view. It fills the main area in place of the channel. The bar has the name of the thread, the channel name as a link back to the channel, and Follow. The reply box is at the foot.
- A thread that opens from a message (Reply, the thread card or Quote reply) opens in the thread panel next to the channel.
- The ... button in the bar of the thread panel has one menu item: "Open in full view". It turns the panel into the full view and keeps the scroll of the thread.
- The full view keeps the "New" line before the first unread reply, and it scrolls to that line.
- In the full view, the messages and the reply box are at most 760 px wide and stand in the middle.
- Phone and tablet keep one panel. Below 1000 px the thread panel and the full view both fill the main area. The panel has the back button, and the full view has the link back.

### Moves that I found and fixed

A test measured each message, each part of a message, each thread card, each reply box, each bar control and each side-list item. It measured them before each click, during the press, and after the click, in each state at the 5 sizes.

| # | Move | Fix |
| --- | --- | --- |
| 1 | The mark added 4 px under the words, so the rows under it moved. | The mark is a background and a shadow on the whole row. |
| 2 | Follow and Following had different widths, so the thread title got wider or narrower. | Follow is an icon button of one size. |
| 3 | The kit moves a pressed button, icon button or chip 1 px down. Each press moved the row. | The prototype turns that off. |
| 4 | A reaction chip got 0.5 px wider when its count changed. | Counts use digits of one width. This includes the chips, the unread counts and the card counts. |
| 5 | When the thread panel opened or closed, the channel got narrower or wider. Its lines wrapped again, so the clicked message moved up or down. | The message under the clicked control keeps its place. A list at its end stays at its end. Any other list keeps its first message in place. |
| 6 | Reply or Quote reply in a thread that was already open opened the thread again. The "New" line went away, and the thread scrolled to its end. | A thread that is already open does not open again. Only the reply box changes. |
| 7 | A time link scrolled its message by 14 px to 35 px, also when the message was already in full view. | A time link scrolls only when part of its message is hidden. |
| 8 | A click on the current channel or the current thread in the side list opened it again. The list scrolled, and the mark went away. | The item of the view that shows now only moves the focus. |
| 9 | Reply on the first message in the full view moved the thread back into the panel. | Reply in the thread that shows keeps its view. |
| 10 | Below 1000 px, with the side list open, a tap on the grey shade went through to the page under it. It could open a thread behind the side list. | A tap outside the side list only closes it, and the focus goes to the menu button. |

After the fixes, no press moves anything. The moves that are left come from a change of content or of view, and I kept them:

- A sent message or reply scrolls the list to the new message.
- A time link scrolls its message into view when part of it is hidden.
- A new reaction chip makes the row of actions longer.
- A file in the reply box, or typed lines, make the box taller. A list at its end moves up with the box. A short list stands at the foot of its column, so it also moves up with the box.
- Opening a menu or the reaction picker scrolls its message into view when part of the message is hidden.
- Follow adds a thread to the side list or removes it.
- Opening or closing the thread panel or the full view changes the width of the columns. The clicked message keeps its place.

## Design system

This is the same design system as v3 and as the discussions prototype.

### Type scale

| Step | Size | Use |
| --- | --- | --- |
| Meta | 12 px | time, counts, the topic of a channel, group labels |
| Body | 14 px | message text, buttons, side list |
| Title | 16 px | the title of a pane |
| Heading | 20 px | not used in this prototype |
| Page | 28 px | not used in this prototype |

### Spacing scale

4, 8, 12, 16, 24 and 32 px. Each gap and padding of the prototype is one of these values.

### Components

Each screen uses only these components, and each component has one look.

1. **App bar.** The name of the product. Below 1000 px it also has the menu button.
2. **Side list.** The channels, and under each channel the threads that you follow, with an indent. The threads hang from one tree line, which stops at the last thread of the channel. One item has the mark. An item with unread messages is bold and has the unread count. From 1000 px it is a column of 248 px at the start, and the resize line sets its width. Below 1000 px the menu button shows it over the page.
3. **Buttons.** Primary (Send, Reply in the reply box). Text button (Reply under a message). Icon button (Follow, reaction, more, attach, close, back). All have a target of 44 px. A pressed button does not move.
4. **Avatar.** Initials in a circle: 32 px, and 24 px below 600 px.
5. **Message.** One component for a channel message and a thread message. It has the avatar, the name, the time link, the words, the files and one row of actions: the reaction chips, the reaction button, Reply and More.
6. **Composer.** One message box for a channel message and a thread reply. The text grows with the words, Ctrl+Enter (Cmd+Enter) sends, the clip adds a file, and the send button names its act.
7. **Reaction chip and reaction picker.** A chip toggles your reaction. The picker adds one of 4 reactions.
8. **Menu.** One menu for every message: Copy link, Quote reply and Report.
9. **Follow button.** A quiet icon button with a bell, in the bar of the thread panel and of the full view. The bell is filled when you follow. The tooltip says the state in words.
10. **Thread card.** The card under a channel message that has a thread, with a bent line from the avatar. It shows the name of the thread, the count of replies with an arrow, and the last reply or "No recent messages". It opens the thread.
11. **Divider.** A line with a word in the middle: a day in the channel, the count of replies in the thread. The "New" line is the dark, bold kind. It stands before the first unread message.
12. **Mark.** A grey band over the whole row of a message, with the avatar. It changes no size, so nothing moves. It shows the message that a time link names, a message that you just sent, the channel message whose thread is open, and the channel message of the thread that you left.
13. **Toast.** A short line at the foot of the window after an act. A tap goes through it.
14. **Unread count.** A small dark pill with a number at the right of a side-list item.
15. **Resize line.** The plain line between 2 columns, with an 8 px target and the col-resize pointer. It has no grip. A drag or an arrow key sets the width of the column.
16. **Thread full view.** The thread in the main area in place of the channel: the bar with the thread name, the channel link back and Follow, then the first message, the divider, the replies and the reply box.
17. **Thread menu.** The ... button in the bar of the thread panel. It opens the same menu component as a message, with "Open in full view".
18. **Tooltip.** The words of an icon button in the bar. It shows on hover and on keyboard focus, and it takes no space.
19. **Thread page.** Below 1000 px, the thread panel and the full view are a page over the channel. The page has Back, comes in from the right and goes out to the right.
20. **Swipe back.** A drag from the left edge of a thread page, the thread panel or the full view. Only the page moves. A grey shade dims the channel under it.

The tab row, the badge, the list row and the search field are components of the discussions prototype only.

## Patterns that it uses

- `layouts/app-frame`: the app bar, the side slot and the main region.
- `layouts/split-panel`, with an own resize line in place of the drag handle of the kit: the channel and the thread panel. From 1000 px they stand side by side, with a plain line between them. The panel is 400 px wide at the start, and a drag on the line sets its width. Below 1000 px the panel takes the place of the channel, and the back button returns to the channel.
- `communication/thread-panel`: the bar with Back, Follow, More and Close, the first message, the divider, the replies and the thread composer. The full view uses the same parts in the main area, with the channel link in place of Back and Close.
- `communication/message-box`: the composer.
- `navigation/swipe-back`: the drag from the left edge of the thread page, the thread panel and the full view, with its dragging state.

## Rules of the prototype

- A thread opens from its message (Reply, the thread card or Quote reply) in the thread panel next to the channel.
- A thread opens from the side list in the full view, in place of the channel. "Open in full view" in the menu of the thread panel does the same.
- Each message says "Reply". On a channel message, Reply opens its thread. On a thread reply, Reply puts "@name" in the thread composer.
- "Quote reply" does what Reply does, and it also puts the quoted words in the thread composer.
- A message with no replies opens an empty thread. The first reply starts the thread, and the channel shows its thread card.
- You follow a thread when you reply in it. Follow turns it on or off. The side list shows each thread that you follow.
- Opening a channel or a thread marks its messages as read.
- Below 1000 px, a thread is a page over its channel. Back, a swipe from the left edge or a tap on the shade goes back to the channel.
- After you leave a thread, its channel message keeps the grey band, so you see where you were.
- A channel with no messages says so, and its composer is the next act.
- The prototype has no votes, no sort control and no closed thread.
- The look and the behaviour follow the channel threads of Slack. I took them from my knowledge of the public pages. I opened no site and did not sign in.

## States

| # | State id | What it shows |
| --- | --- | --- |
| 1 | `c01-channel` | The channel garden-team: messages, thread cards and the composer. The side list shows the followed threads and the unread counts. |
| 2 | `c02-message-with-file` | The composer has text and a file. |
| 3 | `c03-message-sent` | The sent message is the last message, with the mark. |
| 4 | `c04-menu-open` | Below 1000 px, the menu shows the side list over the page. From 1000 px it is the same as c01. |
| 5 | `c05-reaction-picker` | The reaction picker of a message. |
| 6 | `c06-message-menu` | The menu of a message: Copy link, Quote reply and Report. |
| 7 | `c07-message-linked` | The time link of a message marks that message. |
| 8 | `c08-thread-open` | The thread panel next to the channel. Below 1000 px it is in place of the channel. |
| 9 | `c09-thread-reply-typed` | The thread composer has text. |
| 10 | `c10-thread-reply-sent` | The thread reply is sent, and you follow the thread. |
| 11 | `c11-thread-mention` | Reply on a thread reply puts the name of that member in the composer. |
| 12 | `c12-thread-quote` | Quote reply puts the quoted words in the thread composer. |
| 13 | `c13-thread-new` | A message with no replies opens an empty thread. |
| 14 | `c14-thread-started` | The first reply starts the thread, the channel shows its thread card, and the side list shows the thread. |
| 15 | `c15-thread-followed` | Follow on the thread is on, and a toast says what it does. |
| 16 | `c16-channel-empty` | A channel with no messages, and the composer. |
| 17 | `c17-channel-first-message` | The first message in a channel that was empty. |
| 18 | `c18-unread-channel` | The channel general had 2 unread messages. It opens with the "New" line before them, and its count is gone. |
| 19 | `c19-unread-thread` | A followed thread with 1 unread reply opens from the side list in the full view, with the "New" line. |
| 20 | `c20-columns-resized` | From 1000 px, the side list is 320 px wide and the thread panel 520 px. Below 1000 px it is the same as c08. |
| 21 | `c21-thread-panel-menu` | The menu of the thread panel is open, with "Open in full view". |
| 22 | `c22-thread-full-view` | The thread "Shed closed on Friday" in the full view, with the link back to #garden-team. |
| 23 | `c23-thread-full-view-reply-sent` | A reply sent in the full view of the thread "Tool rack is the wrong size", with the mark. |
| 24 | `c24-thread-page` | Below 1000 px, the thread "Tool rack is the wrong size" comes in from the right over the channel, with Back. From 1000 px it is the thread panel. |
| 25 | `c25-thread-swipe` | A swipe holds the thread half way. Below 1000 px the channel shows under it, dimmed. From 1000 px the panel moves to the right, and the channel stays. |
| 26 | `c26-full-view-swipe` | A swipe holds the full view of "Long ladder for the pear tree" half way, with #tools dimmed under it. |
| 27 | `c27-thread-left` | After Back or a swipe, the message of "Shed closed on Friday" keeps the grey band, and its thread card has the focus. |

After the start, every control works in place. A typed channel message and thread reply appears. The data of a state comes back when the address changes to that state.
