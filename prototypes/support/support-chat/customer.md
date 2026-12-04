# Support chat: customer side, with no home tab and no help tab

Sketch: `customer.html`. It has 44 states. It draws the customer section of the recorded flow of a support chat, with its `c*` pictures. The agent side is in `agent.md`.

## How to use the sketch

- Each state has the name of its picture, such as `#c02-new-conversation-empty`.
- The page has its own state bar. The address `#state-id` shows a state, and a change of the address switches it. The screen has no step bar.
- In the screen, the control that the person used goes to the next state. Steps with no click, such as an agent reply, go on with the state bar.
- Every button does its work. A button that the capture did not use opens a state or changes the page in place.
- Escape closes the options menu.

## Decisions

- **No home tab and no help tab.** The chat window opens straight into a new conversation, as in the capture before the Home and Help spaces were added. There is no tab bar. Every other part of each screen stays.
- **Order.** The states follow the picture numbers. `c18b` comes after `c18`. The last step, "Close the chat window", goes back to `c01`.
- **Sample words.** The sketch has no brand, no logo and no personal data. The AI assistant of the recorded product is "AI agent". The workspace is "Northwind". The customer is `mira@example.com`, so the greeting is "Hello Mira". The agent name is "Alex Kim". The other words of the test conversation stay as recorded.
- **Pictures and colours.** A picture is a labelled box. The blue customer bubble is a filled bubble. The red line "New" is a dashed line. The red badge and the green "Active" dot are filled marks. The rating faces are line faces. A grey face is a faded face.
- **Hover.** `c18b` and `c25` show a pointer hover as a fixed state. In the sketch, the real hover also works.
- **Composer.** The composer has no emoji button and no GIF button. Attach a file, Record a voice message and Send stay.
- **Options menu.** More options in each conversation head opens the recorded options menu: Expand window, Search conversation and Download transcript. A new conversation shows only Expand window (`c03`).
- **Help article links.** A list "Articles that can help" shows under the first message of the customer, with 3 links. "Export a sketch as a PDF" is the recorded article. "Share a sketch with a link" and "Change the page size" are samples. The list has no search field, because the conversation view in the recording shows none. A link opens the article inside the window, as the recorded help tab opens an article (`c34`, `c35`). Back returns to the conversation. The list stays in the thread in each later state.

## States

| # | State | What shows, and the next step | Recorded motion into the state |
| --- | --- | --- | --- |
| 1 | `c01-launcher-closed` | Only the round launcher shows at the bottom right of the site. Next: click the launcher. | None recorded. |
| 2 | `c02-new-conversation-empty` | The chat window opens straight into a new conversation. Next: click More options. | Chat window frame: transform 300 ms cubic-bezier(0, 1.2, 1, 1). Chat window frame: opacity 83 ms ease-out. Launcher icon: opacity 80 ms linear. Launcher icon: transform 160 ms linear. Chat window content: opacity 320 ms linear, delay 230 ms. Loading spinner: spin 600 ms linear, loop. |
| 3 | `c03-conversation-options-menu` | The menu shows one option. Next: click Expand window. | None recorded. |
| 4 | `c04-expanded-window` | The window is wider and taller. Next: click Back to see the messages. | Chat window frame: width 200 ms ease. Chat window frame: height 200 ms ease. Chat window frame: max-height 200 ms ease. |
| 5 | `c05-messages-list-empty` | The list has no conversations. Next: click Send us a message, then type the question. | Messages panel: transform 150 ms ease, delay 150 ms. Messages panel: opacity 150 ms ease, delay 150 ms. |
| 6 | `c06-composer-typed` | The question is in the box. The send button becomes active. Next: press Enter or click Send. | Send button: background-color 200 ms ease. Send button: color 200 ms ease. |
| 7 | `c07-message-sent-0s6` | The question is a bubble on the right. "Waiting for a teammate" shows. Next: article links arrive under the question (no click). | New message: message-in 400 ms linear. Bubble details: max-height 300 ms ease. Bubble details: opacity 300 ms ease. Footer: transform 150 ms ease-in-out. |
| 8 | `c07a-article-links` | A list "Articles that can help" shows under the question, with 3 links. Next: click "Export a sketch as a PDF". | None recorded. |
| 9 | `c07b-article-open` | The article opens inside the window: back, expand, close, title, lead, author, update time, table of contents, text and "Did this answer your question?" with 3 faces. Next: click Back. | Panel: opacity and transform 300 ms ease-out, the recorded motion of `c34`. Skeleton: 50 ms. |
| 10 | `c07c-article-back` | The conversation shows again. The link "Export a sketch as a PDF" shows "Opened". Next: the bot lines arrive in less than 3 s (no click). | None recorded. |
| 11 | `c08-after-send-3s` | The bot asks for an email. Next: type the email in the field. | New message: message-in 400 ms linear. Bubble details: max-height 300 ms ease. Bubble details: opacity 300 ms ease. |
| 12 | `c09-email-form-filled` | The email is in the field. Next: click the arrow. | None recorded. |
| 13 | `c10-email-submitted` | The card says "You will be notified here and by email". Next: the agent starts to type (no click). | Card controls: max-height 400 ms ease, delay 1000 ms. Card controls: opacity 300 ms ease, delay 1000 ms. Save spinner: spin 600 ms linear, loop. |
| 14 | `c11-agent-typing` | A grey bubble with 3 dots shows on the left. Next: the reply arrives (no click). | Typing bubble: enter 300 ms linear. |
| 15 | `c12-reply-arrives-0s5` | The agent joins. The header shows the agent and "Active". The waiting line goes away. Next: wait (no click). | Bubble details: max-height 300 ms ease. Bubble details: opacity 300 ms ease. Bubble details: margin 300 ms ease. |
| 16 | `c13-reply-arrived` | The time line under the bot lines goes away. Next: click Attach a file and choose a picture. | Bubble details: max-height 300 ms ease. Bubble details: opacity 300 ms ease. Bubble details: margin 300 ms ease. |
| 17 | `c14-attachment-staged` | The picture is above the box with a remove button. Next: type the caption, then click Send. | Picture: transform 200 ms ease-out. |
| 18 | `c15-attachment-sending` | The picture is a bubble on the right. It uploads. Next: the caption arrives (no click). | Picture: transform 200 ms ease-out. |
| 19 | `c16-attachment-sent` | The caption is under the picture. "Not seen yet · Just now" shows. Next: click More options. | Picture bubble: max-height 300 ms ease. Picture bubble: opacity 300 ms ease. Caption bubble: max-height 300 ms ease. Caption bubble: opacity 300 ms ease. |
| 20 | `c16a-options-in-conversation` | In a conversation, the menu shows 3 options: Expand window, Search conversation and Download transcript. Next: click Search conversation. | None recorded. |
| 21 | `c16b-search-open` | A search row shows under the head: the field, the count 0/0, Previous match and Next match off, and Close. Next: type "menu". | The search field fills in 150 ms ease. |
| 22 | `c16c-search-typed` | The count is 1/1. The word is marked in the message. Previous match and Next match are on. Next: click Close the search. | Next match gets its colour in 150 ms ease. |
| 23 | `c16d-search-closed` | The search row closes and the mark goes away. Next: click More options, then Download transcript. | None recorded. |
| 24 | `c16e-transcript-downloaded` | The menu closes. The browser downloads a .txt file with the messages. The chat window shows no message. Next: click Close. The agent replies while the chat window is closed. | None recorded. |
| 25 | `c17-notification-while-closed` | A card above the launcher shows the reply. The launcher shows the badge 1. Next: click the card. | Card frame: height 400 ms cubic-bezier(0.4, 0, 0.2, 1). |
| 26 | `c18-opened-from-notification` | The conversation opens. A line "New" is above the unread reply. Next: point at Back. | Chat window frame: transform 300 ms cubic-bezier(0, 1.2, 1, 1). Chat window frame: opacity 83 ms ease-out. Launcher icon: opacity 80 ms linear. Launcher icon: transform 160 ms linear. Chat window content: opacity 320 ms linear, delay 230 ms. Loading spinner: spin 600 ms linear, loop. |
| 27 | `c18b-new-divider-back-hover` | The Back button shows its hover colour. Next: click Back. | None recorded. |
| 28 | `c19-messages-list-one` | The list has one row: the avatar and the name of the agent, the AI title "PDF Export" and the age. Next: the agent snoozes the conversation (no click). | Messages panel: transform 150 ms ease, delay 150 ms. Messages panel: opacity 150 ms ease, delay 150 ms. |
| 29 | `c20-customer-while-snoozed` | The customer sees no change. Only the time changes to 1m. Next: click the row, then send "Thanks, that worked." The agent closes the conversation. | None recorded. |
| 30 | `c21-after-agent-closed` | The customer sees no change. There is no rating request by default. Next: type a new question, then send it. | None recorded. |
| 31 | `c22-customer-reopens-closed` | The same thread continues. The header returns to the AI agent. Next: the agent closes the conversation again, with the rating automation on (no click). | None recorded. |
| 32 | `c23-rating-arrives-1s` | There is no change yet. The rating card arrives more than 4 s after the close. Next: wait (no click). | New message: message-in 400 ms linear. Bubble details: max-height 300 ms ease. Bubble details: opacity 300 ms ease. Footer: transform 150 ms ease-in-out. |
| 33 | `c24-rating-prompt` | The bot asks for a rating. The card shows 5 faces. Next: point at the face Great. | None recorded. |
| 34 | `c25-rating-hover` | The face under the pointer gets its colour and its name. Next: click Great. | Rating card: max-height 300 ms ease. Rating card: opacity 300 ms ease. |
| 35 | `c26-rating-chosen` | Great stays coloured and larger. A row "Tell us more…" slides in. Next: type a comment. | Face under the pointer: opacity 300 ms ease. |
| 36 | `c27-rating-comment-typed` | The comment is in the row. Next: click the send arrow of the card. | Card frame: height 340 ms ease. |
| 37 | `c28-rating-submitted` | The card shows the rating and the comment. Next: click Close, then leave the site. | None recorded. |
| 38 | `c40-customer-left-site` | The customer closed the site. The agent replies in the inbox: "Yes. Open File, then Export, then choose All pages." The reply is not seen. Next: about 1 min later, the support chat sends the reply by email. Click Open the email. | None recorded. |
| 39 | `c41-reply-email` | The email "Re: Hi, how do I export my sketch as a PDF?" comes from "AI agent from Northwind". It shows the reply and "Reply directly to this email or through our chat window". It arrives about 1 min after the reply. Next: click Reply. | None recorded. |
| 40 | `c42-email-reply-typed` | The customer types an answer under the email. This step is a sample: the test sent no email from the customer address. Next: click Send. | None recorded. |
| 41 | `c43-email-reply-sent` | The answer is under the email as sent. This step is a sample. Next: the customer comes back to the site later and opens the chat window. | None recorded. |
| 42 | `c44-new-conversation-sent` | The launcher opens a new conversation, as in step 2. The customer sends a new question. "Waiting for a teammate" shows. Next: click Back. | The send motion of `c07`. |
| 43 | `c45-messages-list-two` | The new conversation is on top. The older one "PDF Export" is under it. Each row has the avatar and the name of who answered, the AI title and the age. Next: click "PDF Export". | The panel slides and fades in, 150 ms ease after 150 ms, as in `c19`. |
| 44 | `c46-older-conversation-open` | The older conversation opens with all its messages and the rating. The email answer at the end is a sample. Next: click Close. Only the launcher stays (back to step 1). | The panel slides and fades in, 150 ms ease after 150 ms, as in `c19`. |

The close from `c28` back to `c01` has this motion: Card content: opacity 200 ms ease-in-out. Chat window frame: transform 300 ms cubic-bezier(0, 1.2, 1, 1). Chat window frame: opacity 83 ms ease-out. Launcher icon: opacity 80 ms linear. Launcher icon: transform 160 ms linear. The sketch runs the close motion only after a close from an open window.

## Left-out pictures

| Picture | Reason |
| --- | --- |
| `c30-chat-home` | home or help tab |
| `c31-messages-tab-empty` | home or help tab |
| `c32-help-tab` | home or help tab |
| `c33-help-search-results` | home or help tab |
| `c34-article-open` | home or help tab. It is drawn as `c07b-article-open`. |
| `c35-article-end-reactions` | home or help tab. It is drawn as `c07b-article-open`. |
| `c36-article-reaction-chosen` | home or help tab |

## Steps with no picture

| Between | Step | Where it is in the sketch |
| --- | --- | --- |
| `c01` | On the first load, a card "Need help? The team will reply as soon as they can" shows next to the launcher. The recording saw it in the page text only. | Not drawn, because no picture shows it. |
| `c05` and `c06` | The customer clicks "Send us a message" and types the question. | "Send us a message" in `c05` goes to `c06` with the text in the box. |
| `c14` and `c15` | The customer types the caption "I see this menu, but no PDF option." and sends. | Send in `c14` goes to `c15`. |
| `c16` and `c17` | The customer closes the chat window. The agent replies. | Close in `c16` goes to `c17`. |
| `c20` and `c21` | The customer opens the conversation and sends "Thanks, that worked.". The agent closes the conversation. | The row in `c20` goes to `c21`. |
| `c22` and `c23` | The agent closes the conversation again, with the rating automation on. | The state bar. |

The states `c07a`, `c07b`, `c07c`, `c16d`, `c40`, `c42` and `c43` have no recorded picture. `c07b` is drawn from the recorded article pictures `c34` and `c35`.

## Motion notes

- The durations come from the recorded flow. Each one is "measured" there, except where this file says "estimated".
- `c03` has no motion. The capture read no motion for the menu.
- `c07`, `c22` and `c44` use the motion of "Message sent". In `c22` there is no waiting line, so the footer motion moves the message box.
- `c08` uses the new message and bubble details motion of "Message sent" for the bot lines. The footer is already there, so it does not move. The bot lines arrive in less than 3 s (estimated).
- `c10`: the field and the arrow fold away after 1000 ms. The spinner turns while the email saves.
- `c12` and `c13`: the time line under a bubble grows or folds with max-height, opacity and margin.
- `c14` to `c16`: the staged picture and the sent picture grow with transform. The picture bubble and the caption bubble open with max-height and opacity.
- `c17`: the card arrives about 1 s after the agent sends (estimated). The close motion also runs, because the customer closed the window.
- `c23` has no motion. The rating card arrives more than 4 s after the close (estimated), so `c24` has the card motion.
- `c26`: the "Tell us more…" row grows in height in about 340 ms. The recording gives no easing, so the sketch uses ease.
- `c20` and `c21` have no motion. The customer sees no change.
- `c07a` and `c07c` have no motion. `c07b` uses the recorded motion of `c34`.
- Left out: the hover colours of the head buttons and menu items (150 ms and 300 ms ease), and the focus ring of the composer (100 ms ease-in).
- With reduced motion, the sketch shows each state at once.

## Notes on the email and the previous conversations

- The agent sent the reply from the inbox while the customer was away. The support chat sent the email about 1 min later to the email that the customer gave in the chat window.
- The sender name was the AI agent name and the workspace name, not the name of the teammate who replied.
- The subject was "Re: " and the first message of the customer. A grey bar hides the email address in `c41`.
- The customer answer by email (`c42`, `c43`) is a sample. The task allowed test messages only between the trial inbox and its chat window, and only reading in the email account. So the test sent no email from the customer address. The email says "Reply directly to this email or through our chat window". The capture does not show where an email answer appears in the chat window. The sketch puts it at the end of the older conversation with the label "By email", as a sample.
- The trial asked again for an email in each new conversation of the test visitor. The test page keeps no visitor cookie after a reload. So the list of 2 conversations in the recording has 2 new test conversations, both with "Asked for Email" as the last line. The sketch uses the conversation of the flow as the older one. The last line of "PDF Export" is the email answer (sample).
- The download of the transcript (`c16e`) gives a .txt file with the messages. The chat window shows no message.

## Full screen on a phone

A reference support chat was opened on a local test page in the Playwright headless shell with an Android Chrome user agent. Nothing was sent. At 390x844 the chat window fills the screen (390x844). The head has Back, the team avatar, the team name, the reply time and Close. The head has no More button in an empty new conversation, and the launcher is hidden. At 844x390 the chat window also fills the screen. At 820x1180 it is a floating window of 400x704 at the bottom right, with the launcher under it. At 1280x800 the window is 400x696. Two other support chats were recorded at the laptop size only, so they show no phone layout. One of them has a setting "hide on mobile" and an expanded view. The other has an expanded widget of 580 by 740 px.

The chat window opens full screen on a phone, so the sketch does the same:

- On a phone (less than 600 px wide, or less than 521 px high) the window fills the screen. It has no frame and no round corners. Close is in the head of each window.
- The launcher is hidden while the window is open. It shows again when the window is closed (`c01`, `c17`, `c40`).
- On a phone the window has no Expand window, because it already fills the screen. So an empty new conversation (`c02`, `c03`, `c04`) has no More options.
- On a tablet, a laptop and a large screen the window floats at the bottom right.

## Buttons that work in place

Each button below opens a state or does its work in place. The test finds no button left with the message "Not in the capture (sample)".

| Button | States | What it does |
| --- | --- | --- |
| Back to the messages (head of a conversation) | 28 | Opens the Messages list. Before the first message is sent (`c02`, `c03`, `c06`), the list is empty (`c05`). After that, the list has the conversation (`c19`). |
| Attach a file | 32 | Shows "Your device opens its file picker. The file then shows in the box." In `c13` it opens `c14-attachment-staged`. |
| Send, after you type your own text | 30 | Send turns on when the box has text. A click puts the message at the end of the thread. |
| More options in the expanded window (`c04`) | 1 | Opens a menu with Collapse window, which opens `c02`. |
| Expand window in the More options menu | 28 | Makes the window wider in place. The item then reads Collapse window. |
| Expand window in the article head (`c07b`) | 1 | Makes the window wider in place. |
| Search conversation in the More options menu | 27 | Opens the search row under the head. It counts the matches, and Previous match and Next match move between them. Close the search removes the row. |
| Previous match and Next match (`c16b`, `c16c`) | 2 | Move between the matches of the search text. |
| Download transcript in the More options menu | 27 | Shows "Transcript downloaded". On a phone the note is under the head, so it does not cover More options. |
| The article links "Share a sketch with a link" and "Change the page size" | 21 | Show that the article opens in the window, as the PDF article does. The capture has only the PDF article, so these links open no state. |
| The rating faces other than Great (`c24` to `c27`) and the article reactions No, Partly and Yes (`c07b`) | 5 | Mark the chosen face in place. In `c24` and `c25`, Great opens `c26`. |
| Dismiss the message on the notification card (`c17`) | 1 | Hides the card. The launcher keeps its count. |
| "our chat window" in the email (`c41` to `c43`) | 3 | Opens the conversation in the chat window (`c46`). |
| Send us a message in the list with 2 conversations (`c45`) | 1 | Opens a new conversation (`c02`). |

## Back controls

- Conversation: the Back button in each conversation head opens the Messages list (see the table above). In `c04`, `c18`, `c18b`, `c44` and `c46` it opens the state of the recording.
- Article (`c07b`): "Back to the conversation" opens `c07c`.
- Older conversation (`c46`): Back opens the list with 2 conversations (`c45`).
- Search (`c16b`, `c16c` and the search row of any conversation): "Close the search" is the back control. It removes the row and shows the conversation again (`c16d`). It keeps the close mark of the recording.
- Messages list (`c05`, `c19`, `c20`, `c45`): this prototype has no Home space, so the list is the top screen. Its head has no back control, and needs none.
- Each conversation has the Messages list above it. The phone picture of the reference chat also shows Back in an empty new conversation.

## Checks

- `capture.py compare`: 0 failures in 44 states.
- State review at phone 390x844, phone landscape 844x390, tablet 820x1180, laptop 1280x800, large 1920x1080 and laptop dark: 0 states with issues and no console errors. The review fails a state for sideways scroll in any scroll box. It also fails a control outside the screen, unless a scroll box holds the control.
- Step bar check: no state shows a step bar, a Next or Back button, or "Step n of N".
- Click test: the test clicks each visible button, link and menu item of each state, one at a time from a fresh load. A click passes when it opens a state, opens or closes a menu, shows a message, or changes the page in place. Results: 377 clicks each at tablet, laptop and large size, and 305 each at phone and phone landscape size. No click has no response. The phone has fewer clicks because it has no Expand window.
- Each state id has at most 40 characters of a-z, 0-9 and -.
