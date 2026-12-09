# Per-section save settings

Captured: 2026-12-08, from 10 screenshots
Best for: a settings page of a product where a person keeps their own settings and expects each change to save at once, with no Save button. The page has many kinds of row: a value with an Edit link, an inline field, switches, check boxes, a fixed value, a secret and a danger row.
Row opens: in place. A control in a row saves when it changes. The Edit link under a value opens a small window over the page, or a simple menu for a choice. An info hint next to a fixed value opens a short note.
Layer: region
Contains: row: kit controls (menu button, switch, check box, radio, field, button, link); save-status: kit text (needs state ids `saving`, `saved`, `failed`); editor-window (optional): kit dialog (needs state ids `name-editor`, `address-editor`, `emails-editor`, `password-editor`, `request-change`, `email-menu`, `email-add`); delete-confirm: kit dialog
Related: `settings/fact-rows` has the same read rows with an Edit link, but its small window has a Save button, and it has no save status. `settings/settings` is the frame of this page. `settings/notification-settings` shows the word "Saved" before one switch, and this pattern gives that word to each kind of control.

## States

Each row has its current value in view and a way to change it. The agent drew each state that the source pictures do not show, and each state line says so.

- `idle`: the title "Settings" and 5 groups of rows: Account, Preferences, Notifications, Privacy and Danger zone. A row has a label and a help line at the left, and its value and control at the right. The page has no Save button and no profile head. The rows, with the kind of each:
  - Display name: one-part text value "Sam R." and an Edit link with a chevron under it.
  - Address: multi-part value of 3 lines and an Edit link.
  - Emails: list value of 2 addresses and an "Edit emails" link.
  - Legal name and Date of birth: a value, an info hint button after the label, and a "Request change" link. Only support changes these values.
  - Password: the masked value and a "Change" link.
  - Theme: the choice as text, "System default", with an Edit link and a down chevron. It is text, not a box.
  - Workspace URL: an inline text field that saves when it loses focus or on Enter.
  - Compact view, Desktop alerts, Analytics and Advertising: a switch that saves at once.
  - Email notifications: a group of 3 check boxes that saves at once.
  - Summary email: a group of 3 radio buttons that saves at once.
  - Delete account: a "Delete account" button.

  Each row that saves has an empty save status on the line of its control. Opens on: the first visit. The source shows the Edit rows, the hints, the theme and the delete row. The agent drew the other rows.
- `saving`: the Display name row shows the new value "Sam Rivera" and the word "Saving…" after the Edit link. Opens on: a change of any control, or "Update" in a window. Drawn by the agent, because the source pictures show no such state.
- `saved`: the word "Saved" stands after the Edit link. Opens on: the end of the save. Drawn by the agent, because the source pictures show no such state.
- `failed`: the row shows the new value, the error "Error: Not saved." and a "Retry" link on the same line, so the row does not grow. A click on "Retry" starts the save again. Opens on: a refused save. Drawn by the agent, because the source pictures show no such state.
- `theme-open`: the theme menu is open under the Edit link. It is a simple list of 3 items: "System default" with the help line "Matches your system setting", "Dark mode" and "Light mode". A check mark stands at the end of the chosen item. A click on an item closes the menu, shows the new value as text and saves at once, with the save status after the Edit link. Escape closes the menu with no change. Opens on: a click on the Edit link of Theme.
- `hint`: the note of the legal name hint is open under its info button: "Your legal name comes from your identity check. Support changes it." Escape or a click outside closes it. Opens on: a click on the info button. The source shows the info button. The agent wrote the note. The date of birth hint works the same way.
- `request-change`: a small window that names the fact, such as "Request a change to your legal name", one sentence, one field with the label "New legal name", "Cancel" and "Send request". The Date of birth row opens the same window with "date of birth" in its title and label. "Send request" closes the window and shows a toast. The page behind it does not change. Opens on: a click on "Request change" in the Legal name or the Date of birth row. The source shows no such window. The agent drew it.
- `delete-confirm`: a small window over the page asks "Delete this account?" and says that the person cannot undo it. It has "Cancel", which has the focus, and "Delete account". A click on "Delete account" closes the window and shows a toast. The delete has no effect on the page until the person confirms. Opens on: a click on "Delete account". The source shows no such window. The agent drew the confirm.
- `name-editor`: a small window with the title "Edit display name", one field, "Cancel" and "Update". The page behind it does not change. "Cancel" closes the window with no save. "Update" closes it and the row shows `saving`. Opens on: a click on Edit in the Display name row. The source shows a window with 2 fields. The agent cut it to one field to show the one-part value.
- `address-editor`: a small window with the title "Edit address". It has a select for the country, 2 lines of address, the city, and the region and the postal code side by side. It has "Cancel" and "Update". Opens on: a click on Edit in the Address row.
- `emails-editor`: a small window with the title "Emails" and one sentence. A list of addresses, one on each line with a divider between them, each with an options button at the end. The first address has the badge "Primary". Below the list, an "Add email" button. One "Done" button closes the window. The window has no Cancel and no Save, because each change in the list saves at once. The source has Cancel and Save here, and the agent chose this to keep the rule of no Save button. Opens on: a click on "Edit emails".
- `email-menu`: the same window with the menu of one address open under its options button. The menu has "Make primary" and "Remove". On the primary address, the menu has one disabled item that says why: "Remove (the primary address stays)". A click on an item saves at once and shows a toast. Opens on: a click on the options button. The source shows one item, "Edit security email". The agent chose the items.
- `email-add`: the same window. The "Add email" button gives place to a full-width field "New email address" and, below it on the right, "Cancel" and "Add email". "Done" hides while the field is open, so the window has one main button. A click on "Add email" saves at once and shows a toast. "Cancel" goes back to `emails-editor`. Opens on: a click on "Add email".
- `password-editor`: a small window with the title "Change password", 2 password fields, "Cancel" and "Update". "Update" closes the window and shows a toast. Opens on: a click on "Change" in the Password row. The source shows no password row. The agent drew it.

## Transitions

- `idle` to `saving`. Trigger: a change of the theme menu, a switch, a check box, a radio button or an inline field. Moves: the word "Saving…" fades in (opacity 150 ms, ease-out). estimated. A switch moves its thumb (transform 160 ms, the easing of the kit). estimated.
- `saving` to `saved`. Trigger: a timer of 700 ms, a sample of the server. Moves: the word "Saved" fades in (opacity 150 ms, ease-out). estimated.
- `saving` to `failed`. Trigger: a refused save. Moves: the error and the "Retry" button fade in (opacity 150 ms, ease-out). estimated. The sketch has no real server, so the state opens from its address.
- `failed` to `saving`. Trigger: a click on "Retry". Moves: the same fade. estimated.
- `idle` to each editor state, and back. Trigger: a click on Edit, on "Cancel", on "Done" or Escape. Moves: the small window shows and goes at once. 0 ms, none. estimated. The pictures show no motion.
- `name-editor` and `address-editor` to `idle` with `saving` on the row. Trigger: a click on "Update". Moves: the window goes at once, and the word "Saving…" fades in (opacity 150 ms, ease-out). estimated.
- `emails-editor` to `email-menu` and `email-add`. Trigger: a click on the options button, or on "Add email". Moves: the menu or the field shows at once. 0 ms, none. estimated.

The sketch does not draw the duration of the real save. A real product saves in about 200 ms to 1 s. A product that answers faster than 300 ms can show "Saved" with no "Saving…".

## Hard cases

- Failed save: the control keeps the new value, and the row shows the error and "Retry". The row does not go back to the old value without a word, because the person would not know what the server holds.
- Many changes in a row: each row has its own status, so 2 saves do not hide each other. A new change to the same row replaces its status.
- Text field: an inline field saves when it loses focus or on Enter, and only if the value changed. A value with more than one part uses an Edit link and a window, so a half-written value never saves. A switch, a check box, a radio button and a menu pick save at once.
- Slow network: "Saving…" stays on the line of the control, and the control stays enabled.
- Fixed value: a value that only support changes, such as a legal name, has an info hint that says who changes it, and a "Request change" link. The link opens a short window. It does not change the value on the page.
- Secret: a password shows masked, and its "Change" link opens a window. The page never shows the value.
- Several parts or a list: a fact with more than one part, or with a list, opens in a small window. In the window, "Update" is the commit of the parts, not a Save button of the page. The list window saves each change at once.
- Delete: the destructive button never acts alone. It opens a window with "Cancel" first, and the person confirms.
- Narrow screen: the label and its help line stand above the control. The status stays on the line of the control and wraps below it when the line is full.
- Screen reader: the status is a live region, so a person hears "Saving…", "Saved" or the error.

## Notes

- No Save button stands on the page. The status word next to the control is the only sign that the change is safe, so keep it on every row that saves.
- Keep the status on the line of its control, so that the rows do not move when it changes.
- Keep a read value with an Edit link for a fact with more than one part. A field of the page for each part would save a half-written name.
- The source pages also have parts that this sketch leaves out: a side list of sections, a company switcher, a search field, a profile picture, an account for refunds, a receipt matching switch and a form to opt in to text messages. Each is a part of one product. The agent made the page general, with no profile head, and drew the rows that the source does not show: the inline field, the check boxes, the radio buttons, the password and the request-change window.
- Every row shows its current value, or its current setting, and a way to change it. A value that a person cannot change shows a "Request change" link.
- The source screenshots show no saving, saved, failed, request-change, password or delete-confirm state. The agent drew them. Form `inline-word`: the status word on the line of the control. Use it when the row is small. A toast for each save would stack on a page with many switches.
- Sample words are neutral. The pictures hold personal data, and no record or sketch file copies it.
