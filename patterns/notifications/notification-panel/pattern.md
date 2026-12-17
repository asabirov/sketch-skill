# Notification panel

Captured: 2026-12-02, recorded by an agent
Best for: a product where events of a person's own work arrive while the person does a different job: a mention, a request, an approval or a finished job. The person sees at once that an event came, reads the newest events without a change of page, and goes to the record of one event.
Platforms: all
Row opens: on the record's own page. The source shows no row that opens, so this value is the choice of the designer.
Layer: region
Contains: toast of a new notification (optional). It has no pattern of its own. This record owns its words, its place and its time.
Opens: `settings/notification-settings`, from the cog in the head of the panel, in the base and in each variation.
Patterns: none
Related: `notifications/updates-panel` lists the news of the product, and each person gets the same list. This panel lists the events of one person's own work, and each row has the same look. `settings/notification-settings` sets which events reach a person, and when. `notices/toast` is the toast about the page that shows it. `notifications/inbox` is for a person who works through many notifications: its button in the top bar has an inbox icon, its rows have buttons to snooze and to archive, and its head has a menu of views.

## States

- `closed`: a bell in the top bar with the count of the notifications in the panel. The count is always the number of rows. With no notification the bell has no count. Drawn by the agent. The source shows no closed panel: its list is open under the bell at all times. Opens on: Escape, a click outside the panel, or a second click on the bell.
- `panel-open`: a panel under the bell. Its head has the title and 2 icon buttons. The button with an archive box has the name "Archive all". The cog opens the notification settings. Each row has an avatar, one sentence with the name of the actor, a quote when the event has text, and a time. Each row has the same look. The name of the actor is bold in each row. No row has a dot. The newest row is first. Opens on: a click on the bell.
- `row-hover`: the row under the pointer has a wash, and an archive button shows at its end. Opens on: the pointer or the focus on a row.
- `row-opens`: the page of the record that the notification names. The panel is closed. The row stays in the panel, so the count does not change. Drawn by the agent. The source shows no such state, because the capture opened no row. Opens on: a click on the sentence of a row.
- `empty`: the head keeps only the title and the cog. The list gives place to a short heading and one sentence that says what shows here. Opens on: a person who got no notification yet.
- `arrival`: a new notification comes while the panel is open. The count on the bell is one more. The new row is first in the list, with the time "Now". A toast in the end corner at the foot of the screen has a mark, a short title and the sentence of the event. The toast leaves after about 4 s. Opens on: a new notification.
- `arrival-closed`: a new notification comes while the panel is closed. The count on the bell is one more, and the same toast shows. Drawn by the agent. The source shows no closed panel. Opens on: a new notification.
- `arrival-quiet`: the count and the new row change, and no toast shows. Opens on: a new notification that the product sends with no toast. In the sketch it also opens on a click on the bell after `arrival-closed`.
- `archive-all-done`: each row is archived. The list gives place to a mark and the sentence "You are all caught up". The head keeps only the title and the cog, and the bell has no count. No toast shows, and the panel has no Undo. Drawn by the agent. No source shows this state. The owner chose the archive button, with the words "without undo". Opens on: a click on "Archive all", or the archive button of the last row.

## Transitions

- `closed` to `panel-open`, and back. Trigger: a click on the bell. Moves: not seen. The source shows no closed panel, so the sketch shows the panel at once.
- `panel-open` to `row-hover`. Trigger: the pointer on a row. Moves: the archive button fades in (opacity 200 ms, ease-in-out). measured. The wash shows at once: the capture read no record for it.
- `panel-open` to `archive-all-done`. Trigger: a click on "Archive all". Moves: nothing. The list gives place to the sentence at once. 0 ms, none. estimated. No source shows this change.
- `panel-open` to `arrival`. Trigger: a new notification. Moves: the count and the new row show at once. 0 ms, none. measured. The toast comes from below and fades in (transform 400 ms, ease, and opacity 400 ms, ease). measured. It leaves with the same values. measured. It stays about 4 s. estimated, from the frames.
- `closed` to `arrival-closed`. Trigger: a new notification. Moves: the values of `arrival`. estimated. The source shows no closed panel.
- `panel-open` to `arrival-quiet`. Trigger: a new notification with no toast. Moves: nothing. The count and the row show at once. 0 ms, none. measured.
- `panel-open` to `row-opens`. Trigger: a click on the sentence of a row. Moves: not seen. The capture opened no row.
- `row-hover` to the list without that row. Trigger: the archive button. Moves: not seen. The capture did not press it. In the sketch the row goes at once, and the last row opens `archive-all-done`.

## Hard cases

- No notifications: the `empty` state for a person who got none yet, and the `archive-all-done` state for a person who archived each one. In these states the head has no archive box, because the list has no row.
- Archive all by mistake: the panel has no Undo and asks no question first. This is the owner's choice. A product that keeps the archived notifications needs a full list where the person finds them again. The sketch has no such list in the base.
- Opened notifications: a row that the person opens stays in the list with the same look, and the count stays. The panel has no read and no unread state. The owner removed it. A person who wants an empty list archives all.
- New notification while the person works: the `arrival` and `arrival-closed` states. The person does not lose the place on the page.
- 2 new notifications in a short time: the capture sent 2 with the pointer on a row, and no toast showed. The cause is not known.
- Many notifications: the capture saw the base with a few rows only. The variation `by-day` has a list that scrolls and a link to the full list.
- Long text: the base was not seen with a long sentence. The variation `by-day` has the state `by-day-row-more`.
- A count above 9: not seen.
- Narrow screen: the capture has no narrow picture. In the sketch the panel is as wide as the screen with a margin of 8 px, and the toast is as wide as the screen with a margin of 16 px.
- Touch screen: a touch screen has no pointer. So the sketch shows the button of each row at all times there. Not seen in the source.
- Reduced motion: the base was not read with reduced motion. The source of `by-day` keeps only the fade of the panel. The sketch plays no motion.
- Keyboard and screen reader: not read in the source. In the sketch the bell says the count in its name, the toast is a status, and Escape closes the panel.
- Failed read and slow network: not seen.

## Notes

- Job: the person knows that an event came, without a change of page, and decides when to read it. The count says how many wait. The row says what came. The toast says it at the moment when it comes.
- One event gives 3 signs: the count, the row and the toast. The count and the row change at once, with no motion. Only the toast moves. So the eye goes to one place.
- The toast is an optional slot. A product can leave it out, as `arrival-quiet` shows. Without it, the count on the bell is the only sign while the panel is closed.
- The toast of a new notification stands in the end corner at the foot of the screen. The toast of `notices/toast` stands in the middle of the foot. So a person can tell an event of a different place from the result of an action on this page. One screen with both toasts at the same time was not seen.
- The toast of the source has a general title and the text of the event. The sketch keeps this shape. The designer's choice: the second line is the sentence of the row, so the toast and the row say the same.
- Do not disturb is not in this panel. The owner chose that it belongs to `settings/notification-settings`. The source of `by-day` has a switch for it in the head of the panel, and the sketch leaves it out.
- Keep these parts when the look changes: the count on the bell, which is the number of notifications in the panel, the newest row first, and the change at once when a notification comes.
- Parts of the base source that the sketch leaves out: a control in the head that filters the list by all, unread and read, the text button "Mark all as read", the dot of an unread row, and the result of the archive button, which the capture did not press.
- The source of `by-day` plays the motion of the panel as one keyframe animation that changes the opacity and the place. The sketch plays the same values as 2 transitions, so `transitions.json` names the 2 properties.
- The sketch plays the toast for 4 s and then removes it. Open the state again to see it again.
- The caught-up state and the first-use state have different words. `empty` says that nothing came yet and what will show. `archive-all-done` and `by-day-all-dismissed` say that the person has no open notification. The words "You are all caught up" and the mark above them are the choice of the designer.
- The owner removed the double checkmark "Mark all as read" from the head, with the words "Fix it". The owner also removed the dot of an unread row, with the words "no dots".
- The owner removed the read and the unread state, with the words "remove read/unread state. I can see the exact notificatiuons number in the box and in the budget". Before, the bell counted only the unread rows, so it showed 2 while the panel showed 3 rows. Now the count on the bell is the number of notifications in the panel. The state `closed-read` existed only for the read state, so the sketch removed it. A product that needs read and unread rows uses `notifications/inbox`.
- The archive box in the head has a line above the box, so it differs from the archive button of one row.
- The base and each variation keep one list of records, and each record has the fields "present" and "archived" or "dismissed". The rows, the headings, the count on the bell and the empty list of each state are drawn from that list. An archive, a dismiss or "Archive all" changes only the records, so the closed bell and the reopened panel agree. A state that the person opens from outside the sketch starts from its own records. A control or a link of the sketch keeps the records.
- Glyphs: `archive`, `archive-all`, `done` and `cog`. New components for a later kit issue: `sketch-button quiet` and `panel_count`.
- The cog is the owner's choice. The base source has a text button "Mark all as read" and no settings button. The source of `by-day` has a text button "Dismiss all" and a settings button in the foot. The sketch has neither text button. Each icon button has its name as a tooltip and as its accessible name. The kit icon `settings` did not read as a cog, so the sketch has its own glyph `cog`.
- The sketch has no variation switch, because the kit has none. Each state of a variation has its own address, with the id `by-day-<state>` or `grouped-<state>`.
- The sketch keeps no brand, colour, text or picture of the source. The sample events are fabricated. The frames are not committed.

## Variations

### `by-day`: Notification panel with groups by day
File: sketch-by-day.html

Scenario: better for a product where a notification stays in the list for more than one day, so the person first separates the events of today from the earlier ones. The agent proposes this sentence. The owner did not confirm it. The owner asked that the groups by day are optional.

#### States

- `by-day-closed`: the bell in the top bar, with the count of the notifications in the panel. Opens on: Escape, a click outside the panel, or a second click on the bell.
- `by-day-panel-open`: a panel under the bell, with its end edge on the end edge of the bell. In the source it is 364 px wide and 616 px high. The head has the title and the cog. The cog opens the notification settings. The list has a heading for today and a heading for the earlier notifications. Each row has a time, a title in bold and a text. Each title has the same weight. In the source the list scrolls, and the head and the foot stay. The sketch shows 3 rows, which fit in the panel, so no scroll bar shows. The foot has the button "View all", which opens the full list. It has no total, because the bell gives the number. Opens on: a click on the bell.
- `by-day-row-hover`: the row under the pointer has a wash, and a dismiss button shows at its end. Opens on: the pointer or the focus on a row.
- `by-day-row-more`: the long text of one row shows in full, and its button says "Read less". Before that, the row shows the start of the text and the button "Read more". In the sketch the start is 2 lines. Opens on: a click on "Read more".
- `by-day-row-dismissed`: the row is gone, and the count on the bell is one less. Opens on: a click on the dismiss button of a row.
- `by-day-arrival`: the count on the bell is one more. The new row is first under the heading for today, with the time "Now". No toast shows. In the source a mark came while the panel was closed, and the row showed when the panel opened again. The sketch shows the count and the row in one state. Opens on: a new notification.
- `by-day-all-dismissed`: the head keeps the title and the cog. The list gives place to a mark and the sentence "You are all caught up". The foot is gone, and the bell has no count. The owner asked for this state. The source shows the look of `by-day-empty` here. Opens on: the dismiss button of the last row.
- `by-day-empty`: the head keeps only the title and the cog. The list gives place to a picture and one sentence. The foot is gone, and the bell has no count. Opens on: a person with no notifications.

#### Transitions

- `by-day-closed` to `by-day-panel-open`. Trigger: a click on the bell. Moves: the panel comes down from above its place by its own height, and it fades in (transform 240 ms and opacity 240 ms, cubic-bezier(0.2, 0, 0.38, 0.9)). measured.
- `by-day-panel-open` to `by-day-closed`. Trigger: a click on the bell, a click outside the panel, or Escape. Moves: the panel goes up by its own height and fades out, with the same values (transform 240 ms and opacity 240 ms, cubic-bezier(0.2, 0, 0.38, 0.9)). measured.
- `by-day-panel-open` to `by-day-row-hover`. Trigger: the pointer on a row. Moves: the wash of the row fades in (background-color 240 ms, cubic-bezier(0.2, 0, 0.38, 0.9)). measured.
- `by-day-panel-open` to `by-day-row-more`. Trigger: a click on "Read more". Moves: nothing. The text shows at once. 0 ms, none. measured.
- `by-day-panel-open` to `by-day-row-dismissed`. Trigger: a click on the dismiss button. Moves: nothing. The row goes at once. 0 ms, none. measured.
- `by-day-row-dismissed` to `by-day-all-dismissed`. Trigger: a click on the dismiss button of the last row. Moves: nothing. The list gives place to the sentence at once. 0 ms, none. estimated.
- `by-day-closed` to `by-day-arrival`. Trigger: a new notification. Moves: the count on the bell changes at once. The capture read no motion for its mark.

#### Hard cases

- A day with no notification: a heading with no row does not show. The sketch removes the heading with its last row. Not seen in the source, which had rows under each heading.
- Many notifications: the panel of the source has a fixed height, and the list scrolls in it. The panel of the sketch is as high as its rows, up to the height of the screen. Then the list scrolls, and it is the only part of the screen that scrolls. The foot of the source gives the total, 16 in the source. The foot of the sketch has no total, because the bell gives the number. It opens the full list.
- Long text: the `by-day-row-more` state.
- No notifications: the `by-day-empty` state for a person who got none, and the `by-day-all-dismissed` state after the person dismissed each one.
- New notification while the panel is open: not seen. The control of the source that adds a notification is outside the panel, so a click on it closes the panel.
- Reduced motion: the source has a second set of keyframes that changes only the opacity. The sketch plays no motion.
- Narrow screen, failed read and slow network: not seen.

#### Notes

- The headings are the point of this variation. The other parts come with its source, which has a row with a title and a text, the dismiss button and the foot. The source also has a text button "Dismiss all". The sketch had it as a double checkmark in the head, and the owner removed that mark. A product can keep the headings and use the row of the base.
- The source has 2 headings: one for today and one for each earlier day. A product with a longer list can add a heading for each day. Not seen.
- Each row has a time above its title. The times in the sketch are fabricated: a relative time under the heading for today, and a day or a date under the earlier heading.
- This variation has no toast. The person removes a row with the dismiss button. The count on the bell is the only sign of a new notification.
- The bell of the source shows a dot with no number. The sketch draws the count of the base, so the bell is the same in both.
- Parts of the source that the sketch leaves out: an icon in a colour for the kind of each notification, and the do-not-disturb switch in the head.
- The cog in the head opens `settings/notification-settings`. The button "View all" in the foot opens the full list, which is a page of its own. The capture did not open them.

### `grouped`: Notification panel with grouped rows
File: sketch-grouped.html

Scenario: better for a product where one item gets many events of the same kind in a short time, such as comments on one document, so a list with one row for each event hides the other items. The agent proposes this sentence. The owner did not confirm it. The owner chose grouped rows.

The variation test: it is not a different look of one value, and it is not the same pattern at another width. The "Best for" sentence and the `Contains` slot of the base fit it. So it is a variation, not a new pattern.

No source shows this variation. The agent drew each state.

#### States

- `grouped-closed`: the bell in the top bar. Its count is the number of notifications in the panel, not the number of rows: 5 for one row of 3 comments and 2 other rows. With no notification the bell has no count. Opens on: Escape, a click outside the panel, or a second click on the bell.
- `grouped-panel-open`: the panel of the base, with the same head. The notifications of the same kind on the same item are one row. The row has the avatar of the newest actor, a sentence that starts with the count, such as "3 comments on the plan for June", the names of the actors, the time of the newest one and the button "Show all". The sentence has the same weight as the other rows. A notification with no second one of its kind is a row of the base. Opens on: a click on the bell, or the button "Show less".
- `grouped-row-open`: the row is open. Each of its notifications shows under the row, the newest first, with a small avatar, a sentence, the quote and the time. The button says "Show less". The other rows move down. Opens on: a click on "Show all".
- `grouped-arrival`: one more notification of the same kind comes on the same item. The row does not get a second row. Its count is one more, its avatar and its first name are of the new actor, its time is "Now", and it is first in the list. The count on the bell is one more. Opens on: a new notification of a kind and an item that have a row.

#### Transitions

- `grouped-closed` to `grouped-panel-open`, and back. Trigger: a click on the bell. Moves: the values of the base. The panel shows at once.
- `grouped-panel-open` to `grouped-row-open`, and back. Trigger: a click on "Show all" or on "Show less". Moves: nothing. The notifications of the row show and go at once, and the caret of the button turns at once. 0 ms, none. estimated. No source shows this change.
- `grouped-panel-open` to `grouped-arrival`. Trigger: a new notification. Moves: nothing. The count, the names and the time change at once, as the count and the new row of the base do. 0 ms, none. estimated.

#### Hard cases

- One notification of a kind: it is a row of the base, with no count and no button.
- What makes a group: the same kind of event on the same item. A comment and a mention on one item are 2 rows. Comments on 2 items are 2 rows. This rule is the designer's choice.
- Many actors: the row names 2 actors and gives the number of the others, such as "Ada Novak, Mara Lindqvist and 2 others".
- Many notifications in one row: not drawn. A row with more than about 5 needs a limit and a link to the item.
- Archive: the archive button of the row archives each notification of the row. The button has the name "Archive these notifications". A notification of an open row has no button of its own.
- A new notification while the row is open: not drawn. The designer's choice: the new notification is first under the row, and the row stays open.
- A click on the sentence of the row: the row is not a link. Only its button opens it, and each notification under it opens the page of the item.
- Long list: an open row makes the list longer, and the list scrolls in the panel as in the base.
- Narrow screen and touch screen: the values of the base. On a touch screen the button of the row is 44 px high.
- Keyboard and screen reader: the button says with `aria-expanded` that the row is open, and the focus stays on the button after a press.
- Reduced motion: the variation has no motion.

#### Notes

- The count is the point of this variation. One item with 10 comments takes one row, so the other items stay in view. The person opens the row only to read each comment.
- The bell counts notifications, not rows. So the count on the bell and the count in the row agree. The archive button of a row of 3 makes the count 3 less.
- The row opens in place, and it closes again with the same button. The "Row opens" value of the base stays for each single notification: a click on its sentence opens the page of the item.
- The head is the head of the base. "Archive all" opens the state `archive-all-done` of the base.
- The toast of a new notification is the optional slot of the base. The sketch draws `grouped-arrival` with no toast.
- The words "Show all" and "Show less" are the choice of the designer.
- Keep these parts when the look changes: the count in the sentence of the row, the time of the newest notification, and the button that opens and closes the row in place.
