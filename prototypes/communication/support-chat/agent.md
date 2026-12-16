# Support chat: agent side

Sketch: `agent.html`. It has 24 states. It draws the agent section of the recorded flow of a support chat, with its `a*` pictures. The customer side is in `customer.md`.

## How to use the sketch

- Each state has the name of its picture, such as `#a03-conversation-open`.
- The page has its own state bar. The address `#state-id` shows a state, and a change of the address switches it. The screen has no step bar.
- In the screen, the control that the person used goes to the next state. Steps with no click, such as a customer message, go on with the state bar.
- Every control works in the page. A control that the capture did not use changes the page in place. When you leave a state, the state goes back to its recorded form.
- Escape closes a menu or an overlay and goes back to the state before it.

## Decisions

- **Order.** The states follow the picture numbers, because the recorder numbered the pictures in the order of the capture. The picture numbers show the real sequence.
- **Sample words.** The sketch has no brand, no logo and no personal data. The AI assistant of the recorded product is "AI agent". The workspace is "Northwind". The customer is `mira@example.com`, in Lisbon, with the user id u-48213. The agent name is "Alex Kim". Channel names of other companies are generic, such as "Messaging app" and "Work chat". The words of the test conversation stay as recorded.
- **Every part stays.** Each column, list, tab, menu, button, panel and empty state of the kept pictures is in its state. This includes the trial bar, the icon rail, the help launcher with its badge, the row actions, the composer tools and the closed detail groups.
- **Only the inbox.** The sketch has no pages for the AI agent, the knowledge base, users or settings. The customer side needs some of them as a setup that is done before the flow:
  - The rating card of the customer (`c23` to `c28`) needs the rating automation of the AI agent.
  - The article links of the customer (`c07a` to `c07c`) need a published article.
  - The home and help spaces of the chat window are set in the settings. The customer side leaves these spaces out.
- **Filters.** A compact filter bar above the conversation list replaces the side list of the inbox, as `data/filterable-list` of the library draws it:
  - View: Your inbox (with its count), Mentions, Unassigned (with its count) and All.
  - Status: Open, Snoozed and Closed.
  - Sort, an icon button: Last activity, Created and Waiting longest.
  - The View and Status filters are quiet buttons: text and a chevron, with no outline, as `sketch-button quiet` of `data/list-with-pane`.
  - Team inboxes, Teammates, the chat window, Created by you and Spam are not in the view menu. The trial has no teams, and the flow does not use these views.
- **Pictures and colours.** A picture of the product is a labelled box. A yellow note is a dashed bubble with the words "Note, only the team sees it". A coloured status is a word or a filled badge.
- **Thread.** A thread opens at its newest message.
- **Buttons.** Each button was checked against the kit for shape, size, label, icon, alignment and state. The filter buttons are 44 px high, the touch target of the kit. Subject, Followers and Topics each have an icon button to add a value.

## States

| # | State | What shows, and the next step | Recorded motion into the state |
| --- | --- | --- | --- |
| 1 | `a01-inbox-all` | The agent opens the Inbox. No conversation is open. Next: a customer starts a conversation (no click). | None recorded. |
| 2 | `a02-inbox-new-conversation-arrived` | A new row comes at the top. Unassigned changes from 0 to 1. Next: click the new row. | Rows of the list: transform 150 ms ease-in-out. |
| 3 | `a03-conversation-open` | The conversation opens. Next: type a reply in the reply box. | Pale rows of the thread: pulse 2000 ms linear, loop. Pale rows of the thread: reveal 0 ms linear, delay 400 ms. Details panel: flex-basis 150 ms cubic-bezier(0.4, 0, 0.2, 1). |
| 4 | `a04-reply-box-typed` | The reply is in the box and Send is active. Next: click Send. | Send button: background-color 100 ms cubic-bezier(0.4, 0, 0.2, 1). Send button: color 100 ms cubic-bezier(0.4, 0, 0.2, 1). |
| 5 | `a05-reply-sent` | The reply is on the right with "Seen · Now". The conversation is now assigned to the agent. Next: the customer starts to type (no click). | Send button: background-color 100 ms cubic-bezier(0.4, 0, 0.2, 1). Send button: color 100 ms cubic-bezier(0.4, 0, 0.2, 1). |
| 6 | `a06-customer-typing` | The row says the customer is replying, and the thread shows typing dots. Next: the customer sends a picture (no click). | Typing mark: enter 200 ms linear. Dot 1 of the typing mark: typing-dot 1000 ms linear, loop. Dot 2 of the typing mark: typing-dot 1000 ms linear, delay 150 ms, loop. Dot 3 of the typing mark: typing-dot 1000 ms linear, delay 300 ms, loop. |
| 7 | `a07-customer-message-with-picture` | The picture and its caption are on the left. Next: type a reply and click Send. | None recorded. |
| 8 | `a07b-second-reply-sent` | The answer is on the right with "Seen". The row shows the reply mark. Next: click "Reply" to open the reply type menu. | None recorded. |
| 9 | `a08-reply-type-menu` | The menu "Reply (R) / Note (N)" is open. Next: click Note. | Reply type menu: enter 150 ms linear. |
| 10 | `a09-note-typed` | The composer is a note now, and the button says "Add note". Next: click "Add note". | None recorded. |
| 11 | `a10-note-added` | The note is in the thread. The row shows a note mark. The customer does not see the note. Next: open "Lead data" in the details. | None recorded. |
| 12 | `a10a-customer-details` | "Lead data" is open. It shows the email that the customer gave in the chat window and the facts of the visit. Next: click the Assignee to assign. | None recorded. |
| 13 | `a11-assign-menu` | The assign menu has a search box and the options You, Unassigned and AI agent. Next: Escape, then click Snooze. | Assign overlay: enter 150 ms linear. |
| 14 | `a12-snooze-menu` | Each snooze option shows its time. Next: click "Later today". | None recorded. |
| 15 | `a13-snoozed` | The conversation leaves the open list, and the list is empty. A message says "Conversation snoozed until 3:03 PM" with Undo. Next: the customer replies (no click). | Rows of the list: transform 150 ms ease-in-out. Message of the done action: opacity 400 ms ease. Message of the done action: transform 400 ms ease. |
| 16 | `a14-unsnoozed-by-customer-reply` | The conversation comes back to the top of the open list at once, and it opens. Next: click Close. | Rows of the list: transform 150 ms ease-in-out. |
| 17 | `a15-closed-toast` | The conversation leaves the open list, and a message says "Conversation closed". Next: the customer writes again (no click). | Rows of the list: transform 150 ms ease-in-out. Message of the done action: opacity 400 ms ease. |
| 18 | `a19-reopened-by-customer` | The customer writes again. The closed conversation comes back to the top of the open list. Next: click the row. | Rows of the list: transform 150 ms ease-in-out. |
| 19 | `a40-reopened-conversation-open` | The thread shows the earlier messages, the note and the new question at the end. Next: click Close. The rating automation is on. | None recorded. |
| 20 | `a41-closed-with-rating-request` | The conversation leaves the open list, and a message says "Conversation closed". The AI agent asks the customer for a rating. Next: the customer rates the conversation (no click). | None recorded. |
| 21 | `a42-rating-received` | The Status filter is on Closed. The conversation shows the rating Great and the comment of the customer at the end. The question has no answer yet. Next: type an answer and send it. | None recorded. |
| 22 | `a43-reply-to-away-customer` | The customer has left the site. The answer shows "Not seen · Now". About 1 min later, the support chat sends it to the customer by email. Next: the customer answers by email (no click). | None recorded. |
| 23 | `a44-email-answer-arrives` | The answer of the customer by email comes to the same conversation, with an email mark. The conversation is open again. Next: a new conversation of the same customer arrives (no click). | None recorded. |
| 24 | `a45-second-conversation-arrives` | A new row of the same customer comes at the top of the list. The older conversation stays under it. Unassigned changes to 1. This is the last state. | None recorded. |

The states with no recorded motion move nothing. A state that the customer side recorded or that is a sample has no agent picture:

| State | Source |
| --- | --- |
| `a07b-second-reply-sent` | No agent picture. `a08-reply-type-menu` shows the sent answer and the mark, and `c17-notification-while-closed` shows it on the customer side. |
| `a10a-customer-details` | `a03-conversation-open` (the Lead data group) and `c10-email-submitted` (the email). The rows of the group are a sample. |
| `a40-reopened-conversation-open` | `a19-reopened-by-customer` and `c22-customer-reopens-closed`. |
| `a41-closed-with-rating-request` | `a15-closed-toast` and the rating automation. |
| `a42-rating-received` | `c28-rating-submitted` (customer side). The agent view is a sample. |
| `a43-reply-to-away-customer` | Recorded. Grey bars hide the email address and the name of the account. |
| `a44-email-answer-arrives` | Sample. The customer side `c43-email-reply-sent` is a sample too. |
| `a45-second-conversation-arrives` | `c44-new-conversation-sent` (customer side). |

## Steps with no picture

| Between | Step | Where it is in the sketch |
| --- | --- | --- |
| `a07` and `a08` | The agent sends the second reply. | `a07b` shows the reply in the thread. |
| `a14` and `a15` | The agent opens the conversation, then clicks Close. | Close in `a14` goes to `a15`. |

The capture has no picture `a20`. The pictures of the pages for the AI agent, the knowledge base and the settings have no state.

## Motion notes

- The durations come from the recorded flow. Each one is "measured" there.
- `a12-snooze-menu` has no recorded motion. The snooze row of the recording gives the list and message motion of `a13`. So the sketch gives `a12` no motion. The assign menu `a11` has the recorded "overlay enter 150 ms linear".
- `a05-reply-sent` uses the same Send button colour change as `a04`, back to the empty button. The recording gives the change once for the row "Reply box", which has both pictures.
- The recording gives no motion for the settings, the AI agent and the knowledge base. So these pages have no states.
- The conversation head has no shadow motion. While the thread scrolls under the head, the head shows a line and a soft shadow at once.
- With reduced motion, the sketch shows each state at once.

## Layout by width

Each state works at the 5 review sizes. Each state starts on the column of its step. The list states (`a01`, `a02`, `a13`, `a14`, `a15`, `a19`, `a41`, `a45`) start on the list. `a10a-customer-details` starts on the details. The other states start on the conversation.

| Width | Layout | The way between the columns |
| --- | --- | --- |
| 1200 px and more (laptop 1280x800, large 1920x1080) | The list, the conversation and the details side by side. | None needed. |
| 760 to 1199 px (tablet 820x1180) | The list and one pane. The pane is the conversation or the details. | "Show the details" in the conversation head opens the details. "Back to the conversation" in the details head goes back. |
| Less than 760 px (phone 390x844), or a phone on its side (844x390) | One column at a time: the list, the conversation or the details. | "Back to the list" in the conversation head. "Show the details" and "Back to the conversation" as on a tablet. A click on the open row of the list opens its conversation. |

- On an upright phone the conversation head has 2 rows. Row 1 has Back, the name and Close. Row 2 has the icon actions.
- Below 1200 px, "Hide the list", "Hide the details" and "Open in a new window" are hidden. The pane buttons do their work there.
- The phone on its side gets one column because its height is only 390 px. Two columns would leave almost no room for the thread.
- The kit rows have no side margin, so no list or thread scrolls sideways at any size.

## Row alignment

- Line 1 of each row has the avatar, the name, the time and the actions. They are centred on one line. A long name ends with "…".
- Line 2 has the preview, under the name.
- The actions have no box.
- With a mouse, the actions show on hover or keyboard focus, in the place of the time.
- On touch, the row shows the time and "More actions". "Close" is the first item of that menu. This keeps room for the name on a tablet.
- Every row has the same actions.

## Controls that work in place

No control shows "Not in the capture". Each control changes the page in place or goes to a recorded state.

| Control | Result |
| --- | --- |
| Reply or note (the type button) | Opens a menu with Reply and Note. Note gives the composer a grey fill, the label "Only the team sees a note", the text "Write a note…" and the button "Add note". Reply changes it back. |
| Send | Is off until you type. Adds your reply to the thread with "Just now" and puts it in the row preview. |
| Add note | Is off until you type. Adds your note to the thread with the label "Note, only the team sees it". |
| Macros | Opens 3 saved replies. A choice puts its text in the composer and turns Send on. |
| More tools | Opens "Attach a file" and "Attach a link" only. A file shows as a chip. "Attach a link" opens a link field and a text field, and "Add link" or Enter makes a link chip. The × of a chip removes it. Send then adds the file or the link to the thread. |
| Expand the composer | Makes the composer taller. A second click makes it smaller. |
| Assign, and the Assignee value | Opens the "Assign to" window in place. A choice changes the Assignee, adds an event line and shows a message. |
| Snooze | Opens the "Snooze" window in place. A choice adds "You snoozed this conversation until …" and removes the row from the Open view. |
| Close | Adds "You closed this conversation", removes the row from the Open view and changes the button to Reopen. |
| Reopen | Adds "You reopened this conversation" and changes the button back to Close. In `a42` and `a43` the conversation is closed, so the button starts as Reopen. |
| Priority, Convert to ticket | Turn on or off, add an event line and show a message. |
| Grid icon of the conversation head | Opens the AI assistant in place, with the question "Can you tell me what happened in conversation …?" ready. Ask adds the question and a short summary of the thread. The close button, the backdrop and Escape close it. |
| More actions (head) | Opens "Mark as unread" and "Copy the link". |
| More actions (row) | Opens Close (touch only), "Mark as unread", Snooze and Assign for that row. |
| Close this conversation (row) | Closes that row, as Close does. |
| Hide the list, Hide the details | Hide or show the column, at 1200 px and wider. |
| Search the conversations | Opens one box with one border that holds the icon, the field and the clear button (×). Focus makes the same border thicker. The rows filter as you type, and the matched text is marked. When no row matches, the list says "No conversation matches “…”." The search icon in the list head closes the field. |
| View, Status, Sort | Each item filters or sorts the rows. "Created" and "Waiting longest" reverse the order. When no row matches, the list shows "No conversation matches this view." |
| A row | Opens its conversation. In `a45` the new row opens its own conversation with one customer message. |
| Team Inbox | Opens Unassigned, Support and Billing. A choice changes the value and adds an event line. |
| See all | Shows 3 more attributes. The button then reads "See fewer". |
| Add a subject, follower, topic, name, phone number | Open a text field. Enter or a click outside saves the text. Escape cancels. |
| Dismiss the message | Hides the message. |
| Escape | Closes an open Assign or Snooze window first, and stays in the state. |

- In `a08`, the item Reply is the type that is already chosen, so it closes the menu, as Escape does.
- The recorded gos stay: typing in `a03` goes to `a04`, Send in `a04` goes to `a05`, and so on. In `a10` and `a10a`, Assign and Snooze go to `a11` and `a12`, as recorded.
- "Open in a new window" is not in the sketch. It has no state to open in a sketch.

## The details pane

Each section of the details pane opens and closes, and each has content with sample data. The customer is `mira@example.com`, in Lisbon, with the user id u-48213.

| Section | Content |
| --- | --- |
| Lead data | 7 facts. |
| Recent conversations, Lead segments, Recent page views | Lists. |
| Lead notes | An "Add a note" field. Enter adds the note. |
| Lead tags, Conversation tags | A + button that opens a tag menu. The × of a tag removes it. |
| Similar conversations | A Search button that opens a field that filters the list. |

## Checks

- `capture.py compare`: 0 failures in 24 states.
- State review at phone 390x844, phone landscape 844x390, tablet 820x1180, laptop 1280x800, large 1920x1080 and laptop dark: 0 states with issues and no console errors. The review fails a state for sideways scroll in any scroll box. It also fails a control outside the screen, unless a scroll box holds the control.
- Step bar check: no state shows a step bar, a Next or Back button, or "Step n of N".
- Click test, from a fresh load of each state: 963 clicks each at laptop and large size, 753 at tablet size, and 446 each at phone and phone landscape size. No click has no response. The grid icon opens the AI assistant in each state that has a conversation. Controls behind an open Assign or Snooze window are not clicked, because that window is the step.
- At laptop and large size the row actions show only on hover, so the click test does not see them. A separate hover test closed a row and assigned a row from its menu.
- Scenario test, 48 steps at each of the 5 sizes, all pass. The steps type a reply and send it, switch to Note and add a note, assign, snooze, close and reopen. They also filter, sort, search, open the second row in `a45`, use Macros and Attach, close a window with Escape, and change Team Inbox and See all. They open the AI assistant with the question and ask for a summary. More tools has only "Attach a file" and "Attach a link". The × removes the file chip, and a link chip sends a link. The search marks 2 matches of "page". The clear button shows all rows, and "zzz" shows the empty text. Each section of the details pane has content and opens and closes. The tag menu adds a tag, and × removes it. A lead note is added. The Similar search for "missing" finds 1 conversation. The head line shows only while the thread scrolls under the head. A state that you leave goes back to its recorded form.
- Each state id has at most 40 characters of a-z, 0-9 and -.
