# Inbox

Captured: 2026-12-03, recorded by an agent
Best for: a product that sends a person many notifications each day, where the person works through them in one place: reads one, puts one off to a later time, puts one away, and comes back to the ones that were put off.
Row opens: on the record's own page. The source shows no row that opens, so this value is the choice of the designer.
Layer: region
Contains: the group for the hours of `settings/notification-settings`, as a card in the preferences page of the panel. The sketch shows a plain box with its name there.
Opens: nothing. The preferences are a page inside the panel.
Related: `notifications/notification-panel` is for a person who only reads the newest events. It has a bell, a read mark and one archive button, and it has no snooze, no views and no tabs. `notifications/updates-panel` lists the news of the product, and each person gets the same list. `settings/notification-settings` is the full settings page of a product. `data/filterable-list` has tabs and a filter for a list on a page.

## States

- `closed`: an inbox button in the top bar. It is an icon button with the icon of an inbox tray, not a bell. The button has a dot while a notification is unread. It shows no number. Opens on: Escape, a click outside the panel, or a second click on the inbox button.
- `panel-open`: a panel under the inbox button. Its head has the name of the view with a caret, a button for more actions and a cog. Under the head are tabs: one for all notifications with the count of the unread ones, and one for each kind. The chosen tab has a line under it and bold text, and it has no fill. Each row has an avatar, a title in bold, one sentence, and 1 or 2 buttons when the event has an action. The time stands at the end of the title line. An unread row has a dot after the time. The newest row is first. Opens on: a click on the inbox button.
- `row-hover`: the row under the pointer has a wash. Its time and its dot give place to a bar of 3 small icon buttons at the end of the title line: mark as read, snooze and archive. The bar covers no text of the row. Each button has a tooltip with its name. Opens on: the pointer or the focus on a row.
- `row-read`: the row has no dot, and the count is one less. The first button of its bar changes to "Mark as unread". Opens on: a click on "Mark as read".
- `snooze-menu`: a menu under the snooze button, with 3 times and "Custom time". Each time has its day and hour at the end of its line. Opens on: a click on the snooze button of a row.
- `snooze-custom`: a box with a month, a time field, "Cancel" and "Apply". "Apply" is disabled until the person chooses a day. Opens on: a click on "Custom time".
- `row-snoozed`: the row is gone from the list, and the count is one less. Opens on: a click on a time in the snooze menu.
- `view-menu`: a menu under the name of the view, with 4 views: unread and read, unread only, snoozed, and archived. The view that shows has a check. Opens on: a click on the name of the view.
- `view-snoozed`: the head has the name "Snoozed" and no button for more actions. The tabs stay. Each row says how long it stays snoozed, with a clock. Its one button is "Unsnooze". Opens on: a click on "Snoozed" in the view menu.
- `view-archived`: the head has the name "Archived" and no button for more actions. The first tab has the count of the unread archived rows, and no count when none is unread. The one button of a row is "Unarchive". Opens on: a click on "Archived" in the view menu.
- `tab-chosen`: the list shows only the rows of one kind. Opens on: a click on a tab.
- `more-menu`: a menu with 3 actions for many rows: mark all as read, archive all, and archive read. Opens on: a click on the button for more actions.
- `all-read`: no row has a dot, the first tab has no count, and the inbox button has no dot. The rows stay, because this view shows the unread and the read rows. Opens on: a click on "Mark all as read".
- `closed-read`: the inbox button with no dot. Opens on: the panel closes after `all-read` or `empty`.
- `preferences`: a page inside the panel, in the place of the list. Its head has a back arrow and the title. It has a card for all notifications, a card for the allowed hours, and a card for each kind of notification. Each card has a switch for each channel, and the switches of one card stand on one line. The page fits in the panel, so it has no scroll bar. Opens on: a click on the cog.
- `empty`: the list gives place to 5 pale rows and one sentence. The head and the tabs stay. Opens on: the last row leaves the list, or a view or a tab has no row.
- `arrival`: a new row is first in the list, and the count is one more. Opens on: a new notification while the panel is open.
- `arrival-closed`: the icon of the inbox button swings one time, and its dot pulses. Opens on: a new notification while the panel is closed.

## Transitions

- `closed` to `panel-open`. Trigger: a click on the inbox button. Moves: the panel fades in and comes to its place (opacity and transform 150 ms, ease). measured. The start look is estimated.
- `panel-open` to `closed`. Trigger: Escape, a click outside the panel, or a click on the inbox button. Moves: the panel leaves with the same values (opacity and transform 150 ms, ease). measured.
- `panel-open` to `row-hover`. Trigger: the pointer on a row. Moves: the wash comes (background-color 160 ms, cubic-bezier(0.2, 0, 0, 1)). measured. The bar of buttons comes (opacity and transform 160 ms, cubic-bezier(0.2, 0, 0, 1)). measured. It leaves with 120 ms after a delay of 60 ms. measured. A tooltip comes with opacity 120 ms. measured. In the sketch the time of the row leaves and comes with the values of the dot. estimated.
- `row-hover` to `row-read`. Trigger: a click on "Mark as read". Moves: the dot leaves (opacity and transform 120 ms, cubic-bezier(0.4, 0, 1, 1)). measured. The new number of the count rolls in (top 220 ms, cubic-bezier(0.2, 0, 0, 1)). measured. A dot that comes back plays 160 ms, cubic-bezier(0.16, 1, 0.3, 1). measured.
- `row-hover` to `snooze-menu`, `panel-open` to `view-menu`, and `panel-open` to `more-menu`. Trigger: a click on the button of the menu. Moves: the menu comes (opacity and transform 160 ms, cubic-bezier(0.16, 1, 0.3, 1)). measured. It leaves with 120 ms, cubic-bezier(0.4, 0, 1, 1). measured. The caret of the view name turns (transform 160 ms, cubic-bezier(0.2, 0, 0, 1)). measured.
- `snooze-menu` to `snooze-custom`. Trigger: a click on "Custom time". Moves: the menu leaves (120 ms), and the box comes (160 ms), with the values of a menu. measured.
- `snooze-menu` to `row-snoozed`. Trigger: a click on a time. Moves: the count rolls (top 220 ms, cubic-bezier(0.2, 0, 0, 1)). measured. The capture read no motion for the row. In the sketch the row goes at once.
- `view-menu` to `view-snoozed`. Trigger: a click on "Snoozed". Moves: the count rolls to the count of that view (top 220 ms, cubic-bezier(0.2, 0, 0, 1)). measured.
- `view-menu` to `view-archived`. Trigger: a click on "Archived". Moves: with no unread archived row, the count of the inbox leaves (opacity and transform 120 ms, cubic-bezier(0.4, 0, 1, 1)). With an unread archived row, the count rolls to its number, as in `view-snoozed`. measured.
- `panel-open` to `tab-chosen`. Trigger: a click on a tab. Moves: the list leaves (opacity and transform 120 ms, cubic-bezier(0.4, 0, 1, 1)). Then the list of the new tab comes (160 ms, cubic-bezier(0.16, 1, 0.3, 1), after a delay of 120 ms). measured. The ink of the tab names changes (color 160 ms). measured, and not drawn.
- `more-menu` to `all-read`. Trigger: a click on "Mark all as read". Moves: each dot and the count leave (opacity and transform 120 ms, cubic-bezier(0.4, 0, 1, 1)). measured.
- `panel-open` to `preferences`, and back. Trigger: a click on the cog, or on the back arrow. Moves: the page that shows leaves (opacity and transform 120 ms, cubic-bezier(0.4, 0, 1, 1)). Then the new page comes (160 ms, cubic-bezier(0.16, 1, 0.3, 1), after a delay of 120 ms). measured.
- A list with rows to `empty`. Trigger: the last row leaves. Moves: the pale rows grow in (opacity and transform 600 ms, cubic-bezier(0.39, 0.24, 0.3, 1), after a delay of 300 ms). Then the sentence fades in (opacity 700 ms, the same easing, after a delay of 600 ms). measured.
- `panel-open` to `arrival`. Trigger: a new notification. Moves: the new row grows at the top of the list (height and opacity 220 ms, cubic-bezier(0.16, 1, 0.3, 1)). measured. The count rolls (top 220 ms, cubic-bezier(0.2, 0, 0, 1)). measured.
- `closed` to `arrival-closed`. Trigger: a new notification. Moves: the icon of the button swings one time (animation `swing`, 3000 ms, ease-in-out). measured, on the bell of the source. The dot on the button pulses with a ring, again and again (animation `pulse-shadow`, 1000 ms, ease-in-out). measured. The angles of the swing in the sketch are estimated.

## Hard cases

- No notifications: the `empty` state. A tab or a view with no row shows the same pale rows and sentence.
- New notification while the person works: the `arrival` and `arrival-closed` states. No toast names the new notification. The inbox button is the only sign while the panel is closed.
- 3 new notifications at one time: seen. Each row grows by itself, about 160 ms after the row before it.
- Many notifications: seen with 9 rows. The list scrolls inside the panel, and the head and the tabs stay. The list is the only part of the screen that scrolls. In the sketch the 5 sample rows fit in the panel on a laptop screen, so no scroll bar shows.
- Many kinds of notification: the preferences page of the source scrolls inside the panel when its open cards are tall. The sketch has 4 short cards that fit. A product with more kinds opens the full page `settings/notification-settings` from the cog.
- Many tabs: not seen. In the sketch the row of tabs scrolls sideways, as the kit does.
- An action in a row: a row can have a primary button and a second button under its sentence. The capture pressed the primary button of one row, and no page opened.
- A snoozed row that comes back: not seen. The capture did not wait for the end of a snooze time.
- A count above 9: not seen.
- Long text: not seen. In the sketch a sentence goes to a second line.
- Touch screen: a touch screen has no pointer. So the sketch shows the bar of buttons under the text of each row at all times there, with buttons of the full size. The time and the dot stay in view. Not seen in the source.
- Narrow screen: the capture has no narrow picture. In the sketch the panel is as wide as the screen with a margin of 8 px, and as high as the screen under the top bar.
- Keyboard: Escape closes the panel. Seen in the source. In the sketch Escape closes an open menu first, the arrow keys move in a menu, and the focus returns to the button of the menu.
- Reduced motion, failed read and slow network: not seen. The sketch plays no motion with reduced motion.

## Notes

- Job: the person empties the list. Each row has the 3 decisions next to it: it is read, it waits until later, or it is put away. The views show where a row went, and each view can give the row back.
- The row buttons replace the time and the unread dot under the pointer. So a row has no button column at rest, and the list stays calm.
- The row of the source has a title, a text, the buttons of the event and then the time. Its bar of row buttons is small and stands at the end of the title line. The sketch keeps the title line and the small bar. The designer's choice: the time stands at the end of the title line. So the bar has a place of its own, and it covers no text.
- Snooze is the part that the other notification patterns do not have. The menu gives 3 usual times with their day and hour, and a custom time for the rest.
- The view menu and the tabs are 2 different filters. The view says the status of a row: in the list, unread, snoozed or archived. A tab says the kind of the event. The tabs stay in each view.
- The button for more actions shows only in the views of the list. The snoozed view and the archived view have no action for many rows.
- The inbox button shows a dot with no number, and the count is on the first tab. The count is plain grey text with no fill. The owner said that the filled count of the source was too strong. After "Mark all as read" the button has no dot.
- The chosen tab has one mark. The source shows a line under the chosen tab and dark text, with no fill. The kit shows a line and bold text, and it adds a wash while the pointer is on a tab. So a chosen tab under the pointer has 2 marks: a fill and a line. The owner showed this fault. The sketch uses the kit's chosen tab, and it leaves the double mark as a finding for a later kit issue.
- The source plays each menu, dot, count and page as a keyframe animation that changes the opacity and the transform. The sketch plays the same values as transitions, so `transitions.json` names the 2 properties. The count of the source rolls with 2 animations, one for the old number and one for the new number. The sketch rolls only the new number.
- The page of the source shows a toast after the test button sends a notification. That toast confirms the send action of the test page. It is not a part of this pattern.
- The bell of the source has a second animation for its clapper, with the same 3000 ms. The inbox icon of the sketch has no such part, so the sketch plays only the swing. The swing on an inbox icon is the choice of the designer.
- The words in the sketch are fabricated: the names, the titles, the sentences, the tabs "Mentions" and "Requests", and the 3 snooze times. The calendar of the custom time shows a sample month.
- "Unread only" in the view menu is not drawn as a state. The capture saw it: the list shows only the unread rows.
- Not pressed in the capture: "Archive all" and the "Apply" button of the custom time. In the sketch "Archive all" opens `empty`, and "Apply" removes the row as a snooze time does. Each is the choice of the designer.
- Parts of the source that the sketch leaves out: the icon of each kind of event in a colour, the line of the product name at the foot of the panel, and the open and close of each card in the preferences.
- The preferences of the source are that each card is closed at first and shows a line with its channels. An open card has one row for each channel, and the page then scrolls inside the panel. The owner asked for no scroll bar there. So the sketch draws each card open, with its switches on one line, and the page fits in the panel.
- The preferences page is a short form of `settings/notification-settings`. A product with a full settings page can open that page from the cog, as `notifications/notification-panel` does.
- Keep these parts when the look changes: the 3 row buttons in place of the time and the dot, the snooze menu with its times, the view menu, the count on the first tab, and the motion of a new row.
- This pattern had a different name in an earlier draft.
- The sketch keeps one list of records, and each record has its own fields: archived or snoozed, read, and the snooze time. Each view, each filter, the count and the dot of the inbox button are drawn from that list. An action changes only the records, then each state is drawn again. So a row that moves to Archived or Snoozed shows there, and it returns to Inbox when the person moves it back. A state that the person opens from outside the sketch starts from its own records. A control of the sketch keeps the records.
- Glyphs: `inbox`, `cog`, `check-all`, `archive`, `unarchive`, `unread`, `clock` and `unsnooze`. New components for a later kit issue: `sketch-button quiet`, a menu inside a popover, a tooltip, and a count that rolls.
