# Catalogue sheet

Captured: 2026-11-20, recorded by an agent
Best for: a phone app where a person looks through a set of records, makes the set smaller, and does one action on a record.
Row opens: on the record's own page. The action button of the row closes the sheet first.
Related: `pickers/record-picker` puts the search field below the title. `pickers/record-picker` has a checkbox on each row and one button for the checked rows. `navigation/bottom-sheet` draws the sheet.

## States

- `closed`: the screen with the button that opens the catalogue. No sheet shows. A plain box stands for the screen. Opens on: Close, a press outside the sheet, Escape, the action of a row, or the release of a long drag.
- `catalogue`: a sheet of the full height. It has a grab handle, a title, a count of the rows, a Close button, filter chips and sections with a title. Each row has an avatar, a name, one line and an action button. A search field stays at the bottom of the sheet. Opens on: tap on the button of the screen.
- `filtered`: the chip of one filter is filled. Only the rows of that filter show, and the count is smaller. Opens on: tap on a chip.
- `search`: the search field has text. Only the rows with that text show. A section with no such row does not show. Opens on: a key in the search field.
- `no-match`: one sentence that says no row matches, and a Clear filters button. Opens on: a filter and a text that no row has together.

## Transitions

- `closed` to `catalogue`. Trigger: tap on the button of the screen. Moves: the sheet rises from below the screen, with the animation `directory-enter`. 520 ms, linear(0 0%, 0.009 1.05%, 0.035 2.1%, 0.141 4.4%, 0.281 6.7%, 0.723 12.9%, 0.938 16.7%, 1.017 18.6%, 1.077 20.5%, 1.121 22.4%, 1.149 24.3%, 1.159 25.7%, 1.163 27.1%, 1.161 28.5%, 1.154 29.9%, 1.129 32.8%, 1.051 39.6%, 1.017 43.1%, 0.991 47.05%, 0.977 51%, 0.974 53.8%, 0.975 57.1%, 0.997 69.8%, 1.003 76.9%, 1 100%). measured.
- `closed` to `catalogue`. Trigger: the same tap. Moves: the scrim shows, with the animation `scrim-enter`. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured.
- `catalogue` to `filtered`. Trigger: tap on a chip. Moves: while the finger is down, the chip shrinks to `scale(0.96)` and its `background-color` changes. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured. The rows change at once.
- `catalogue` to `search`, and `search` to `no-match`. Trigger: a key. Moves: the rows change at once. This move has no duration.
- `no-match` to `catalogue`. Trigger: tap on Clear filters. Moves: the rows show at once. The button has the same 120 ms press as a chip.
- An open sheet to `closed`. Trigger: tap on Close, a press outside the sheet, Escape, or the action of a row. Moves: the sheet leaves at once, and the scrim fades out with the animation `scrim-exit`. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured.
- An open sheet to `closed`. Trigger: the release of a drag down on the head, after one third of the sheet height. Moves: the `transform` of the sheet, to below the screen. 520 ms, the same `linear()` spring. measured.

## Hard cases

- Long list: the sheet stops 48 px below the top of the screen. The rows scroll inside the sheet. The head and the search field do not move.
- Section with no match: its title does not show.
- Filter and text together: the rows must match the two. Clear filters takes the two away.
- Count: the source shows no count beside the title. The count of the sketch is drawn.
- Keyboard of the phone: the source does not show the search field above an open keyboard.
- Wide screen: from 736 px, the source shows the sheet as a dialog in the centre, with no grab handle.
- Reduced motion: the source plays none of these animations.
- Error and slow network: the source shows no such state.

## Notes

- The sheet is that of `navigation/bottom-sheet` at the full height. The three ways to close and the drag are the same.
- The search field is at the bottom, where the thumb reaches it. It stays in view while the rows scroll.
- One action button on each row is the shortest way to the result. The person does not open the record first.
- The chips are one choice. "All" takes the filter away. Use the sheet of `navigation/bottom-sheet` with other content for other records.
- The sketch draws people as sample records. The source lists the assistants of that app, with their pictures and marks. The marks are in `communication/avatar-badges`.
- The screen behind the sheet is not part of this pattern. The sketch draws it as a plain box.

## Variations

### `sheet-many` — Catalogue sheet with multi-select

Best for: a phone app where a person does one action on many records of a set, such as an invitation to a group.

Row opens: on the record's own page. A tap on a row only checks it. The button at the bottom closes the sheet first.

Related: `pickers/record-picker` has one action button on each row. `pickers/record-picker` has the same search field below the title. `navigation/bottom-sheet` draws the sheet.

#### States

- `sheet-many-closed`: the screen with the button that opens the catalogue. No sheet shows. A plain box stands for the screen. Opens on: Close, a press outside the sheet, Escape, the button at the bottom of the sheet, or the release of a long drag.
- `sheet-many-catalogue`: a sheet of the full height. It has a grab handle, a title, a count of the rows and a Close button. A search field is below the title, above the filter chips. Each row has an avatar, a name, one line and a checkbox. One button at the bottom shows the number of the checked rows. Opens on: tap on the button of the screen. The source shows no checkbox.
- `sheet-many-filtered`: the chip of one filter is filled. Only the rows of that filter show, and the count is smaller. Opens on: tap on a chip.
- `sheet-many-search`: the search field has text. Only the rows with that text show. A section with no such row does not show. Opens on: a key in the search field.
- `sheet-many-no-match`: one sentence that says no row matches, and a Clear filters button. Opens on: a filter and a text that no row has together.

#### Transitions

- `sheet-many-closed` to `sheet-many-catalogue`. Trigger: tap on the button of the screen. Moves: the sheet rises from below the screen, with the animation `directory-enter`. 520 ms, linear(0 0%, 0.009 1.05%, 0.035 2.1%, 0.141 4.4%, 0.281 6.7%, 0.723 12.9%, 0.938 16.7%, 1.017 18.6%, 1.077 20.5%, 1.121 22.4%, 1.149 24.3%, 1.159 25.7%, 1.163 27.1%, 1.161 28.5%, 1.154 29.9%, 1.129 32.8%, 1.051 39.6%, 1.017 43.1%, 0.991 47.05%, 0.977 51%, 0.974 53.8%, 0.975 57.1%, 0.997 69.8%, 1.003 76.9%, 1 100%). measured.
- `sheet-many-closed` to `sheet-many-catalogue`. Trigger: the same tap. Moves: the scrim shows, with the animation `scrim-enter`. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured.
- `sheet-many-catalogue` to `sheet-many-filtered`. Trigger: tap on a chip. Moves: while the finger is down, the chip shrinks to `scale(0.96)` and its `background-color` changes. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured. The rows change at once.
- `sheet-many-catalogue` to `sheet-many-search`, and `sheet-many-search` to `sheet-many-no-match`. Trigger: a key. Moves: the rows change at once. This move has no duration.
- `sheet-many-no-match` to `sheet-many-catalogue`. Trigger: tap on Clear filters. Moves: the rows show at once. The button has the same 120 ms press as a chip.
- An open sheet to `sheet-many-closed`. Trigger: tap on Close, a press outside the sheet, Escape, or the button at the bottom. Moves: the sheet leaves at once, and the scrim fades out with the animation `scrim-exit`. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured.
- An open sheet to `sheet-many-closed`. Trigger: the release of a drag down on the head, after one third of the sheet height. Moves: the `transform` of the sheet, to below the screen. 520 ms, the same `linear()` spring. measured.

#### Hard Cases

- Long list: the sheet stops 48 px below the top of the screen. The rows scroll inside the sheet. The head and the button at the bottom do not move.
- Section with no match: its title does not show.
- Filter and text together: the rows must match the two. Clear filters takes the two away.
- Count: the source shows no count beside the title. The count of the sketch is drawn.
- Keyboard of the phone: the source does not show the search field above an open keyboard.
- Wide screen: from 736 px, the source shows the sheet as a dialog in the centre, with no grab handle.
- Reduced motion: the source plays none of these animations.
- Error and slow network: the source shows no such state.
- No checked row: the button at the bottom is not in use.
- Checked row that a filter hides: the row stays checked, and the button counts it.

#### Notes

- The sheet is that of `navigation/bottom-sheet` at the full height. The three ways to close and the drag are the same.
- The button at the bottom is where the thumb reaches it. It stays in view while the rows scroll.
- One button acts on each checked row. Its label shows the number, so the person knows the size of the action.
- The chips are one choice. "All" takes the filter away. Use the sheet of `navigation/bottom-sheet` with other content for other records.
- The sketch draws people as sample records. The source lists the assistants of that app, with their pictures and marks. The marks are in `communication/avatar-badges`.
- The screen behind the sheet is not part of this pattern. The sketch draws it as a plain box.
- The designer drew this pattern from `pickers/record-picker`. The source has one action button on each row.

### `sheet-search-first` — Catalogue sheet with the search at the top

Best for: a phone app where a person starts each visit to a set of records with a search, then does one action on a record.

Row opens: on the record's own page. The action button of the row closes the sheet first.

Related: `pickers/record-picker` keeps the search field at the bottom of the sheet. `pickers/record-picker` has a checkbox on each row and one button for the checked rows. `navigation/bottom-sheet` draws the sheet.

#### States

- `sheet-search-first-closed`: the screen with the button that opens the catalogue. No sheet shows. A plain box stands for the screen. Opens on: Close, a press outside the sheet, Escape, the action of a row, or the release of a long drag.
- `sheet-search-first-catalogue`: a sheet of the full height. It has a grab handle, a title, a count of the rows and a Close button. A search field is below the title, above the filter chips. Sections with a title follow. Each row has an avatar, a name, one line and an action button. Opens on: tap on the button of the screen. The source keeps the search field at the bottom.
- `sheet-search-first-filtered`: the chip of one filter is filled. Only the rows of that filter show, and the count is smaller. Opens on: tap on a chip.
- `sheet-search-first-search`: the search field has text. Only the rows with that text show. A section with no such row does not show. Opens on: a key in the search field.
- `sheet-search-first-no-match`: one sentence that says no row matches, and a Clear filters button. Opens on: a filter and a text that no row has together.

#### Transitions

- `sheet-search-first-closed` to `sheet-search-first-catalogue`. Trigger: tap on the button of the screen. Moves: the sheet rises from below the screen, with the animation `directory-enter`. 520 ms, linear(0 0%, 0.009 1.05%, 0.035 2.1%, 0.141 4.4%, 0.281 6.7%, 0.723 12.9%, 0.938 16.7%, 1.017 18.6%, 1.077 20.5%, 1.121 22.4%, 1.149 24.3%, 1.159 25.7%, 1.163 27.1%, 1.161 28.5%, 1.154 29.9%, 1.129 32.8%, 1.051 39.6%, 1.017 43.1%, 0.991 47.05%, 0.977 51%, 0.974 53.8%, 0.975 57.1%, 0.997 69.8%, 1.003 76.9%, 1 100%). measured.
- `sheet-search-first-closed` to `sheet-search-first-catalogue`. Trigger: the same tap. Moves: the scrim shows, with the animation `scrim-enter`. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured.
- `sheet-search-first-catalogue` to `sheet-search-first-filtered`. Trigger: tap on a chip. Moves: while the finger is down, the chip shrinks to `scale(0.96)` and its `background-color` changes. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured. The rows change at once.
- `sheet-search-first-catalogue` to `sheet-search-first-search`, and `sheet-search-first-search` to `sheet-search-first-no-match`. Trigger: a key. Moves: the rows change at once. This move has no duration.
- `sheet-search-first-no-match` to `sheet-search-first-catalogue`. Trigger: tap on Clear filters. Moves: the rows show at once. The button has the same 120 ms press as a chip.
- An open sheet to `sheet-search-first-closed`. Trigger: tap on Close, a press outside the sheet, Escape, or the action of a row. Moves: the sheet leaves at once, and the scrim fades out with the animation `scrim-exit`. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured.
- An open sheet to `sheet-search-first-closed`. Trigger: the release of a drag down on the head, after one third of the sheet height. Moves: the `transform` of the sheet, to below the screen. 520 ms, the same `linear()` spring. measured.

#### Hard Cases

- Long list: the sheet stops 48 px below the top of the screen. The rows scroll inside the sheet. The head does not move. The search field and the chips scroll with the rows.
- Section with no match: its title does not show.
- Filter and text together: the rows must match the two. Clear filters takes the two away.
- Count: the source shows no count beside the title. The count of the sketch is drawn.
- Keyboard of the phone: the source does not show the search field above an open keyboard.
- Wide screen: from 736 px, the source shows the sheet as a dialog in the centre, with no grab handle.
- Reduced motion: the source plays none of these animations.
- Error and slow network: the source shows no such state.

#### Notes

- The sheet is that of `navigation/bottom-sheet` at the full height. The three ways to close and the drag are the same.
- The search field is the first control below the title. Use this layout when the sheet is a dialog on a wide screen, where no thumb must reach the field.
- One action button on each row is the shortest way to the result. The person does not open the record first.
- The chips are one choice. "All" takes the filter away. Use the sheet of `navigation/bottom-sheet` with other content for other records.
- The sketch draws people as sample records. The source lists the assistants of that app, with their pictures and marks. The marks are in `communication/avatar-badges`.
- The screen behind the sheet is not part of this pattern. The sketch draws it as a plain box.
- The designer drew this pattern from `pickers/record-picker`. The source keeps the search field at the bottom of the sheet.

### `page` — Recipient picker

Best for: the first screen of a payment, where a person names who gets the money, or gives a bill that names them.

Row opens: on the record's own page. A choice in the list opens the next step of the payment for that recipient.

Related: `tasks/task-steps` shows the steps after this screen. `tasks/task-form` is the form behind Create recipient. `data/record-table` is the full list of recipients. `data/document-match` matches an uploaded document to a record.

#### States

- `page-start`: a full page with a close button and no navigation. It has a question as the title, a drop zone for a bill, the word "or", a search field for a recipient, and 2 buttons: Create recipient and Invite recipient. Opens on: Send in the menu of the top bar.
- `page-loading`: 3 dots move in a wave below the search field while the recipients load. The recorder read the animation. No source picture shows it, so its place is drawn. Opens on: the first focus in the search field.
- `page-search-open`: a list of the recipients opens below the search field. Opens on: focus in the search field, after the recipients load.
- `page-results`: the list shows only the recipients that match the typed letters, with the matched letters underlined. The last 2 rows create or invite a recipient with the typed name. Opens on: typed letters.
- `page-no-match`: the list has only the 2 rows that create or invite a recipient with the typed name. The source shows no such state, so it is drawn. Opens on: typed letters that match no recipient.

#### Transitions

- `page-start` to `page-loading`. Trigger: focus in the search field. Moves: 3 dots move up and down, each 100 ms after the dot before it (animation rp_wave). 1500 ms for one cycle, cubic-bezier(0.05, 0.2, 0.35, 1), delays of 0, 100 and 200 ms. measured.
- `page-loading` to `page-search-open`. Trigger: the recipients arrive. Moves: a container moves (transform). 500 ms, cubic-bezier(0.32, 0.72, 0, 1). measured duration and easing. The recorder does not say which part moves. The sketch moves the list down by 8 px to its place: estimated.
- `page-search-open` to `page-results`. Trigger: a typed letter. Moves: nothing. The list changes at once. estimated.

#### Hard Cases

- A new recipient: the typed name stays, and the last rows of the list offer to create or to invite that name. The person does not type it again.
- Many recipients: the list scrolls in its own box.
- Two recipients with the same name: the source does not show it. A product can add the bank or the last payment to each row.
- A bill in place of a name: the drop zone reads the recipient and the amount from the file. See `data/document-match`.
- Slow network: the dots show below the field until the recipients arrive.
- Narrow screen: at 390 px the 2 buttons stack, and the list takes the width of the field.

#### Notes

- The page has no navigation. A payment is one task, and the close button is the only way out.
- The search field is a search and a create in one. A person who types a new name is already one click from the create form.
- Create makes the recipient now. Invite asks the recipient to enter their own bank details. Both stay visible below the field.
- Invite has an envelope glyph, because the invite goes by e-mail. New glyph in this sketch: `mail`.
- Left out, because only the source has it: the product mark with the company name at the top left.
