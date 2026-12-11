# Per-section save settings

Captured: 2026-12-08, from 10 screenshots
Best for: a settings page of a product where a person keeps their own settings. The page shows only the current values as text, and each change saves for its row, with no Save button on the page. The page has many kinds of value: one-part text, parts, a list, a theme, a web address, check boxes, a radio group, switches, a fixed value, a secret, a file with two actions and a danger row.
Row opens: in a small window over the page. The Edit link under a value opens the window of that one value. A group of check boxes, radio buttons and switches shows as one row that sums up its settings in short lines. Its Edit link opens one window that edits the whole group. An info hint next to a fixed value opens a short note. In the Logo row, Upload opens the file picker of the system, and Remove acts at once with no window.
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
  - Logo: the file name "harbor-logo.png" and two actions side by side, "Upload" with a chevron and then "Remove". "Row with two actions" gives the rule.
  - Notifications, in the Preferences group: one summary row with 3 short lines, "Email for comments and security alerts", "A summary email every week" and "Desktop alerts on", and an Edit link.
  - Data use, in the Privacy group: one summary row, "Analytics and advertising are off", and an Edit link.
  - Delete account: a "Delete account" button.

  Each row with an Edit link has an empty save status on the line of its link. Opens on: the first visit. The source shows the Edit rows, the hints, the theme and the delete row. The agent drew the other rows, the summary rows and the Logo row.
- `saving`: the Display name row shows the new value "Sam Rivera" and the word "Saving…" after the Edit link. Opens on: "Update" in a window, or a pick in the theme window. Drawn by the agent, because the source pictures show no such state.
- `saved`: the word "Saved" stands after the Edit link. Opens on: the end of the save. Drawn by the agent, because the source pictures show no such state.
- `failed`: the row shows the new value, the error "Error: Not saved." and a "Retry" link on the same line, so the row does not grow. A click on "Retry" starts the save again. Opens on: a refused save. Drawn by the agent, because the source pictures show no such state.
- `logo-removed`: the Logo row shows the value "No logo" and one action, "Upload". The status shows the word "Removed" and an "Undo" link on the line of the action, so the row does not grow. A click on "Undo" puts the logo back, and the row shows `saving`, then `saved`. Opens on: the end of the save after a click on "Remove". Drawn by the agent, because the source pictures show no such state.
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
- `idle` to `logo-removed`. Trigger: a click on "Remove" in the Logo row. Moves: the value changes to "No logo" and the "Remove" link goes at once (0 ms, none), and the word "Saving…" fades in. After the save, the word "Removed" fades in (opacity 150 ms, ease-out), and the "Undo" link shows. estimated.
- `logo-removed` to `idle`. Trigger: a click on "Undo". Moves: the file name and the "Remove" link come back at once (0 ms, none), and the word "Saving…" fades in (opacity 150 ms, ease-out). estimated.
- `idle` to each editor state, and back. Trigger: a click on Edit, on "Cancel", on "Done" or Escape. Moves: the small window shows and goes at once. 0 ms, none. estimated. The pictures show no motion.
- Each window with "Update" to `idle` with `saving` on its row. Trigger: a click on "Update". Moves: the window goes at once, the page shows the row, and the word "Saving…" fades in (opacity 150 ms, ease-out). estimated.
- `emails-editor` to `email-menu` and `email-add`. Trigger: a click on the options button, or on "Add email". Moves: the menu or the field shows at once. 0 ms, none. estimated.

The sketch does not draw the duration of the real save. A real product saves in about 200 ms to 1 s. A product that answers faster than 300 ms can show "Saved" with no "Saving…".

## Row with two actions

Use this rule when one row needs two actions on its value, such as "Upload" and "Remove" for a logo. A row with one action stays as it is.

- Markup: put the two actions in one wrapper, `<span class="as_actions" role="group" aria-label="Logo">`, in the place of the one Edit link. The status stays after the wrapper, on the same line. The label of the group is the label of the row, so a screen reader says "Logo, Upload" and "Logo, Remove".
- Order: the main action stands first. The main action is the one that sets or changes the value, such as "Upload". The action that takes the value away, such as "Remove", stands second. The two actions have the same look, and the order alone shows which one is the main action.
- Chevron: an action that opens a window has a chevron, as "Upload" does for the file picker. An action that acts at once has none.
- Gap: 24 px between the two actions, and 12 px before the status, as in a row with one action. The gap between the actions is wider, so the pair does not read as one link, and a finger does not hit the wrong one. Each action is at least 24 px high.
- Small screen: the two actions stay side by side while the line holds them. When the line is too narrow, the status goes below the actions first. Only then the second action goes below the main action, with 8 px between the lines, and both start at the left edge. No action shortens to an icon.
- Keyboard: the Tab key goes to the main action, then to the second action, then to a link in the status, such as "Retry" or "Undo". This is the order that a person reads. Enter or Space starts an action. The arrow keys do nothing, because the pair is not a toolbar.
- Remove: it acts at once, with no confirm window. The value changes to "No logo", the status shows "Saving…" and then "Removed" with an "Undo" link. A confirm window is for an act that a person cannot undo, such as the delete of the account. A person can undo the remove: "Undo" puts the file back, and a new upload replaces it. "Undo" stays until the person changes the row again or leaves the page, so the product keeps the removed file that long.
- No value: a row with no logo shows only the main action. "Remove" does not show, because it has nothing to remove. A disabled link would need a line of text for its reason.
- Focus: when "Remove" or "Undo" leaves the row after its click, the focus goes to the main action, so the focus is never lost.
- Refused save: a refused remove or upload shows `failed` on the row, with "Retry", as each other row does.
- More than two actions: do not add a third link. Give the row one Edit link that opens a small window with the actions.

## Hard cases

- Failed save: the control keeps the new value, and the row shows the error and "Retry". The row does not go back to the old value without a word, because the person would not know what the server holds.
- Many changes: each row has its own status, so 2 saves do not hide each other. A new change to the same row replaces its status.
- Inputs: the page shows no input, so a stray click never changes a setting. Each field, check box, radio button and switch is in a window, and "Update" saves the row. A summary row saves its whole group in one save. A half-written value never saves. The theme pick is the one exception: it applies at once, because the person sees the result.
- Slow network: "Saving…" stays on the line of the Edit link, and the link stays enabled.
- Fixed value: a value that only support changes, such as a legal name, has an info hint that says who changes it, and a "Request change" link. The link opens a short window. It does not change the value on the page.
- Secret: a password shows masked, and its "Change" link opens a window. The page never shows the value.
- Several parts or a list: a fact with more than one part, or with a list, opens in a small window. In the window, "Update" is the commit of the parts, not a Save button of the page. The list window saves each change at once.
- Delete: the destructive button of the account never acts alone. It opens a window with "Cancel" first, and the person confirms. "Remove" in the Logo row is not such an act, because "Undo" puts the logo back, as "Row with two actions" says.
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
