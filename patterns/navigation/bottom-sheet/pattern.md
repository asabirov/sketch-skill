# Bottom sheet

Captured: 2026-11-20, recorded by an agent
Best for: a phone app shows a short set of choices over the screen, such as the menu of the account, and the person goes back to the screen with one move. On a tablet and a large screen, the same menu opens beside the foot of a narrow side rail.
Platforms: all
Layer: region
Row opens: no rows. The content of the sheet is not part of this pattern.
Patterns: none
Related: `navigation/bottom-sheet` opens at half of the screen height and can become tall. `navigation/bottom-sheet` has no scrim, and its closed sheet shows a handle. `pickers/record-picker` and `agents/new-agent` put content in this sheet.

## States

- `closed`: on a phone, the screen with the avatar of the person at the bottom. From 600 px, a narrow rail stands at the left of the screen. The rail has 2 sample links at the top. At its foot it has a plus button, an apps button and the avatar. No menu shows. A plain box stands for the screen. Opens on: Close, a press outside the menu, Escape, or the release of a long drag.
- `open`: on a phone, a sheet covers the whole screen. It has a grab handle, a head and a Close button. The head names the account: the avatar, the name and the plan. Then comes the menu: 4 rows, a thin line, and 2 rows. Each row has an icon and a name. One row has a count at its right end, and one row has its current value there. The last row is Sign out. The screen behind is dimmed and takes no input. From 600 px, the same menu is a framed box of 300 px beside the foot of the rail, and its bottom edge is level with the avatar. It has no grab handle, no Close button and no scrim, and the avatar has a fill. Opens on: tap on the avatar.
- `dragging`: on a phone, the sheet is under the finger, lower than its open position. The dimmed screen does not change. From 600 px the menu has no drag, so this state shows the open menu. Opens on: a drag down that starts on the head of the sheet.

## Transitions

- `closed` to `open`. Trigger: tap on the avatar. Moves: the sheet rises from below the screen, with the animation `directory-enter`. 520 ms, linear(0 0%, 0.009 1.05%, 0.035 2.1%, 0.141 4.4%, 0.281 6.7%, 0.723 12.9%, 0.938 16.7%, 1.017 18.6%, 1.077 20.5%, 1.121 22.4%, 1.149 24.3%, 1.159 25.7%, 1.163 27.1%, 1.161 28.5%, 1.154 29.9%, 1.129 32.8%, 1.051 39.6%, 1.017 43.1%, 0.991 47.05%, 0.977 51%, 0.974 53.8%, 0.975 57.1%, 0.997 69.8%, 1.003 76.9%, 1 100%). measured.
- `closed` to `open`. Trigger: the same tap. Moves: the scrim shows, with the animation `scrim-enter`. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured.
- `closed` to `open`, from 600 px. Trigger: a click on the avatar at the foot of the rail. Moves: the menu shows (opacity). 120 ms, cubic-bezier(0.23, 1, 0.32, 1). estimated. The duration and the curve are the values of the scrim.
- `open` to `closed`. Trigger: tap on Close, a press outside the sheet, or Escape. Moves: the sheet leaves at once, and the scrim fades out with the animation `scrim-exit`. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured. From 600 px the menu goes at once.
- `open` to `dragging`. Trigger: a drag down on the head of the sheet. Moves: the sheet, by the distance of the finger. This move has no duration.
- `dragging` to `open`. Trigger: a release before one third of the sheet height. Moves: the `transform` of the sheet, back to the open position. 520 ms, the same `linear()` spring. measured.
- `dragging` to `closed`. Trigger: a release after one third of the sheet height. A flick also closes the sheet, if it is longer than 24 px and faster than 0.5 px in a millisecond. Moves: the `transform` of the sheet, to below the screen. 520 ms, the same `linear()` spring. Then the scrim fades out in 120 ms. measured.

## Hard cases

- Tall content: the sheet covers the whole screen. Its content scrolls inside the sheet.
- Drag on the content: only the head of the sheet starts the drag. Thus a drag on the content scrolls the content.
- Keyboard: Escape closes the sheet, and Tab stays in the sheet. On a phone, the focus goes to the Close button when the sheet opens. From 600 px it goes to the first row of the menu. After a close, the focus goes back to the avatar.
- Wide screen: from 600 px the menu opens beside the foot of the side rail. The avatar stays in view beside the menu, so the person sees what opened it. The menu is not taller than the window, and its rows scroll inside it.
- Long name: the name in the head of the menu wraps.
- Reduced motion: the sheet and the scrim show at once.
- Empty, error and slow network: the sketch draws no such state for the sheet.

## Notes

- The sheet is a holder. Put a menu, a list or a form in it. `pickers/record-picker` and `agents/new-agent` use it.
- Keep the three ways to close: the Close button, the press outside and the drag. Each one fits a different grip of the phone.
- Keep the drag under the finger with no delay. The person can then stop and let the sheet go back.
- The spring moves the sheet 16% past its end position and then back. Keep one such curve for the sheet and for each screen change.
- In round r10 the owner asked for a menu in the sheet, and for the form of a tablet and a large screen. So the sample content is the menu of an account, and the avatar of the person opens it. The rows, the count and the names are sample content. The rail and its buttons are not part of this pattern. `layouts/app-frame` draws the frame of an app.
- A bottom sheet is for a thumb. On a wide screen the pointer is near the rail, so the menu opens there and covers only a small part of the screen. Thus it needs no scrim.
- The content of the sheet is not part of this pattern. The sketch draws a menu as example content, and the screen behind as a plain box. The owner asked in round `rev_0461b7890abe` that the sheet open on the whole screen and show example content.

## Variations

### `peek` — Bottom sheet that peeks
File: sketch-peek.html

Best for: a phone app where a person works with the screen and a sheet together, such as a map with a list of places.

Row opens: no rows. The content of the sheet is not part of this pattern.

Related: `navigation/bottom-sheet` blurs the screen behind it, and its closed sheet does not show. `navigation/bottom-sheet` opens at half of the screen height and can become tall.

#### States

- `peek-closed`: the handle and the title of the sheet show at the bottom of the screen. The screen is in use. A plain box stands for the screen. Opens on: the button that makes the sheet small, Escape, or the release of a long drag.
- `peek-open`: a sheet covers the lower part of the screen. It has a grab handle, a title and a button that makes it small. A plain box stands for its content. No scrim shows, and the screen behind stays in use. Drawn by the designer. Opens on: tap on the handle and the title of the small sheet.
- `peek-dragging`: the sheet is under the finger, lower than its open position. Opens on: a drag down that starts on the head of the sheet.

#### Transitions

- `peek-closed` to `peek-open`. Trigger: tap on the handle and the title of the small sheet. Moves: the sheet rises from below the screen, with the animation `directory-enter`. 520 ms, linear(0 0%, 0.009 1.05%, 0.035 2.1%, 0.141 4.4%, 0.281 6.7%, 0.723 12.9%, 0.938 16.7%, 1.017 18.6%, 1.077 20.5%, 1.121 22.4%, 1.149 24.3%, 1.159 25.7%, 1.163 27.1%, 1.161 28.5%, 1.154 29.9%, 1.129 32.8%, 1.051 39.6%, 1.017 43.1%, 0.991 47.05%, 0.977 51%, 0.974 53.8%, 0.975 57.1%, 0.997 69.8%, 1.003 76.9%, 1 100%). measured.
- `peek-open` to `peek-closed`. Trigger: tap on the button that makes the sheet small, or Escape. Moves: the sheet becomes small at once. This move has no duration.
- `peek-open` to `peek-dragging`. Trigger: a drag down on the head of the sheet. Moves: the sheet, by the distance of the finger. This move has no duration.
- `peek-dragging` to `peek-open`. Trigger: a release before one third of the sheet height. Moves: the `transform` of the sheet, back to the open position. 520 ms, the same `linear()` spring. measured.
- `peek-dragging` to `peek-closed`. Trigger: a release after one third of the sheet height. A flick also closes the sheet, if it is longer than 24 px and faster than 0.5 px in a millisecond. Moves: the `transform` of the sheet, to below the screen. 520 ms, the same `linear()` spring. measured.

#### Hard Cases

- Tall content: the sheet stops 48 px below the top of the screen. Its content scrolls inside the sheet.
- Drag on the content: only the head of the sheet starts the drag. Thus a drag on the content scrolls the content.
- Keyboard: Escape makes the sheet small. Tab goes from the sheet to the screen behind, because the two are in use.
- Covered screen: the small sheet covers the bottom 64 px of the screen. The screen keeps that space empty.
- Reduced motion: the sheet shows at once.
- Empty, error and slow network: the sketch draws no such state for the sheet.

#### Notes

- The small sheet tells the person that more content is below. Keep its handle and its title in view.
- No scrim shows, because the person uses the screen and the sheet together.
- Keep the drag under the finger with no delay. The person can then stop and let the sheet go back.
- The spring moves the sheet 16% past its end position and then back. Keep one such curve for the sheet and for each screen change.
- The content of the sheet and the screen behind are not part of this pattern. The sketch draws each as a plain box.
- The designer drew this pattern from `navigation/bottom-sheet`.

### `two-heights` — Bottom sheet with two heights
File: sketch-two-heights.html

Best for: a phone app shows a long list over the screen, and the person must still see the screen behind it.

Row opens: no rows. The content of the sheet is not part of this pattern.

Related: `navigation/bottom-sheet` has one height. `navigation/bottom-sheet` has no scrim, and its closed sheet shows a handle.

#### States

- `two-heights-closed`: the screen with a People button at the bottom. No sheet shows. A plain box stands for the screen. Opens on: Close, a press outside the sheet, Escape, or the release of a long drag.
- `two-heights-open`: a sheet covers the lower half of the screen. It has a grab handle, a title, a height button and a Close button. A plain box stands for its long list. The screen behind is dimmed and takes no input. Drawn by the designer. Opens on: tap on the People button.
- `two-heights-dragging`: the sheet is under the finger, lower than its open position. The dimmed screen does not change. Opens on: a drag down that starts on the head of the sheet.

#### Transitions

- `two-heights-closed` to `two-heights-open`. Trigger: tap on the People button. Moves: the sheet rises from below the screen to half of the screen height, with the animation `directory-enter`. 520 ms, linear(0 0%, 0.009 1.05%, 0.035 2.1%, 0.141 4.4%, 0.281 6.7%, 0.723 12.9%, 0.938 16.7%, 1.017 18.6%, 1.077 20.5%, 1.121 22.4%, 1.149 24.3%, 1.159 25.7%, 1.163 27.1%, 1.161 28.5%, 1.154 29.9%, 1.129 32.8%, 1.051 39.6%, 1.017 43.1%, 0.991 47.05%, 0.977 51%, 0.974 53.8%, 0.975 57.1%, 0.997 69.8%, 1.003 76.9%, 1 100%). measured.
- `two-heights-closed` to `two-heights-open`. Trigger: the same tap. Moves: the scrim shows, with the animation `scrim-enter`. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured.
- `two-heights-open` to `two-heights-closed`. Trigger: tap on Close, a press outside the sheet, or Escape. Moves: the sheet leaves at once, and the scrim fades out with the animation `scrim-exit`. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured.
- `two-heights-open` to `two-heights-dragging`. Trigger: a drag down on the head of the sheet. Moves: the sheet, by the distance of the finger. This move has no duration.
- `two-heights-dragging` to `two-heights-open`. Trigger: a release before one third of the sheet height. Moves: the `transform` of the sheet, back to the open position. 520 ms, the same `linear()` spring. measured.
- `two-heights-dragging` to `two-heights-closed`. Trigger: a release after one third of the sheet height. A flick also closes the sheet, if it is longer than 24 px and faster than 0.5 px in a millisecond. Moves: the `transform` of the sheet, to below the screen. 520 ms, the same `linear()` spring. Then the scrim fades out in 120 ms. measured.
- `two-heights-open` at half height to `two-heights-open` at the tall height. Trigger: tap on the height button, or a drag up of more than 24 px on the head. Moves: the `height` of the sheet. 520 ms, the same `linear()` spring. estimated.
- `two-heights-open` at the tall height to `two-heights-open` at half height. Trigger: tap on the height button. Moves: the `height` of the sheet. 520 ms, the same `linear()` spring. estimated.

#### Hard Cases

- Tall content: the tall sheet stops 48 px below the top of the screen. The list scrolls inside the sheet at each height.
- Drag on the content: only the head of the sheet starts the drag. Thus a drag on the content scrolls the content.
- Keyboard: Escape closes the sheet, and Tab stays in the sheet.
- Wide screen: the sketch keeps the width of a phone in a wide window.
- Reduced motion: the sheet and the scrim show at once.
- Empty, error and slow network: the sketch draws no such state for the sheet.
- Open again: the sheet opens at half height each time.

#### Notes

- The half height keeps the screen behind in view. The tall height shows more of the list.
- Keep the three ways to close: the Close button, the press outside and the drag. Each one fits a different grip of the phone.
- Keep the drag under the finger with no delay. The person can then stop and let the sheet go back.
- The spring moves the sheet 16% past its end position and then back. Keep one such curve for the sheet and for each screen change.
- The content of the sheet and the screen behind are not part of this pattern. The sketch draws each as a plain box.
- The designer drew this pattern from `navigation/bottom-sheet`.

### `browse` — Sheet that browses records
File: sketch-browse.html

Scenario: a person on a phone looks through the people of a workspace, makes the set smaller, and starts a chat with one person. This sentence is for the owner to confirm.

Best for: a phone app where a person looks through a set of records, makes the set smaller, and does one action on a record.

Row opens: on the record's own page. The action button of the row closes the sheet first.

Related: `pickers/record-picker` is a sheet with a checkbox on each row and one button for the checked rows.

#### States

- `browse-closed`: the screen with the button that opens the catalogue. No sheet shows. A plain box stands for the screen. Opens on: Close, a press outside the sheet, Escape, the action of a row, or the release of a long drag.
- `browse-catalogue`: a sheet of the full height. It has a grab handle, a title, a count of the rows, a Close button, filter chips and sections with a title. Each row has an avatar, a name, one line and an action button. A search field stays at the bottom of the sheet. Opens on: tap on the button of the screen.
- `browse-filtered`: the chip of one filter is filled. Only the rows of that filter show, and the count is smaller. Opens on: tap on a chip.
- `browse-search`: the search field has text. Only the rows with that text show. A section with no such row does not show. Opens on: a key in the search field.
- `browse-no-match`: one sentence that says no row matches, and a Clear filters button. Opens on: a filter and a text that no row has together.

The 5 states below are the same sheet with the search field below the title. Use them when a person starts each visit with a search.

- `browse-search-first-closed`: the screen with the button that opens the catalogue. No sheet shows. A plain box stands for the screen. Opens on: Close, a press outside the sheet, Escape, the action of a row, or the release of a long drag.
- `browse-search-first-catalogue`: a sheet of the full height. It has a grab handle, a title, a count of the rows and a Close button. A search field is below the title, above the filter chips. Sections with a title follow. Each row has an avatar, a name, one line and an action button. Drawn by the designer. Opens on: tap on the button of the screen.
- `browse-search-first-filtered`: the chip of one filter is filled. Only the rows of that filter show, and the count is smaller. Opens on: tap on a chip.
- `browse-search-first-search`: the search field has text. Only the rows with that text show. A section with no such row does not show. Opens on: a key in the search field.
- `browse-search-first-no-match`: one sentence that says no row matches, and a Clear filters button. Opens on: a filter and a text that no row has together.

#### Transitions

- `browse-closed` to `browse-catalogue`. Trigger: tap on the button of the screen. Moves: the sheet rises from below the screen, with the animation `directory-enter`. 520 ms, linear(0 0%, 0.009 1.05%, 0.035 2.1%, 0.141 4.4%, 0.281 6.7%, 0.723 12.9%, 0.938 16.7%, 1.017 18.6%, 1.077 20.5%, 1.121 22.4%, 1.149 24.3%, 1.159 25.7%, 1.163 27.1%, 1.161 28.5%, 1.154 29.9%, 1.129 32.8%, 1.051 39.6%, 1.017 43.1%, 0.991 47.05%, 0.977 51%, 0.974 53.8%, 0.975 57.1%, 0.997 69.8%, 1.003 76.9%, 1 100%). measured.
- `browse-closed` to `browse-catalogue`. Trigger: the same tap. Moves: the scrim shows, with the animation `scrim-enter`. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured.
- `browse-catalogue` to `browse-filtered`. Trigger: tap on a chip. Moves: while the finger is down, the chip shrinks to `scale(0.96)` and its `background-color` changes. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured. The rows change at once.
- `browse-catalogue` to `browse-search`, and `browse-search` to `browse-no-match`. Trigger: a key. Moves: the rows change at once. This move has no duration.
- `browse-no-match` to `browse-catalogue`. Trigger: tap on Clear filters. Moves: the rows show at once. The button has the same 120 ms press as a chip.
- An open sheet to `browse-closed`. Trigger: tap on Close, a press outside the sheet, Escape, or the action of a row. Moves: the sheet leaves at once, and the scrim fades out with the animation `scrim-exit`. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured.
- An open sheet to `browse-closed`. Trigger: the release of a drag down on the head, after one third of the sheet height. Moves: the `transform` of the sheet, to below the screen. 520 ms, the same `linear()` spring. measured.
- The 5 states with the search field below the title have the same transitions, with the same values. Their records in `transitions.json` have the labels `browse-search-first-catalogue`, `browse-search-first-filtered` and `browse-search-first-closed`.

#### Hard Cases

- Long list: the sheet stops 48 px below the top of the screen. The rows scroll inside the sheet. The head and the search field do not move.
- Section with no match: its title does not show.
- Filter and text together: the rows must match the two. Clear filters takes the two away.
- Count: the designer drew the count beside the title.
- Keyboard of the phone: the sketch does not draw the search field above an open keyboard.
- Wide screen: the sketch keeps the width of a phone in a wide window.
- Reduced motion: the sheet and the scrim show at once.
- Error and slow network: the sketch draws no such state.
- Search field below the title: the head does not move. The search field and the chips scroll with the rows.

#### Notes

- The sheet is the sheet of this pattern, 48 px below the top of the screen. The three ways to close and the drag are the same.
- The search field is at the bottom, where the thumb reaches it. It stays in view while the rows scroll.
- One action button on each row is the shortest way to the result. The person does not open the record first.
- The chips are one choice. "All" takes the filter away. Use the same sheet with other content for other records.
- The sketch draws people as sample records.
- The screen behind the sheet is not part of this pattern. The sketch draws it as a plain box.
- The search field is the first control below the title. Use this layout when the sheet is a dialog on a wide screen, where no thumb must reach the field.
- The designer drew the 5 states with the search field below the title.

### `stack` — Stack of sheets
File: sketch-stack.html

Best for: a phone app with settings in levels, where each row opens a deeper sheet and the person sees how many levels are open.

Row opens: the next level, in a new sheet above the open one.

Related: `navigation/bottom-sheet` is one sheet with one level. `navigation/action-menu` puts a short menu in a sheet on a phone.

#### States

- `stack-closed`: the page of the account, with the avatar, the name and the role of the person, and a Settings button. No sheet shows. Opens on: Close on the first sheet, Close all on a deeper sheet, Escape on the first sheet, or a press outside the first sheet.
- `stack-one`: one sheet at the bottom of the screen, as tall as its content. The page behind it is dim and takes no input. The sheet has a grab handle, the title "Settings" and a Close button. Its content is a profile row with a chevron, and 2 rows with a switch. Opens on: tap on the Settings button.
- `stack-two`: a second sheet, "Edit profile", lies on the first one. The first sheet is behind it, 5% smaller and grey, and only its top edge shows, 10 px above the top sheet. The first sheet takes no input. The head of the top sheet has a back button at the left and a Close all button at the right. Its content is the avatar with a Change photo button, the fields Name and Role, and a Save changes button that is off. Opens on: tap on the profile row of the first sheet.
- `stack-three`: a third sheet, "Change photo", lies on the two others. The sheets behind it are 5% and 10% smaller, and the edge of each one shows. Its content is 6 round photos, with a ring on the chosen one, and the buttons Remove and Apply. Opens on: tap on Change photo in the second sheet.
- `stack-long-title`: the title of the second sheet is long. It goes to 3 lines between the back button and the Close all button, and the buttons stay in the centre of the head. Drawn by the agent. Opens on: a level with a long title.
- `stack-tall-content`: the first sheet has 13 rows with a switch. The sheet stops 68 px below the top of the screen, and the rows scroll inside it. The head does not move. Drawn by the agent. Opens on: a level with more content than the screen holds.
- `stack-hover-focus`: the Close button has the focus outline of the kit. The profile row has a pale ground, as it has below the pointer. Drawn by the agent. Opens on: Tab in the sheet, and the pointer on a row.
- `stack-unsaved-change`: the Name field of the second sheet holds a new name, and the Save button is on. Opens on: a change in a field of the second sheet.

#### Transitions

- `stack-closed` to `stack-one`. Trigger: tap on the Settings button. Moves: the sheet rises from below the screen, translate 240 ms, cubic-bezier(0.22, 1, 0.36, 1). estimated. The scrim shows, opacity 140 ms, cubic-bezier(0.22, 1, 0.36, 1). estimated.
- `stack-one` to `stack-two`, and `stack-two` to `stack-three`. Trigger: tap on the control that opens the next level. Moves: the new sheet rises, translate 240 ms. At the same time each sheet below it becomes 5% smaller and moves up to show its edge, scale 240 ms. The same curve. estimated.
- A step back: `stack-three` to `stack-two`, and `stack-two` to `stack-one`. Trigger: tap on the back button, Escape, a press outside the sheets, Apply or Remove, or Save. Moves: the top sheet falls below the screen, translate 240 ms. The sheets below it come forward, scale 240 ms. The same curve. estimated.
- Each open state to `stack-closed`. Trigger: tap on Close all, or on Close in the first sheet. Moves: each sheet falls, translate 240 ms. The scrim goes, opacity 140 ms. estimated.
- A row in each sheet. Trigger: the pointer on the row. Moves: the ground of the row, background-color 140 ms, cubic-bezier(0.22, 1, 0.36, 1). measured.
- Drag: the top sheet follows the finger down, with no duration. A drag up moves the sheet less than the finger. A release after 35% of the sheet height, or faster than 450 px in a second, closes the top sheet only. The sketch does not draw the drag.
- Reduced motion: each sheet shows and closes at once.

#### Hard Cases

- Wide screen: from 600 px, the tablet width of the kit, each level is a dialog in the centre of the screen, with no grab handle and no drag. The stack is the same: the dialogs below the top one are smaller, and 14 px of each one shows.
- Keyboard: Tab stays in the top sheet. Escape closes only the top sheet. After a step back, the focus returns to the control that opened the closed level.
- Close and Close all: the first sheet has a Close button. A deeper sheet has a back button for one step and a Close all button for each level.
- Sheets below the top: they take no input, and a screen reader does not read them.
- Page behind: it does not scroll while a sheet is open.
- Height: each sheet is as tall as its content, so the stack changes its height with each level. The edges of the lower sheets always show above the top sheet.
- Tall content: the content scrolls inside its sheet. The head and the foot of the sheet do not move.
- Unsaved change: the Save button is on only after a change. The sketch asks no question before a step back. A product that must keep the change asks before the step back.
- Depth: the sketch shows 3 levels. A deeper stack shows too many edges, so give a deeper task its own page.

#### Notes

- The edges of the lower sheets tell the person how many steps back the page is. Keep one edge for each level.
- A stack of sheets is for a phone. On a wide screen the same levels are dialogs in the centre, and the page behind stays in view.
- A press outside the sheets closes the top sheet only, as Escape does.
- Use a stack only when each level is short. A long form or a list of records needs a page.
- The sheets are 44 px controls with the kit switch, field and button. The words and the names are sample content.
- Local components: the stack of sheets with the edges of the lower levels, and the round photo choice.
