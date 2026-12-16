# Notification settings by channel

Captured: 2026-11-20, recorded by an agent.
Best for: a product that sends events on more than one channel and has more than 15 kinds of event. A member chooses which events notify them on each channel, and turns a channel off without losing the choices for its events.
Row opens: on the record's own page. A channel row opens the page of that channel, and a back link returns to the list. In the group for the hours, a time opens a menu of times in place, and the copy button of a day opens a menu of days in place.
Patterns: none
Related: `settings/notification-settings` has one page for each kind of event, for a product with fewer than 13 kinds. `notifications/follow-menu` sets the alert level of one product that a member follows. `notifications/inbox` shows the group for the hours as a plain box in its preferences page. `settings/settings` is the frame of this page: its list of sections stands at the left on a wide screen, and this pattern is the open section.

## States

The sketch shows one panel at a time, at each width: the list, or the page of one channel. The frame is the frame of `settings/settings`. From 900 px its list of sections stands at the left, with a fill on the row "Notifications", and the panel has the right side. Below 900 px the list of sections is a screen of its own, so a back link "Settings" stands above the title of the list. "Hard cases" gives each width.

- `overview`: the list. It has a title and a search field. Then 4 groups, each with a heading. The group for do not disturb has one row with a switch, which is off. The group for the hours has one closed card, as in `hours-off`. The group of the channels has one sentence and one card of 4 channel rows with a line between the rows. Each row has the channel name, a status line under the name, and a chevron. The status line says "off", "on for each event", "on for" some kinds of event, or what the channel needs. The group of the news from the product has 3 rows, each with a name, one sentence and a switch. Opens on: the notifications link of the settings.
- `find`: the search field has text. The groups give place to one card of results. Each result row has the name of a kind of event, the name of a channel under it, and a chevron. A result opens the page of its channel. Opens on: text in the search field.
- `find-none`: the search field has text that no setting matches. One sentence under the field says so and repeats the text. Opens on: text with no match.
- `channel`: the page of one channel, in place of the list. A back link to the list is above the channel name, which is the title. The first card has 2 rows: a switch for the whole channel with the address under it, and a control for the format: one digest or one message at once. Then the kinds of event in 3 groups, each with a heading and a card: 10 kinds in the sketch, 12 in the source. Each row has a name, one sentence and a switch. The page has no save button. Opens on: a click on a channel row.
- `event-off`: the same page with the switch of one event off. The change saves at once, and the word "Saved" stands before that switch. The source shows no such word and no toast. The status line of the channel in `overview` then names the kinds that stay on. Opens on: a click on the switch of an event.
- `channel-off`: the switch of the channel is off. Each control under it is disabled and dim, and each one keeps its value. The status line in `overview` says "off". When the member turns the channel on again, each earlier choice returns. Opens on: a click on the switch of the channel.
- `format-menu`: a menu under the format control with 2 options and a check mark on the current one. Opens on: a click on the format control.
- `channel-unavailable`: the page of a channel that the member cannot use yet. A card with one row gives the reason and one button. The event switches show their values and are disabled. Opens on: a click on the row of that channel.
- `save-error`: a sentence above the groups of events says which change was not saved, with a button to try again. The switch shows the saved value. The source shows no error state. Opens on: a change that the server refuses.
- `do-not-disturb`: the list of `overview` with the switch of the group for do not disturb on. A control under the switch says when the pause ends: at a time today, at a time tomorrow, at a time on Monday, or when the member turns it off. The status line of each channel that is on says "Paused until" and that time. A channel that is off or that needs a set-up keeps its status line. The word "Saved" stands before the switch. Drawn by the agent. No reference shows this state. Opens on: a click on the switch of the group for do not disturb.
- `hours-off`: the list of `overview`. The card of the group for the hours is closed. It has its name, a switch that is off and a caret. Opens on: the first visit, or a click on the caret of an open card.
- `hours-off-open`: the card is open, and the switch is off. A table has a row for each day of the week: a switch, the name of the day, and 2 times. Each row is pale and disabled, and each time is a dash. A line at the foot says which notifications arrive at all hours. Opens on: a click on the caret.
- `hours-on`: the switch is on. Monday to Friday are on, from 09:00 to 17:00. Saturday and Sunday are off, and their times are a dash. Opens on: the member turns the switch on for the first time.
- `hours-time-menu`: a menu of times under one time, in steps of 30 minutes. The time of the row has a wash. The list of times scrolls in the menu, and it opens at the time of the row. Opens on: a click on a time.
- `hours-copy-menu`: a menu with the title "Copy the times of Monday to", a checkbox for all days, a checkbox for each day, and "Apply". The day of the row is checked and disabled. The menu stays in the screen: it moves up when the room under its button is too low. Opens on: a click on the copy button of a day. The copy button shows under the pointer and with the focus.
- `hours-off-with-times`: the switch is off after the member set times. Each row is pale and disabled. The times and the switches of the days stay. Opens on: the member turns the switch off.

## Transitions

- `overview` to `find`. Trigger: text in the search field. Moves: not seen. The capture read the search from pictures.
- `overview` to `channel`. Trigger: a click on a channel row. Moves: the header of the page changes with a fade (opacity 300 ms, cubic-bezier(0.25, 0.1, 0.35, 1)). measured. The list changes with no transition.
- `channel` to `overview`. Trigger: a click on the back link. Moves: nothing. The list shows at once. measured.
- `channel` to `event-off`. Trigger: a click on the switch. Moves: the fill of the switch changes (background-color 150 ms, ease-out), and the thumb moves to the other side (left 150 ms, ease-out). measured.
- `channel` to `channel-off`. Trigger: a click on the switch of the channel. Moves: the same switch values (background-color and left 150 ms, ease-out), and each control of the channel dims (opacity 150 ms, ease-out). measured. The way back to on has the same values.
- `channel` to `format-menu`. Trigger: a click on the format control. Moves: the menu fades in (opacity 50 ms, linear) and grows from 98% (transform 230 ms, ease-out). The source moves it with a script spring. estimated.
- `channel` to `save-error`. Trigger: a refused change. Moves: nothing. The source shows no error state, so the sketch shows the sentence at once.
- `overview` to `do-not-disturb`. Trigger: a click on the switch of the group for do not disturb. Moves: the switch values of `event-off` (background-color and left 150 ms, ease-out). estimated. No reference shows this state. The control and the status lines change at once.
- `hours-off` to `hours-off-open`, and back. Trigger: a click on the caret. Moves: the body of the card opens (height and opacity 220 ms, cubic-bezier(0.2, 0, 0, 1)). measured. The caret turns (transform 160 ms, cubic-bezier(0.2, 0, 0, 1)). measured.
- `hours-off-open` to `hours-on`. Trigger: the switch. Moves: the thumb of each switch that changes moves (transform 160 ms, cubic-bezier(0.2, 0, 0, 1)). measured. Its track changes (background-color 160 ms, the same easing). measured. The times take the full ink (color 160 ms, the same easing). measured.
- `hours-on` to `hours-time-menu`, and `hours-on` to `hours-copy-menu`. Trigger: a click on a time, or on the copy button. Moves: the menu comes (opacity and transform 160 ms, cubic-bezier(0.16, 1, 0.3, 1)). measured. It leaves with 120 ms, cubic-bezier(0.4, 0, 1, 1). measured. The copy button comes under the pointer (opacity 160 ms, cubic-bezier(0.2, 0, 0, 1)). measured. Its tooltip comes with opacity 120 ms. measured.
- `hours-on` to `hours-off-with-times`. Trigger: the switch. Moves: the thumb moves (transform 160 ms), the track changes (background-color 160 ms), and the times take the pale ink (color 160 ms), each with cubic-bezier(0.2, 0, 0, 1). measured.

## Hard cases

- Channel off: the event choices stay in view and keep their values. The member sees what returns when the channel is on again.
- Channel that needs a set-up: the `channel-unavailable` state. The member sees the event choices before the set-up.
- Many events: the source has 12 general kinds and 1 feature kind on one page, in groups that do not close. The search finds a kind on each channel without a scroll.
- No match: the `find-none` state. The source says "No matching settings".
- Narrow screen, below 600 px: one column in the full width. The list and the page of a channel are 2 screens, and a back link to the list stands above the title of the page. A back link to the list of sections stands above the title of the list. The switch stays at the right, and a long name or sentence wraps. The format control moves under its sentence and takes the full width. In the group for the hours, the 2 times go under the name of the day, and the heads of the table do not show. The header of the source gets a button for the settings nav and a back link at this width.
- Middle screen, 600 to 899 px: the same 2 screens in one column of at most 640 px, in the middle of the window. The format control stays at the right of its sentence.
- Wide screen, from 900 px: the list of sections of `settings/settings` is a column of 264 px at the left. It stays in view while the panel scrolls. The row "Notifications" has a fill, and a click on it opens the list again. The panel is one column of at most 640 px in the middle of the right side. The list and the page of a channel are 2 panels, and only one shows. The sketch was checked at 900, 1280 and 1920 px.
- A window that changes its width: the panel stays, and the list of sections shows from 900 px. The values of the switches stay.
- Hours: the first source has a schedule on the page of the phone channel, with a switch, 7 round day buttons and 2 times. The sketch draws the schedule of a second source in its place: one card in the list, for each channel together, with a pair of times for each day.
- A day with no notifications: its switch is off, and its times are a dash. The `hours-on` state shows it for Saturday and Sunday.
- The same times for many days: the `hours-copy-menu` state. The capture did not press "Apply". In the sketch "Apply" gives the times of the row to each checked day and turns that day on. This is the designer's choice.
- An end time before the start time, hours that go past midnight, and a member in a different time zone: not seen. The second source shows no time zone in the card.
- Notifications outside the hours: the second source says only that urgent notifications and notifications in the app arrive at all hours. The capture did not see what occurs to the others.
- Touch screen: a touch screen has no pointer. So the sketch shows the copy button of each day at all times there. Not seen in the second source.
- Keyboard in the hours: not read in the second source. In the sketch Escape closes a menu and returns the focus, and the arrow keys move in the menu of times.
- Reduced motion: not seen. The sketch plays no motion with reduced motion.
- Pause and set hours at the same time: not seen. In the proposal the pause wins. No channel sends until the pause ends, also inside the set hours.
- End of the pause: not seen. In the proposal the switch goes off at the time in the control, and each status line returns.
- Failed save, slow network, and a channel that an admin locked: not seen.

## Notes

- Job: the member decides how loud each channel is. The list answers "what reaches me where" in 4 rows, because each row says what its channel sends. The member opens a page only for the channel that is wrong.
- In round `rev_f371a8bd3fb3` the owner kept 2 layouts: by channel for a product with more than 15 kinds of event, and by event for a product with fewer than 13. The owner gave no rule for a product with 13, 14 or 15 kinds. In round `rev_e93e264e511e` the owner chose that each layout is its own pattern and that the sketch has no variation buttons. So the layout by event is the pattern `settings/notification-settings`. This pattern is the list of channels and the page of a channel of the source, without its settings nav and the parts that only the source has.
- The page of a channel holds each choice for that channel. So the member thinks about one channel at a time, and a long list of events fits.
- A channel that is off keeps and shows its event choices. This is the part to keep: the switch of the channel is a pause, not a reset. A member can turn a channel off for a week and lose nothing.
- Each change saves at once, so the page needs no save button. The price is that a failed save needs its own message, and the source shows none.
- Keep these parts when the look changes: the status line on each channel row, the values that stay when a channel is off, and the save at once.
- The owner asked that the pattern works at each width, and said that it can use the settings patterns again. An earlier sketch showed the list and the page of a channel side by side from 900 px. In round r10 the owner asked for one panel at a time and for the settings pattern. So the sketch now has the frame of `settings/settings` and one panel in it, at each width. The source does the same: it shows the page of a channel in place of the list at each width, at the right of its settings nav. The sketch draws the rows of the nav as a sample, and each row but "Notifications" shows a note with the name of that pattern. The search field of the nav is not drawn, because the list has its own field.
- The owner asked for fuller settings in round `rev_c484fd4be6db`. Each part that this round added comes from the source, and these parts are the designer's choice: the word "Saved", the sample kinds of event and the names of their 3 groups.
  - Search: the source has one search field at the top of the settings nav. It searches each page of the settings. For the text "repl" it lists each channel with the matching kind of event under it. A click on a result opens the page of that channel. The sketch has no nav, so the field stands under the title and searches only the notification settings.
  - Groups: the list of the source has 3 groups, each with a heading and one sentence: the order of the inbox in the app, the 4 channels, and the news from the product. The sketch draws the channels and the news, and adds the group for do not disturb and the group for the hours above them. The group of the news of the source has 3 headings with switches under each. The sketch draws 3 switches under one heading.
  - Description: each switch row of the source has one sentence under its name.
  - Hours: see "Hard cases".
  - Events: the page of a channel of the source has one group of 12 general kinds and one group of 1 feature kind. The sketch draws 10 fabricated kinds in 3 groups.
- The source has these parts, and the sketch leaves them out: a settings nav at the left, an icon in a tile on each channel row, a small round mark in a colour before the status line, a switch that limits the channel to the important events, and a card with 2 switches for the digest. The owner asked for a base with no side nav and with fewer parts in round `rev_e1558868fd40`. The shell of the product holds the way to the settings.
- Do not disturb: the owner chose that it belongs to the notification settings, not to the notification menu. No reference has it, so the agent drew it as a proposal. These parts are the designer's choice: the words, the 4 end times, and what a paused channel does with its events.
  - It is one switch for each channel at once, and it has an end. The hours are a schedule for each channel at once, and the schedule repeats each week.
  - A channel that is paused keeps each choice, as a channel that is off does. The status line of the channel says until when.
  - The page of a channel shows no sign of the pause in the sketch.
  - In the variation `by-event` the same group goes above the list of the kinds. The sketch does not draw it there.
- Hours: the schedule of the second source was once a pattern of its own, and the page of a channel had a group with one pair of times and 7 day buttons. The owner asked to move the schedule into this pattern. So this pattern has one group for the hours, next to the group for do not disturb, and the page of a channel has no hours.
  - Job: the member sets the hours one time, and then gets no notification outside them. The first switch gives the usual work week, so most members change nothing more.
  - A schedule that goes off keeps its times. So the member can turn it on again and has the same hours.
  - The card of the second source has no save button. In the sketch the word "Saved" stands before the switch of the schedule after a change, as for each other switch of this pattern.
  - The second source shows the times in a 12-hour form with AM and PM. The sketch shows a 24-hour form, which is shorter. A product uses the form of its region.
  - The switch of the second source also changes its border colours and its shadow in 160 ms. The switch of the kit has no such parts, so `transitions.json` has only the thumb and the track.
  - The title of the source card has an information icon. The capture did not open it, and the sketch leaves it out.
  - The words are fabricated: the name "Allowed hours" and the line at the foot. The line at the foot keeps the fact of the second source.
  - The card of the second source has a short line above the table that says what the times do. The owner struck such a sentence out, with the words "slop detected". So the card has no line that only repeats its name.
  - Keep these parts when the look changes: one switch for the schedule, one row for each day, the pale look that keeps the times, and the copy of the times of one day to other days.
  - Glyph: `copy-to`. New components for a later kit issue: a card that opens with a caret, a menu of times, and a tooltip.
- Facts that the earlier notes took from the help picture, checked in the real app: the list of channels with a summary on each row (confirmed). The summary stands under the channel name, not at the right. The page of a channel is a page of its own with a back link, not a panel.
- The first read of the way back to the list showed one fade of the page (opacity 100 ms, ease-in, after 500 ms). 3 later reads of the same step showed no transition, also directly after a change of a switch. So the record keeps no fade for this step. The cause of the first read is not known.
- Changes in the test workspace for this capture: one event of the email channel turned off and on, the email channel turned off and on, and the format menu opened. For the later reads of the way back, one more event turned off and on. Each value is back at its start. For the search, the capture typed 2 texts and opened one result, which changes no setting.
- The sketch keeps no brand, colour, text or picture of the source. The sample events are fabricated. The frames are not committed.

## Variations

### `by-event` — Notification settings by event
File: sketch-by-event.html

Best for: a product that sends fewer than 13 kinds of event on 2 or 3 channels. A member chooses how each kind of event reaches them, and from whom.

Row opens: on the record's own page. A row opens the page of one kind of event, and a back link returns to the list.

Related: `settings/notification-settings` has one page for each channel, for a product with more than 15 kinds of event. `notifications/follow-menu` sets the alert level of one product that a member follows.

#### States

The layout is the layout of the base pattern: one panel at a time in the frame of `settings/settings`. The list and the page of one kind are 2 panels. From 900 px the list of sections stands at the left.

- `by-event-overview`: the list. It has a title and the kinds of event in 3 groups, each with a heading and a card. Each row has the name of the kind, one sentence, a status line and a chevron. The status line names the channels that are on and the senders, or says "Off". Opens on: the notifications link of the settings.
- `by-event-event`: the page of one kind of event, in place of the list. A back link to the list is above the name of the kind, which is the title. Then one sentence. Then a group with one switch for each channel: push, the app and email. Each switch row has a sentence under its name. Then a group with the choice of senders: everyone, or the members that the member follows. The page has no save button. Opens on: a click on a row.
- `by-event-channel-off`: the same page with the switch of one channel off. The change saves at once, and the word "Saved" stands before that switch. The status line of the kind in `by-event-overview` then names the channels that stay on. Opens on: a click on the switch of a channel.
- `by-event-all-off`: each switch of the page is off. The choice of senders is disabled and keeps its value. The status line in `by-event-overview` says "Off". Opens on: a click on the last switch that is on.
- `by-event-from-choice`: the second choice of senders is selected. The status line in `by-event-overview` then names these senders. Opens on: a click on that choice.
- `by-event-channel-unavailable`: the switch of a channel that the member cannot use yet is disabled. The sentence under its name gives the reason and a link. Each other control works. Opens on: the page of a kind, when a channel needs a set-up.
- `by-event-save-error`: a sentence above the switches says which change was not saved, with a button to try again. The switch shows the saved value. Opens on: a change that the server refuses.

#### Transitions

The source is a picture, and a picture shows no motion. So the sketch plays no transition, and `transitions.json` is empty.
- `by-event-overview` to `by-event-event`. Trigger: a click on a row. Moves: not seen.
- `by-event-event` to `by-event-overview`. Trigger: a click on the back link. Moves: not seen.
- `by-event-event` to `by-event-channel-off`. Trigger: a click on the switch of a channel. Moves: not seen.
- `by-event-event` to `by-event-all-off`. Trigger: a click on the last switch that is on. Moves: not seen.
- `by-event-event` to `by-event-from-choice`. Trigger: a click on the second choice. Moves: not seen.
- `by-event-event` to `by-event-save-error`. Trigger: a refused change. Moves: not seen.

#### Hard Cases

- Each channel off: the `by-event-all-off` state. The choice of senders stays in view, so the member sees what returns with the first switch.
- Channel that needs a set-up: the `by-event-channel-unavailable` state.
- Many events: the source has 10 kinds in one list with no search and no filter. So the sketch has no search field. A product with more than 15 kinds needs the pattern `settings/notification-settings`.
- A kind with no choice of senders: an event of the account, such as a sign-in alert, has no sender. The status line of such a row names only the channels.
- Narrow screen: the list and the page are 2 screens of one column, at most 640 px wide. Below 900 px a back link to the list of sections stands above the title of the list. The chevron and each switch stay at the right, and a long sentence wraps.
- Wide screen: from 900 px the list of sections of `settings/settings` stands at the left, and the one panel is in the middle of the right side.
- Failed save, slow network and a long name: not seen.

#### Notes

- Job: the member decides how much each kind of event matters. The list answers "what reaches me, and how" with one row for each kind, because each row names its channels and its senders. The page of a kind is short, so the member changes one kind in a few controls.
- Until round `rev_e93e264e511e` this pattern was the variation `by-event` of `settings/notification-settings`. In that round the owner chose that each layout is its own pattern. The owner set its limit in round `rev_f371a8bd3fb3`: fewer than 13 kinds of event. This pattern is the list of kinds and the page of one kind of the source picture.
- A product with many channels needs `settings/notification-settings`, because a page with one switch for each channel becomes long. A product with many kinds of event also needs it, because the list of kinds becomes long.
- The picture shows a list of 10 kinds of event, each with an icon, a status line and a chevron. It also shows the page of one kind, with one sentence, a switch for push, a switch for the app, and a choice between everyone and the people that the member follows. The sketch leaves out the icons, the 3 "New" marks and the bar of the picture.
- The owner asked for fuller settings in round `rev_c484fd4be6db`. The 10 rows, the status line, the sentence of a kind and the 2 switches come from the picture. These parts are the designer's choice: the 3 groups with their headings, the sentence on each row of the list, the sentence under each switch, the email switch, the word "Saved", the disabled choice of senders, the notice of the phone app and the error sentence.
- No fact of this pattern was checked in a real app.
- Keep these parts when the look changes: the status line on each row, one page for each kind, and the save at once.
- The sketch keeps no brand, colour, text or picture of the source. The sample events are fabricated.

### `by-group` — Notification settings by group
File: sketch-by-group.html

Best for: a product that sends many kinds of event, more than a person wants to read in one list, on 2 channels. The page shows a few groups of events, and a person opens one group to choose its events for each channel.

Row opens: in place. A row opens a dialog over the page, and the page stays behind it. The record format has no value for a dialog, so this is the nearest value.

Related: `settings/notification-settings` has one page for each kind of event, with one switch for each channel. `settings/notification-settings` has one page for each channel. This page has one dialog for each group of events, with the channels as headings. `settings/fact-rows` is a page of facts that a person edits in a dialog. `notifications/updates-panel` and `data/filterable-list` show what the product sends.

#### States

- `by-group-overview`: the title, then 3 blocks. The first block is one framed line that says where the e-mails go, with the button "Edit e-mail". The second block has 3 cards side by side. The third block is one framed list of rows. Each card and each row shows a badge for each channel that is on. A row has an arrow at its right end. Opens on: the link of the settings.
- `by-group-group-edit`: a dialog over the page, which stays behind it. The dialog has the name and the line of the group, then one heading for each channel. Below a heading stands one switch for each event, with the switch before the name. An event with a limit has a small amount field below its name, with the currency sign before the amount. One button "Done" closes the dialog. Opens on: "Edit" on a card.
- `by-group-group-some-off`: the dialog of a group where 2 switches of one channel are off. Opens on: "Edit" on a card.
- `by-group-group-long`: the dialog of a group with 9 switches for one channel and 5 for the other. Some switches have one help line below the name. Opens on: "Edit" on a card.
- `by-group-group-one-channel`: the dialog of a group that has only one channel. It has one heading and 2 switches. Opens on: a click on a row.
- `by-group-address-edit`: a small dialog with the title "Notification e-mail". One line says who can see the address, with a link to the list of the person's addresses. A field with a list holds the address, and a hint stands below it. "Cancel" and "Save" are at the right end, and "Save" is off. Opens on: "Edit e-mail".
- `by-group-address-saved`: the dialog is closed, the framed line shows the new address, and a short message says that the address is saved. Drawn by the agent, because a saved address changes the data of the account. The source shows no such state. Opens on: "Save".
- `by-group-address-error`: the dialog stays, and one line below the field says that the address was not saved. The line takes the place of the hint, so no part moves. Drawn by the agent, because the capture saved nothing. The source shows no such state. Opens on: "Save", when the save fails.

#### Transitions

- `by-group-overview` to `by-group-group-edit`, `by-group-group-some-off`, `by-group-group-long`, `by-group-group-one-channel` or `by-group-address-edit`, and back. Trigger: a click on "Edit" or on a row, then "Done", "Cancel", Escape or a click outside the dialog. Moves: the dialog shows and goes at once. 0 ms, none. estimated. The recorder read no transition on a dialog in the 5 steps that open one. It can miss a transition that is shorter than its interval.
- A switch. Trigger: a click on the switch. Moves: the knob of the kit switch. 160 ms, ease. estimated. The capture pressed no switch, so the source value is not known.
- `by-group-address-edit` to `by-group-address-saved` and to `by-group-address-error`. Moves: the dialog goes, or the error line shows, at once. 0 ms, none. estimated. Drawn by the agent.

#### Hard Cases

- A channel that is off for a group: the card or the row shows no badge for it. The source shows rows with one badge and rows with 2.
- A channel that a group does not have: the dialog has no heading for it. The source shows a group with "Email" only.
- Some events of a channel off: the badge of the channel stays, because one event or more is on. The source shows this for the group of `by-group-group-some-off`.
- Each event of a group off: not known. The sketch shows the muted word "Off" in the place of the badges, so the row is not empty.
- An amount with its switch off: not known. The capture shows each amount with its switch on. In the sketch the field stays.
- Many events: the head and the button of the dialog stay, and the switches scroll. Drawn by the agent. The source picture is 1309 px high, and the dialog with 14 switches fits in it.
- One address only: not known. The capture did not open the list of the field.
- Narrow screen: the capture has no narrow picture. Drawn by the agent: the cards go one below the other, and the badges of a row go below its text.
- Frame: the page is in the frame of `settings/settings`, as the 2 other layouts. From 900 px the list of sections stands at the left.

#### Notes

- The page answers 2 questions in one look: where the messages go, and which groups reach the person on which channel. The events are one step away.
- A change of a switch has no "Save". The button of the dialog is "Done", and it only closes the dialog. The address is a different case: it has "Cancel" and "Save", and "Save" is off until the address changes.
- The channels are headings in the dialog, not columns. So a channel can have events that the other channel does not have, and an event can have its own limit for each channel.
- The 3 groups that a person must not miss are cards, and the other groups are rows. The cards cost more room, so the page keeps them for a few groups.
- The line about the address names the workspace, because a person can have a different address for each workspace.
- What moves: a badge that goes moves no part, because the place of the badges keeps its width. The error line takes the place of the hint.
- In the sketch the third address of the list fails, so that the error state has a way in. A product shows the error when its server refuses the save.
- The capture changed no value. So these parts are drawn by the agent: the switches that change the badges of the page behind the dialog, the word "Off", the scroll of a long dialog, and "Save" that turns on after a change. The source shows "Save" off before a change.
- The badge of the source has a small icon before its word, and a green colour. The sketch has the badge of the kit with the word only.
- The sketch draws no side list of the settings. `settings/fact-rows` and `layouts/app-frame` hold it.
- Local components: `sketch-button quiet` is the button "Edit e-mail". `sketch-input-group` with `sketch-addon` is the amount field with the currency sign.
- Parts of the source that the sketch leaves out: the names of the source's groups and events. The sketch has 7 rows, and the source has more than 12.
