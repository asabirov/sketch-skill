# Updates panel

Captured: 2026-12-01, recorded by an agent
Best for: a product that changes often, where the people who use it each day learn what is new without a visit to a different site. A panel below its own button in the top bar lists the news of the product, the newest first. Use it for news that the maker of the product sends to each person. Do not use it for notifications, which are the events of a person's own work.
Platforms: all
Row opens: on the record's own page. The link of a news item opens the page of the new part.
Patterns: none
Related: `data/filterable-list` holds the things that a person must do. `settings/notification-settings` sets which events reach a person. This panel holds the news of the product, and each person gets the same list. `notifications/notification-panel` lists the events of one person's own work, and each row has the same look. `notices/inline-notice` gives one fact on the page that it is about, and this panel lists the news of all pages. `layouts/app-frame` holds the button of this panel.

## States

- `closed`: the top bar has a button with a megaphone and the name "Product news". The button has a small dot, because one news item or more is unread. The bell of the notifications is a different button beside it. Opens on: the address of the product, or a click outside the panel.
- `panel-open`: a panel below the news button, over the page. The button has a wash while the panel shows. The head of the panel has the title "Product news" and a round icon button with 2 check marks, which marks all as read. Each news item has a date, a remove button, 1 to 4 lines of text and one link to the new part. An unread item has a small dot before its date. The head stays, and the list scrolls when it is taller than the screen. Opens on: a click on the news button.
- `item-hover`: the item under the pointer has a wash, and its link has a line below it. Opens on: the pointer on an item.
- `remove-hover`: the remove button of the item has a round wash that is darker than the wash of the item. Opens on: the pointer on the remove button.
- `item-focus`: an outline goes around the full item, and its link has a line below it. Opens on: the Tab key. The capture does not show which part of the item has the focus. In the sketch the link has it.
- `closed-focus`: the panel is closed, and the news button has the focus and keeps its dot. Opens on: Escape, or a second click on the news button.
- `link-opens`: the page of the new part takes the place of the page. The panel is closed. The news button keeps its dot, so the use of a link marks no item as read. Opens on: the link of a news item.
- `item-removed`: the list has one item less, and the later items go up. Drawn by the agent, because a removed item changes the data of the account. The source shows no such state. Opens on: the remove button of an item.
- `all-read`: no news item has a dot, the news button has no dot, and the button with 2 check marks is off. Drawn by the agent, because this button changes the data of the account. The source shows no such state. Opens on: "Mark all as read".
- `closed-read`: the news button has no dot. Drawn by the agent, because the source shows the closed button only with its dot. Opens on: the panel closed after "Mark all as read".
- `empty`: the panel has its title and one line that says where news shows. Drawn by the agent, because the source shows no such state. Opens on: the last news item removed.
- `new-item`: a new item is the first of the list and has a dot, and the news button gets its dot again. No message shows over the page, and the button shows no count. Drawn by the agent, because no news arrived during the capture. The source shows no such state. Opens on: news that arrives while the page is open.

## Transitions

- `closed` to `panel-open`, and back. Trigger: a click on the news button, Escape, or a click outside the panel. Moves: the panel shows and goes at once. 0 ms, none. estimated. The recorder read no transition on the panel in 3 records of the open step and in 1 record of the close step. It can miss a transition that is shorter than its interval.
- `panel-open` to `item-hover`, `remove-hover` and `item-focus`. Moves: the wash, the line of the link and the outline show at once. 0 ms, none. estimated. The record has no step for these states.
- `panel-open` to `link-opens`. Trigger: the link of an item. Moves: nothing. The new page takes the place of the page. 0 ms, none. estimated. The record of this step has only the motions of the new page.
- `panel-open` to `all-read`. Trigger: a click on the button with 2 check marks. Moves: each dot goes at once. 0 ms, none. estimated.
- `panel-open` to `item-removed`. Trigger: the remove button of the item. Moves: the item goes, and the list closes the gap at once. 0 ms, none. estimated.

## Hard cases

- Many news items: the panel is at most as tall as the screen and scrolls inside. The end of the list is not known. The picture for it shows the end of the page with the panel closed. In the sketch the list ends after its last item, with no more part.
- Old news: the list keeps old news items with their full date and the year, so a person who was away reads what they missed.
- Long text: a news item has at most 4 lines. More text belongs on the page of the link.
- Narrow screen: the capture has no narrow picture. Drawn by the agent: the panel is as wide as the screen allows, and the news button shows its glyph only.
- Touch screen: no pointer rests on an item, so no item has a wash.
- A product with notifications: the top bar has 2 buttons. The bell opens the notifications, and it can show a count. The megaphone opens the product news, and it shows a dot only.
- A message that needs an action, such as a planned stop of the service or a new rule to accept: it is not product news. Show it as a notification or as `notices/full-page-notice`.
- An event of the person's own work, such as a mention or a request: it never goes into this panel.
- No link: a news item about a change without a page has no link.

## Notes

- Product news or notifications. Product news is a message of the maker of the product: a new part, a changed part or a new name. Each person gets the same list, no item asks for an action, and a person who reads none loses nothing. A notification is an event of the person's own work: a mention, a request, an approval or a failed job. Each person gets their own list, and a row points at a record to act on.
- Keep the 2 apart. Product news has its own button, its own glyph and its own name. The bell and the word "Notifications" stay with the notifications. Never mix the 2 kinds in one list, because a person then learns to ignore the list.
- In the source, a bell opens this panel under the name "Updates", and the source has no list of notifications in its top bar. The sketch has the megaphone and the name "Product news". So a product that has notifications, or adds them later, does not have 2 bells. The sketch draws the bell only to show the 2 buttons side by side.
- The bell of the source has no words, so it shows its name in a small label below it while it has the focus. The news button of the sketch shows its name, so it needs no such label.
- Each news item has one sentence about the use of the change and one link that opens the new part. The panel is a way into the product, and it is not a text to read.
- The dot on the news button is the only signal. The panel does not open without a request, and it does not show a count. A count says "work waits for you", and that is the job of the notifications.
- A person can remove one news item, or mark all as read. The two actions keep the list short without a settings page.
- The use of a link does not mark its item as read. Only the button with 2 check marks and the remove button change the dot.
- What moves: a dot that goes moves no other part. The wash and the outline of an item move no part. A removed news item lets the later items go up.
- Local components: `sketch-icon-button soft` is the round button that marks all as read. `sketch-button quiet` is the news button. `sketch-dot` is the dot of the news button and of each unread news item. Glyphs: `check-double`, `megaphone` for the news button, and `gear` for the settings.
- Parts of the source that the sketch leaves out: the text of the source's news and the names of its parts. The page in `link-opens` is a plain box.
