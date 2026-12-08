# Auto-save settings

Captured: 2026-12-08, from one picture and 10 screenshots
Best for: a product where a person keeps their own settings and expects each change to save at once, with no Save button.
Row opens: in place. A control in a row saves when it changes. In the advanced variation, the Edit link under a fact opens a small window over the page, as the source does. An info hint next to a fixed fact opens a short note.
Layer: region
Contains: row: kit controls (text field, select, switch, button); save-status: kit text (needs state ids `saving`, `saved`, `failed`); editor-window (optional): kit dialog (needs state ids `editor`, `list-menu`, `list-add`); delete-confirm: kit dialog
Related: `settings/fact-rows` has the same read rows with an Edit link, but its small window has a Save button, and it has no save status. `settings/settings` is the frame of this page. `settings/notification-settings` shows the word "Saved" before one switch, and this pattern gives that word to each kind of control.

## Variations

The variation test of `references/patterns.md` gives one pattern. Question 1: the two references are not one value in two looks. Question 2: they are not one pattern at two widths. Question 3: one "Best for" sentence fits both, and the same slots fit both: a row, a save status and a delete confirm. So they are variations.

- `simple`: a short page where each setting is one control in its row. Best when each setting is one value, such as a name, a choice from a list or a switch. State ids: `simple-idle`, `simple-saving`, `simple-saved`, `simple-failed`, `simple-delete-confirm`. File: sketch.html.
- `advanced`: a profile page where a fact is read text with an Edit link under it, a fixed fact has an info hint, and a fact that has more parts or is a list opens in a small window. Best when some facts have more than one part, such as a name or an address, or are a list, such as email addresses. State ids: `advanced-idle`, `advanced-saving`, `advanced-saved`, `advanced-failed`, `advanced-delete-confirm`, `advanced-theme-open`, `advanced-hint`, `advanced-name-editor`, `advanced-address-editor`, `advanced-emails-editor`, `advanced-email-menu`, `advanced-email-add`. File: sketch-advanced.html.

`sketch.html` holds the simple variation, and `sketch-advanced.html` holds the advanced variation. The kit of this version has no variation switch, so the address `#<state-id>` shows a state, such as `#simple-idle` or `#advanced-idle`.

## States

- `simple-idle`: a title and a list of rows. A row has a label, one help line and one control: a text field for the display name, 2 selects (language, time zone) and a switch for the keyboard shortcuts. A last row holds a "Delete account" button. The page has no Save button. Opens on: the first visit.
- `simple-saving`: the display name has a new value. The word "Saving…" stands on the line of the field, and the field stays enabled. Opens on: a change of a control. For a text field, a change is Enter or the loss of focus. Drawn by the agent, because the source pictures show no such state.
- `simple-saved`: the word "Saved" stands on the line of the field. It stays until the next change. Opens on: the end of the save. Drawn by the agent, because the source pictures show no such state.
- `simple-failed`: the field keeps the new value. The error "Error: Not saved." and a "Retry" button stand on the line of the field. A click on "Retry" shows `simple-saving`. Opens on: a refused save. Drawn by the agent, because the source pictures show no such state.
- `simple-delete-confirm`: a small window over the page asks "Delete this account?" and says that the person cannot undo it. It has "Cancel", which has the focus, and "Delete account". A click on "Delete account" closes the window and shows a toast. The delete has no effect on the page until the person confirms. Opens on: a click on "Delete account". The source shows a Delete button and no window. The agent drew the confirm.
- `advanced-idle`: a head with the avatar, the name and a role badge. Below it, one row for each fact. A fact has a label and a help line at the left, and its value at the right. A fact that a person can change has an Edit link with a chevron below the value, as in the source. The facts are the email addresses, the preferred name and the mailing address. The emails row also has a "Learn about managing emails" link below its help line. The legal name and the date of birth have no Edit link. Each has an info hint button after its label. The phone number is read text only. Then 3 controls that save on change: a theme list and 2 switches. The theme list has the small label "Theme" above a box with the chosen value and a down chevron, as in the source. The last row holds a "Delete profile" button. The page has no Save button. Opens on: the first visit.
- `advanced-saving`: the preferred name row shows the new value, and the word "Saving…" stands after its Edit link. Opens on: "Update" in an editor window. In the sketch, this state ends after 700 ms with `advanced-saved`.
- `advanced-saved`: the word "Saved" stands after the Edit link. Opens on: the end of the save. Drawn by the agent, because the source pictures show no such state.
- `advanced-failed`: the row shows the new value, the error "Error: Not saved." and a "Retry" button. Opens on: a refused save. Drawn by the agent, because the source pictures show no such state.
- `advanced-theme-open`: the theme list is open under its box. It is a simple list of 3 items: "System default" with the help line "Matches your system setting", "Dark mode" and "Light mode". A check mark stands at the end of the chosen item. A click on an item closes the list, shows the new value in the box and saves at once, with the save status after the box. Escape closes the list with no change. Opens on: a click on the box.
- `advanced-hint`: the note of the legal name hint is open under its info button: "Your legal name comes from your identity check. Support changes it." Escape or a click outside closes it. Opens on: a click on the info button. The source shows the info button. The agent wrote the note.
- `advanced-delete-confirm`: the same small window as `simple-delete-confirm`, for the profile. Opens on: a click on "Delete profile".
- `advanced-name-editor`: a small window with the title "Edit preferred name", 2 fields (first name, last name), "Cancel" and "Update". The page behind it does not change. "Cancel" closes the window with no save. "Update" closes it and shows `advanced-saving`. Opens on: a click on Edit in the preferred name row.
- `advanced-address-editor`: a small window with the title "Edit mailing address". It has a select for the country, 2 lines of address, the city, and the region and the postal code side by side. It has "Cancel" and "Update". Opens on: a click on Edit in the mailing address row.
- `advanced-emails-editor`: a small window with the title "Emails" and one sentence. A list of addresses, each with an options button at the end. The first address has the badge "Primary". Below the list, an "Add email" button. One "Done" button closes the window. The window has no Cancel and no Save, because each change in the list saves at once. The source has Cancel and Save here, and the agent chose this to keep the rule of no Save button. Opens on: a click on "Edit emails".
- `advanced-email-menu`: the same window with the menu of one address open under its options button. The menu has "Make primary" and "Remove". On the primary address, the menu has one disabled item that says why: "Remove (the primary address stays)". A click on an item saves at once and shows a toast. Opens on: a click on the options button. The source shows one item, "Edit security email". The agent chose the items.
- `advanced-email-add`: the same window. The "Add email" button gives place to a field, an "Add" button and a "Cancel" button. A click on "Add" saves at once. Opens on: a click on "Add email".

## Transitions

- `simple-idle` to `simple-saving`. Trigger: a change of a control. Moves: the word "Saving…" fades in (opacity 150 ms, ease-out). estimated. A switch moves its thumb (transform 160 ms, the easing of the kit). estimated.
- `simple-saving` to `simple-saved`. Trigger: a timer of 700 ms, a sample of the server. Moves: the word "Saved" fades in (opacity 150 ms, ease-out). estimated.
- `simple-saving` to `simple-failed`, and `advanced-saving` to `advanced-failed`. Trigger: a refused save. Moves: the error and the "Retry" button fade in (opacity 150 ms, ease-out). estimated. The sketch has no real server, so the state opens from its address.
- `simple-failed` to `simple-saving`. Trigger: a click on "Retry". Moves: the same fade. estimated.
- `advanced-idle` to each editor state, and back. Trigger: a click on Edit, on "Cancel", on "Done" or Escape. Moves: the small window shows and goes at once. 0 ms, none. estimated. The pictures show no motion.
- `advanced-name-editor` and `advanced-address-editor` to `advanced-saving`. Trigger: a click on "Update". Moves: the window goes at once, and the word "Saving…" fades in (opacity 150 ms, ease-out). estimated.
- `advanced-emails-editor` to `advanced-email-menu` and `advanced-email-add`. Trigger: a click on the options button, or on "Add email". Moves: the menu or the field shows at once. 0 ms, none. estimated.

The sketch does not draw the duration of the real save. A real product saves in about 200 ms to 1 s. A product that answers faster than 300 ms can show "Saved" with no "Saving…".

## Hard cases

- Failed save: the control keeps the new value, and the row shows the error and "Retry". The row does not go back to the old value without a word, because the person would not know what the server holds.
- Many changes in a row: each row has its own status, so 2 saves do not hide each other. A new change to the same row replaces its status.
- Text field: a text field saves when it loses focus or on Enter, not at each key. A select and a switch save at once.
- Slow network: "Saving…" stays on the line of the control, and the control stays enabled.
- Fixed fact: a fact that the person cannot change, such as a legal name, has no button, and its help line says who changes it.
- Several parts or a list: a fact with more than one part, or with a list, opens in a small window. In the window, "Update" is the commit of the parts, not a Save button of the page. The list window saves each change at once.
- Delete: the destructive button never acts alone. It opens a window with "Cancel" first, and the person confirms.
- Narrow screen: the label and its help line stand above the control. The status stays on the line of the control and wraps below it when the line is full.
- Screen reader: the status is a live region, so a person hears "Saving…", "Saved" or the error.

## Notes

- No Save button stands on the page. The status word next to the control is the only sign that the change is safe, so keep it on every row that saves.
- Keep the status on the line of its control, so that the rows do not move when it changes.
- Keep a read value with an Edit link for a fact with more than one part. A field of the page for each part would save a half-written name.
- The source pages also have parts that this sketch leaves out: a side list of sections, a company switcher, a search field, a profile picture, a phone number, a date of birth, an account for refunds, a receipt matching switch and a form to opt in to text messages. Each is a part of one product.
- The source pictures show no saving, saved, failed or delete-confirm state. The agent drew them. Form `inline-word`: the status word on the line of the control. Use it when the row is small. A toast for each save would stack on a page with many switches.
- Sample words are neutral. The pictures hold personal data, and no record or sketch file copies it.
