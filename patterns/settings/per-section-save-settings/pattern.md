# Per-section save settings

Captured: 2026-12-08, from 10 screenshots
Best for: a settings page of a product where a person keeps their own settings. The page shows only the current values as text, and each change saves for its row, with no Save button on the page. The page has many kinds of value: one-part text, parts, a list, a theme, a web address, check boxes, a radio group, switches, a fixed value, a secret and a danger row.
Row opens: in a small window over the page. The Edit link under a value opens the window of that one value. A group of check boxes, radio buttons and switches shows as one row that sums up its settings in short lines. Its Edit link opens one window that edits the whole group. An info hint next to a fixed value opens a short note. In the Logo row, the logo is the control. A click on it opens the image upload modal, and the x on it removes the logo at once with no window.
Layer: region
Contains: read-row: kit text and link (needs state id `idle`); logo-control: the avatar control of `profile/avatar-upload` in a rounded square (needs state ids `idle`, `no-logo`, `logo-removed`); logo-window: the pick step of `data/image-upload-modal` in a kit dialog (needs state id `logo-upload`); save-status: kit text (needs state ids `saving`, `saved`, `failed`, `logo-removed`); editor-window: kit dialog with kit fields, check boxes, radio buttons and switches (needs state ids `name-editor`, `address-editor`, `emails-editor`, `email-menu`, `email-add`, `password-editor`, `request-change`, `workspace-editor`, `notifications-editor`, `privacy-editor`); theme-window: `settings/theme-switch-preview-cards` in a kit dialog (needs state id `theme-editor`); delete-confirm: kit dialog
Related: `settings/fact-rows` has the same read rows with an Edit link, but its small window has a Save button, and it has no save status. `settings/theme-switch-preview-cards` gives the cards of the theme window. `settings/settings` is the frame of this page. `settings/notification-settings` shows the word "Saved" before one switch, and this pattern gives that word to each row and section. `data/image-upload-modal` is the window for the row of an image value, such as a logo.

## States

Each row has its current value in view as text, and a way to change it. The page itself has no input: no field, no switch, no check box and no radio button. The agent drew each state that the source pictures do not show, and each state line says so.

- `idle`: the title "Settings" and 4 groups: Account, Preferences, Privacy and Danger zone. A row has a label and a help line at the left, and its value as text at the right. The page has no Save button, no input and no profile head. The rows, with the kind of each:
  - Display name: one-part text value "Sam R." and an Edit link with a chevron under it.
  - Address: multi-part value of 3 lines and an Edit link.
  - Emails: list value of 2 addresses and an "Edit emails" link.
  - Legal name and Date of birth: a value, an info hint button after the label, and a "Request change" link. Only support changes these values.
  - Password: the masked value and a "Change" link.
  - Theme: the theme as text, "Match system", and an Edit link.
  - Workspace URL: the address as text, "harbor-team", and an Edit link.
  - Logo: the logo in a 96 px rounded square, with a pencil badge at its lower right and a round x at its upper right. The logo is the button, with the name "Change logo". It has no Edit link and no file name. "Row with two actions" gives the rule.
  - Notifications, in the Preferences group: one summary row with 3 short lines, "Email for comments and security alerts", "A summary email every week" and "Desktop alerts on", and an Edit link.
  - Data use, in the Privacy group: one summary row, "Analytics and advertising are off", and an Edit link.
  - Delete account: a "Delete account" button.

  Each row with an Edit link has an empty save status on the line of its link. Opens on: the first visit. The source shows the Edit rows, the hints, the theme and the delete row. The agent drew the other rows, the summary rows and the Logo row.
- `saving`: the Display name row shows the new value "Sam Rivera" and the word "Saving…" after the Edit link. Opens on: "Update" in a window, or a pick in the theme window. Drawn by the agent, because the source pictures show no such state.
- `saved`: the word "Saved" stands after the Edit link. Opens on: the end of the save. Drawn by the agent, because the source pictures show no such state.
- `failed`: the row shows the new value, the error "Error: Not saved." and a "Retry" link on the same line, so the row does not grow. A click on "Retry" starts the save again. Opens on: a refused save. Drawn by the agent, because the source pictures show no such state.
- `no-logo`: the Logo row shows an empty rounded square with a dashed line and an upload badge at its lower right. It has no x. The square is the button, with the name "Upload logo". Opens on: a workspace with no logo. Drawn by the agent. The empty square comes from the empty slot of `data/image-upload-modal`.
- `logo-removed`: the Logo row shows the empty square of `no-logo`. The status beside the square shows the word "Removed" and an "Undo" link, so the row does not grow. A click on "Undo" puts the logo back, and the row shows `saving`, then `saved`. Opens on: the end of the save after a click on the x. Drawn by the agent, because the source pictures show no such state.
- `logo-upload`: the image upload modal of `data/image-upload-modal` at its pick step, in a kit dialog. It has the title "Change logo", or "Upload logo" when the row has no logo, the line "PNG, JPG or WebP, up to 10 MB.", a drop zone with an upload icon, "Drop an image here" and "Choose file", and "Cancel". "Choose file" has the focus. A chosen or dropped image closes the modal, and the row shows the logo, then `saving` and `saved`. "Cancel", the x of the modal and Escape close it with no change. Up to 600 px wide, the modal is a sheet at the foot of the screen. Opens on: a click on the logo or on the empty square, or Enter or Space on it. This sketch copies only the pick step. The full flow, with the file checks, the crop, the upload and its error, is in `data/image-upload-modal`.
- `theme-editor`: a small window with the title "Theme", the line "Your pick applies and saves at once." and 3 cards, each a small picture with its name: "Light", "Match system" and "Dark". The chosen card has a ring with a gap. A click on a card applies it at once: the Theme row shows the new name and saves, with no Update. One "Done" button closes the window. Opens on: a click on Edit in the Theme row. The source shows a simple menu here. The owner asked for the cards of `settings/theme-switch-preview-cards`.
- `workspace-editor`: a small window with the title "Edit workspace URL", one field, the line "Use letters, numbers and dashes. Old links stop working after the change.", "Cancel" and "Update". "Update" closes the window, and the row shows `saving`. Opens on: a click on Edit in the Workspace URL row. Drawn by the agent.
- `notifications-editor`: a small window with the title "Edit notifications". It has 3 parts with a divider between them: the check boxes of Email notifications, the radio buttons of Summary email, and the Desktop alerts switch at the end of its label. "Cancel" closes it with no save. "Update" closes it, and the Notifications row shows `saving`. Opens on: a click on Edit in the Notifications row. Drawn by the agent.
- `privacy-editor`: the same kind of window with the title "Edit privacy" and 2 switches, Analytics and Advertising, each at the end of its label and help line. "Update" saves the Data use row. Opens on: a click on Edit in the Data use row. Drawn by the agent.
- `hint`: the note of the legal name hint is open under its info button: "Your legal name comes from your identity check. Support changes it." Escape or a click outside closes it. Opens on: a click on the info button. The source shows the info button. The agent wrote the note. The date of birth hint works the same way.
- `request-change`: a small window that names the fact, such as "Request a change to your legal name", one sentence, one field with the label "New legal name", "Cancel" and "Send request". The Date of birth row opens the same window with "date of birth" in its title and label. "Send request" closes the window and shows a toast. The page behind it does not change. Opens on: a click on "Request change" in the Legal name or the Date of birth row. The source shows no such window. The agent drew it.
- `delete-confirm`: a small window over the page asks "Delete this account?" and says that the person cannot undo it. It has "Cancel" first and "Delete account". The title has the focus, so no button opens with a focus ring. A click on "Delete account" closes the window and shows a toast. The delete has no effect on the page until the person confirms. Opens on: a click on "Delete account". The source shows no such window. The agent drew the confirm.
- `name-editor`: a small window with the title "Edit display name", one field, "Cancel" and "Update". The page behind it does not change. "Cancel" closes the window with no save. "Update" closes it and the row shows `saving`. Opens on: a click on Edit in the Display name row. The source shows a window with 2 fields. The agent cut it to one field to show the one-part value.
- `address-editor`: a small window with the title "Edit address". It has a select for the country, 2 lines of address, the city, and the region and the postal code side by side. It has "Cancel" and "Update". Opens on: a click on Edit in the Address row.
- `emails-editor`: a small window with the title "Emails" and one sentence. A list of addresses, one on each line with a divider between them, each with an options button at the end. The first address has the badge "Primary". Below the list, an "Add email" button. One "Done" button closes the window. The window has no Cancel and no Save, because each change in the list saves at once. The source has Cancel and Save here, and the agent chose this to keep the rule of no Save button. Opens on: a click on "Edit emails".
- `email-menu`: the same window with the menu of one address open under its options button. The menu has "Make primary" and "Remove". On the primary address, the menu has one disabled item that says why: "Remove (the primary address stays)". A click on an item saves at once and shows a toast. Opens on: a click on the options button. The source shows one item, "Edit security email". The agent chose the items.
- `email-add`: the same window. The "Add email" button gives place to a full-width field "New email address" and, below it on the right, "Cancel" and "Add email". "Done" hides while the field is open, so the window has one main button. A click on "Add email" saves at once and shows a toast. "Cancel" goes back to `emails-editor`. Opens on: a click on "Add email".
- `password-editor`: a small window with the title "Change password", 2 password fields, "Cancel" and "Update". "Update" closes the window and shows a toast. Opens on: a click on "Change" in the Password row. The source shows no password row. The agent drew it.

## Transitions

- `idle` to `saving`. Trigger: "Update" in a window, or a pick in the theme window. Moves: the word "Saving…" fades in (opacity 150 ms, ease-out). estimated.
- Each window with a switch. Trigger: a click on the switch. Moves: the thumb moves (transform 160 ms, the easing of the kit). estimated. The switch saves only with "Update".
- `saving` to `saved`. Trigger: a timer of 700 ms, a sample of the server. Moves: the word "Saved" fades in (opacity 150 ms, ease-out). estimated.
- `saving` to `failed`. Trigger: a refused save. Moves: the error and the "Retry" link fade in (opacity 150 ms, ease-out). estimated. The sketch has no real server, so the state opens from its address.
- `failed` to `saving`. Trigger: a click on "Retry". Moves: the same fade. estimated.
- `idle` to `logo-removed`. Trigger: a click on the x of the logo. Moves: the logo and the x go at once, and the empty square shows (0 ms, none). The word "Saving…" fades in. After the save, the word "Removed" fades in (opacity 150 ms, ease-out), and the "Undo" link shows. estimated.
- `logo-removed` to `idle`. Trigger: a click on "Undo". Moves: the logo and the x come back at once (0 ms, none), and the word "Saving…" fades in (opacity 150 ms, ease-out). estimated.
- `idle` or `no-logo` to `logo-upload`, and back. Trigger: a click on the logo or on the empty square, then "Cancel", the x of the modal or Escape. Moves: the modal shows and goes at once, as each window of this page (0 ms, none). estimated.
- `logo-upload`, in the drop zone. Trigger: a file dragged over the zone. Moves: the zone changes `border-color` and `background-color` (150 ms, cubic-bezier(0.4, 0, 0.2, 1)). estimated: copied from `data/image-upload-modal`.
- `idle` to each editor state, and back. Trigger: a click on Edit, on "Cancel", on "Done" or Escape. Moves: the small window shows and goes at once. 0 ms, none. estimated. The pictures show no motion.
- Each window with "Update" to `idle` with `saving` on its row. Trigger: a click on "Update". Moves: the window goes at once, the page shows the row, and the word "Saving…" fades in (opacity 150 ms, ease-out). estimated.
- `emails-editor` to `email-menu` and `email-add`. Trigger: a click on the options button, or on "Add email". Moves: the menu or the field shows at once. 0 ms, none. estimated.

The sketch does not draw the duration of the real save. A real product saves in about 200 ms to 1 s. A product that answers faster than 300 ms can show "Saved" with no "Saving…".

## Row with two actions

Use this rule when one row needs two actions on its value, such as a change and a remove. A row with one action keeps its one Edit link. Do not put two links side by side in a row.

- Image value: the image is the control, as the avatar of `profile/avatar-upload`. The image is one button that opens the image upload modal of `data/image-upload-modal`. A badge at its lower edge shows what a click does: an upload icon when the row has no image, a pencil when it has one. A round x at its upper right is the second action, and it removes the image. The row has no Edit link and no Upload or Remove link.
- Shape: the image keeps the shape that the product shows it in. A logo is a rounded square of 96 px with a corner of 12 px. A photo of a person is a circle.
- Sizes: the same as `profile/avatar-upload`. The button is 128 px with the image at its centre. The badge is 32 px. The x is a 24 px circle, and its target is 44 px. The button starts on the left edge of the value column, so the image lines up with the values of the other rows.
- Names: the button has the name "Change logo", or "Upload logo" when the row has no image. The x has the name "Remove logo". Both have the same words as a tooltip.
- Other values: give the row one Edit link that opens a small window with the actions, such as "Make primary" and "Remove" in the Emails window.
- Remove: the x acts at once, with no confirm window. The empty square shows, and the status shows "Saving…" and then "Removed" with an "Undo" link. A confirm window is for an act that a person cannot undo, such as the delete of the account. A person can undo the remove: "Undo" puts the image back, and a new upload replaces it. "Undo" stays until the person changes the row again or leaves the page, so the product keeps the removed file that long.
- No value: a row with no image shows the empty square with a dashed line and the upload badge. The x does not show, because it has nothing to remove.
- Keyboard: the Tab key goes to the image button, then to the x, then to a link in the status, such as "Retry" or "Undo". Enter or Space on the image button opens the modal.
- Focus: when the x or "Undo" leaves the row after its click, the focus goes to the image button, so the focus is never lost. When the modal closes, the focus goes back to the image button.
- Refused save: a refused remove or upload shows `failed` on the row, with "Retry", as each other row does.

## Hard cases

- Failed save: the control keeps the new value, and the row shows the error and "Retry". The row does not go back to the old value without a word, because the person would not know what the server holds.
- Many changes: each row has its own status, so 2 saves do not hide each other. A new change to the same row replaces its status.
- Inputs: the page shows no input, so a stray click never changes a setting. Each field, check box, radio button and switch is in a window, and "Update" saves the row. A summary row saves its whole group in one save. A half-written value never saves. The theme pick is the one exception: it applies at once, because the person sees the result.
- Slow network: "Saving…" stays on the line of the Edit link, and the link stays enabled.
- Fixed value: a value that only support changes, such as a legal name, has an info hint that says who changes it, and a "Request change" link. The link opens a short window. It does not change the value on the page.
- Secret: a password shows masked, and its "Change" link opens a window. The page never shows the value.
- Several parts or a list: a fact with more than one part, or with a list, opens in a small window. In the window, "Update" is the commit of the parts, not a Save button of the page. The list window saves each change at once.
- Delete: the destructive button of the account never acts alone. It opens a window with "Cancel" first, and the person confirms. The x on the logo is not such an act, because "Undo" puts the logo back, as "Row with two actions" says.
- Narrow screen: the label and its help line stand above the value. The status stays on the line of the Edit link. The theme cards share the width, and below 360 px they stand in one column.
- Row below the fold: after "Update", the page brings the saved row into view, so the person sees "Saving…".
- Screen reader: the status is a live region, so a person hears "Saving…", "Saved" or the error.

## Notes

- No Save button stands on the page. The status word next to the Edit link is the only sign that the change is safe, so keep it on every row that saves.
- Keep the status on the line of its Edit link, so that the rows do not move when it changes.
- Keep a read value with an Edit link for a fact with more than one part. A field of the page for each part would save a half-written name.
- The source pages also have parts that this sketch leaves out: a side list of sections, a company switcher, a search field, a profile picture, an account for refunds, a receipt matching switch and a form to opt in to text messages. Each is a part of one product. The agent made the page general, with no profile head, and drew the rows that the source does not show: the workspace address, the summary rows of check boxes, radio buttons and switches, the password and the request-change window.
- Every row shows its current value, or its current setting, and a way to change it. A value that a person cannot change shows a "Request change" link.
- The source screenshots show no saving, saved, failed, request-change, password or delete-confirm state. The agent drew them. Form `inline-word`: the status word on the line of the Edit link. Use it when the row is small. A toast for each save would stack on a page with many rows.
- Sample words are neutral. The pictures hold personal data, and no record or sketch file copies it.
- A summary row: write each setting of the group as a short line that a person reads at a glance, such as "A summary email every week". Do not list each setting as its own row with a bare "On" or "Off".
- In round 1 of the Logo row, the row had two links side by side, "Upload" and "Remove". The owner said "I don't like. Try with avatar - I think I had it". The row now uses the avatar control of `profile/avatar-upload` in a rounded square, and the logo opens the pick step of `data/image-upload-modal`.
