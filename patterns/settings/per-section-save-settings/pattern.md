# Per-section save settings

Captured: 2026-12-08, from 10 screenshots
Best for: a settings page of a product where a person keeps their own settings. The page shows only the current values as text, and each change saves for its row, with no Save button on the page. A toast names each saved change. The page has many kinds of value: one-part text, parts, a list, a theme, a web address, check boxes, a radio group, switches, a fixed value, a secret and a danger row.
Platforms: all
Row opens: in a small window over the page. The Edit link under a value opens the window of that one value. A group of check boxes, radio buttons and switches shows as one row that sums up its settings in short lines. Its Edit link opens one window that edits the whole group. An info hint next to a fixed value opens a short note. The Logo row shows the logo as a round picture with an Edit link below it, as each row shows its value and Edit. Edit opens the image upload modal. Remove is only in the modal.
Layer: region
Contains: read-row: kit text and link (needs state id `idle`); logo-picture: a round picture of the logo above the kit Edit link (needs state ids `idle`, `no-logo`, `logo-removed`); logo-window: the image upload modal of `data/image-upload-modal`, with its pick, edit and upload steps, in a kit dialog (needs state ids `logo-upload`, `logo-current`, `logo-remove`, `logo-edit`, `logo-uploading`, `logo-failed`); save-toast: the kit toast with the done and failed marks of `notices/toast` (needs state ids `saved`, `failed`, `logo-removed`); editor-window: kit dialog with kit fields, check boxes, radio buttons and switches (needs state ids `name-editor`, `address-editor`, `emails-editor`, `email-menu`, `email-add`, `password-editor`, `request-change`, `workspace-editor`, `notifications-editor`, `privacy-editor`); theme-window: `settings/theme-switch-preview-cards` in a kit dialog (needs state id `theme-editor`); delete-confirm: kit dialog
Patterns: data/image-upload-modal; notices/toast; settings/theme-switch-preview-cards
Related: `settings/fact-rows` has the same read rows with an Edit link, but its small window has a Save button, and it has no save status. `settings/settings` is the frame of this page. `settings/notification-settings` shows the word "Saved" before one switch. This pattern shows a toast for each save.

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
  - Logo: the logo in a round picture of 72 px, and an Edit link with a chevron under it, as the other rows show their value and Edit. The row has no hover glyph, no x and no file name. The picture has the name "Current logo".
  - Notifications, in the Preferences group: one summary row with 3 short lines, "Email for comments and security alerts", "A summary email every week" and "Desktop alerts on", and an Edit link.
  - Data use, in the Privacy group: one summary row, "Analytics and advertising are off", and an Edit link.
  - Delete account: a "Delete account" button.

  No row shows a save word. Opens on: the first visit. The source shows the Edit rows, the hints, the theme and the delete row. The agent drew the other rows, the summary rows and the Logo row.
- `saved`: the Display name row shows the new value "Sam Rivera". The kit toast at the foot of the screen, in the centre, has a done mark and the words "Display name updated.". The row shows no save word. The toast leaves after 4 s. Opens on: "Update" in a window. Each save names its change in the same way: "Address updated.", "Workspace URL updated.", "Notifications updated.", "Data use updated.", "Theme updated." and "Logo updated.". Drawn by the agent, because the source pictures show no such state.
- `failed`: the row keeps the new value "Sam Rivera" and shows no error word. An error toast has a failed mark, the words "Display name was not saved.", a "Retry" button and a close button. It has no time, so it stays until the person acts. "Retry" saves again: the error toast goes, and the toast "Display name updated." shows. The close button and Escape close the error toast. After "Retry", the close button or Escape, the focus goes to the Edit link of the row. Opens on: a refused save. Drawn by the agent, because the source pictures show no such state.
- `no-logo`: the Logo row shows an empty round picture with a dashed line, with the name "No logo", and the same Edit link. Edit opens `logo-upload`. Opens on: a workspace with no logo. Drawn by the agent.
- `logo-removed`: the Logo row shows the empty picture of `no-logo`, and the toast "Logo removed." shows. The row has no Undo and no save word. Opens on: Save in `logo-remove`. Drawn by the agent, because the source pictures show no such state.
- `logo-upload`: the image upload modal of `data/image-upload-modal` at its pick step, for a workspace with no logo. It has the title "Upload logo", the help line "Use an image of at least 256 × 256 pixels." and the drop zone of the modal: one button with "Drag and drop here or click to upload" and "PNG, JPG or WebP, up to 10 MB". The foot has "Cancel" and a disabled "Save". The drop zone has the focus. A wrong type or a file over 10 MB shows its error under the zone. A good image goes to `logo-edit`. "Cancel", Escape and a click outside close the modal with no change. Opens on: Edit in `no-logo`, or "Replace image" with no logo.
- `logo-current`: the pick step for a workspace with a logo, as the owner's reference window of round 5. The title is "Edit logo", with the same help line. One line shows the current logo in a small circle, its name "harbor-logo.png" and a "Remove" button at the end. The label "Upload new logo" stands above the drop zone. "Save" is disabled until there is a change. Opens on: Edit in `idle`, or "Replace image" with a logo.
- `logo-remove`: the line shows an empty dashed circle and "No logo", and "Save" is in use and has the focus. The row keeps its logo until "Save". "Cancel", Escape and a click outside keep the logo. A good image cancels the remove. Opens on: "Remove".
- `logo-edit`: the edit step of the modal, with the title "Edit logo" and the help line "Scroll to resize the image. Drag to move it.". The logo fills a 4:3 stage under a dim area and a crop square with a grid of thirds. A drag moves the image. The wheel, two fingers, and the + and - keys zoom it. The arrow keys move it. The step has no slider. The foot has the link "Replace image" at the left, then "Cancel" and "Save". The crop area has the focus. Opens on: a good image from `logo-upload` or `logo-current`.
- `logo-uploading`: the modal stays open, and the crop is fixed. A circular ring of 96 px with the percent in its middle sits over the image, and "Uploading harbor-logo.png" takes the place of the help line. The ring fills with no stop. The foot has "Cancel" and a disabled "Save". At 100%, the modal closes, the row shows the new crop of the logo, and the toast "Logo updated." shows. "Cancel" and Escape stop the upload and go back to `logo-edit` with the crop kept. Opens on: "Save".
- `logo-failed`: the modal with the crop and the error "Error: The upload failed. Check the connection, then try again." in the place of the help line. The foot has "Cancel" and "Try again". "Try again" sends the same crop. Opens on: a failed upload. The sketch uploads nothing, so the state opens from its address.

  Up to 600 px wide, the modal is the kit sheet at the foot of the screen. The modal uses only the kit dialog look. The full rules of the modal are in `data/image-upload-modal`.
- `theme-editor`: a small window with the title "Theme", the line "Your pick applies and saves at once." and 3 cards, each a small picture with its name: "Light", "Match system" and "Dark". The chosen card has a ring with a gap. A click on a card applies it at once: the Theme row shows the new name and saves, with no Update. The toast "Theme updated." shows in the window, so the backdrop does not hide it. One "Done" button closes the window. Opens on: a click on Edit in the Theme row. The source shows a simple menu here. The owner asked for the cards of `settings/theme-switch-preview-cards`.
- `workspace-editor`: a small window with the title "Edit workspace URL", one field, the line "Use letters, numbers and dashes. Old links stop working after the change.", "Cancel" and "Update". "Update" closes the window, and the toast "Workspace URL updated." shows. Opens on: a click on Edit in the Workspace URL row. Drawn by the agent.
- `notifications-editor`: a small window with the title "Edit notifications". It has 3 parts with a divider between them: the check boxes of Email notifications, the radio buttons of Summary email, and the Desktop alerts switch at the end of its label. "Cancel" closes it with no save. "Update" closes it, and the toast "Notifications updated." shows. Opens on: a click on Edit in the Notifications row. Drawn by the agent.
- `privacy-editor`: the same kind of window with the title "Edit privacy" and 2 switches, Analytics and Advertising, each at the end of its label and help line. "Update" saves the Data use row, and the toast "Data use updated." shows. Opens on: a click on Edit in the Data use row. Drawn by the agent.
- `hint`: the note of the legal name hint is open under its info button: "Your legal name comes from your identity check. Support changes it." Escape or a click outside closes it. Opens on: a click on the info button. The source shows the info button. The agent wrote the note. The date of birth hint works the same way.
- `request-change`: a small window that names the fact, such as "Request a change to your legal name", one sentence, one field with the label "New legal name", "Cancel" and "Send request". The Date of birth row opens the same window with "date of birth" in its title and label. "Send request" closes the window and shows the toast "Request sent.". The page behind it does not change. Opens on: a click on "Request change" in the Legal name or the Date of birth row. The source shows no such window. The agent drew it.
- `delete-confirm`: a small window over the page asks "Delete this account?" and says that the person cannot undo it. It has "Cancel" first and "Delete account". The title has the focus, so no button opens with a focus ring. A click on "Delete account" closes the window and shows the toast "Account deleted.". The delete has no effect on the page until the person confirms. Opens on: a click on "Delete account". The source shows no such window. The agent drew the confirm.
- `name-editor`: a small window with the title "Edit display name", one field, "Cancel" and "Update". The page behind it does not change. "Cancel" closes the window with no save. "Update" closes it, and the toast "Display name updated." shows, as in `saved`. Opens on: a click on Edit in the Display name row. The source shows a window with 2 fields. The agent cut it to one field to show the one-part value.
- `address-editor`: a small window with the title "Edit address". It has a select for the country, 2 lines of address, the city, and the region and the postal code side by side. It has "Cancel" and "Update". Opens on: a click on Edit in the Address row.
- `emails-editor`: a small window with the title "Emails" and one sentence. A list of addresses, one on each line with a divider between them, each with an options button at the end. The first address has the badge "Primary". Below the list, an "Add email" button. One "Done" button closes the window. The window has no Cancel and no Save, because each change in the list saves at once. The source has Cancel and Save here, and the agent chose this to keep the rule of no Save button. Opens on: a click on "Edit emails".
- `email-menu`: the same window with the menu of one address open under its options button. The menu has "Make primary" and "Remove". On the primary address, the menu has one disabled item that says why: "Remove (the primary address stays)". A click on an item saves at once and shows the toast "Primary email changed." or "Email removed.". Opens on: a click on the options button. The source shows one item, "Edit security email". The agent chose the items.
- `email-add`: the same window. The "Add email" button gives place to a full-width field "New email address" and, below it on the right, "Cancel" and "Add email". "Done" hides while the field is open, so the window has one main button. A click on "Add email" saves at once and shows the toast "Email added.". "Cancel" goes back to `emails-editor`. Opens on: a click on "Add email".
- `password-editor`: a small window with the title "Change password", 2 password fields, "Cancel" and "Update". "Update" closes the window and shows the toast "Password changed.". Opens on: a click on "Change" in the Password row. The source shows no password row. The agent drew it.

## Transitions

- Each window with a switch. Trigger: a click on the switch. Moves: the thumb moves (transform 160 ms, the easing of the kit). estimated. The switch saves only with "Update".
- Each window with "Update" to `saved`. Trigger: a click on "Update". Moves: the window goes at once, the page brings the row into view, and the kit toast shows at once (0 ms, none). estimated. The kit toast has no motion.
- `idle` to `failed`. Trigger: a refused save. Moves: the error toast shows at once (0 ms, none). estimated. The sketch has no real server, so the state opens from its address.
- `failed` to `saved`. Trigger: a click on "Retry". Moves: the error toast goes, and the done toast shows at once (0 ms, none). estimated.
- `saved` to `idle`. Trigger: the end of the 4 s of the toast, or Escape. Moves: the toast goes at once (0 ms, none). estimated. The time starts again when the pointer leaves the toast.
- `logo-current` to `logo-remove`, and `logo-remove` to `logo-removed`. Trigger: "Remove", then "Save". Moves: the line changes at once. Then the modal goes, the empty picture shows, and the toast shows (0 ms, none). estimated.
- `no-logo` to `logo-upload`, and `idle` to `logo-current`, and back. Trigger: Edit in the Logo row, then "Cancel" or Escape. Moves: the modal shows and goes at once, as each window of this page (0 ms, none). estimated.
- `logo-upload` or `logo-current` to `logo-edit`, and back. Trigger: a good image, or "Replace image". Moves: the contents of the modal change at once (0 ms, none). estimated.
- `logo-edit` to `logo-uploading`. Trigger: "Save". Moves: the ring shows at once. Then its `stroke-dashoffset` moves in 300 ms, linear, at each progress step of 300 ms. With reduced motion, the ring shows each value with no motion. estimated: copied from `data/image-upload-modal`.
- `logo-uploading` to `logo-edit`, and `logo-failed` to `logo-uploading`. Trigger: "Cancel" or Escape, or "Try again". Moves: the contents of the modal change at once (0 ms, none). estimated.
- `logo-uploading` to `idle`. Trigger: the end of the upload. Moves: the modal goes, and the toast "Logo updated." shows at once (0 ms, none). estimated.
- `logo-upload`, in the drop zone. Trigger: a file dragged over the zone. Moves: the zone changes `border-color` and `background-color` (150 ms, cubic-bezier(0.4, 0, 0.2, 1)). estimated: copied from `data/image-upload-modal`.
- `idle` to each editor state, and back. Trigger: a click on Edit, on "Cancel", on "Done" or Escape. Moves: the small window shows and goes at once. 0 ms, none. estimated. The pictures show no motion.
- `emails-editor` to `email-menu` and `email-add`. Trigger: a click on the options button, or on "Add email". Moves: the menu or the field shows at once. 0 ms, none. estimated.

The sketch saves at once and does not draw the duration of the real save. A real product saves in about 200 ms to 1 s. When a save takes longer than 400 ms, show the loading toast of `notices/toast`, and let that one toast turn into its result.

## Image value

Use this rule for a row whose value is an image, such as a logo. The row shows the image and one Edit link, as each other row shows its value and Edit.

- Image value: the row shows the image as a picture, with the kit Edit link and its chevron below it. The picture is not a button. It has no hover glyph and no x. Edit opens the image upload modal of `data/image-upload-modal`.
- Shape: the image keeps the shape that the product shows it in. The owner's reference of round 5 shows the logo as a circle of 72 px. A cover is a wide rectangle.
- Names: the picture has the name "Current logo", or "No logo" when the row has no image. The Edit link has the name "Edit", as on each other row.
- Remove: Remove is only in the modal, next to the current image. It marks the image, and the image goes at "Save". The empty picture shows, and the toast "Logo removed." shows. "Cancel" keeps the image, so one stray tap loses nothing.
- Other values: give the row one Edit link that opens a small window with the actions, such as "Make primary" and "Remove" in the Emails window.
- No value: a row with no image shows the empty picture with a dashed line and the same Edit link.
- Keyboard: the Tab key goes past the picture to the Edit link. Enter or Space on the Edit link opens the modal. In the modal, the drop zone or the crop area has the focus, and + and - zoom the image.
- Focus: when the modal closes, the focus goes back to the Edit link, also after Save or Remove.
- Refused save: a refused remove or upload shows the error toast with "Retry", as each other row does.

## Hard cases

- Failed save: the row keeps the new value, and the error toast says what failed, with "Retry". The row does not go back to the old value without a word, because the person would not know what the server holds.
- Many changes: the kit toast shows one toast at a time, so a new save replaces the toast before it, also an error toast. The sketch does not stack toasts. A product that saves many rows in a row can use the stack of `notices/toast`.
- Inputs: the page shows no input, so a stray click never changes a setting. Each field, check box, radio button and switch is in a window, and "Update" saves the row. A summary row saves its whole group in one save. A half-written value never saves. The theme pick is the one exception: it applies at once, because the person sees the result.
- Slow network: the loading toast of `notices/toast` shows, and turns into its result. The Edit link stays enabled.
- Fixed value: a value that only support changes, such as a legal name, has an info hint that says who changes it, and a "Request change" link. The link opens a short window. It does not change the value on the page.
- Secret: a password shows masked, and its "Change" link opens a window. The page never shows the value.
- Several parts or a list: a fact with more than one part, or with a list, opens in a small window. In the window, "Update" is the commit of the parts, not a Save button of the page. The list window saves each change at once.
- Delete: the destructive button of the account never acts alone. It opens a window with "Cancel" first, and the person confirms.
- Narrow screen: the label and its help line stand above the value. The toast is as wide as its words, and at most as wide as the screen less 16 px on each side. The theme cards share the width, and below 360 px they stand in one column.
- Row below the fold: after "Update", the page brings the saved row into view, so the person sees the new value with the toast.
- Toast over a window: a change in an open window, such as a theme pick or a new email, shows its toast in that window, so the backdrop does not cover it.
- End of the page: the page keeps 96 px of room under its last row, so at the end of the scroll a toast does not cover the Delete account button.
- Touch screen: in the edit step of the modal, two fingers zoom the image, and the page does not zoom.
- Upload: during an upload, Escape and a click outside do not close the modal. They stop the upload and go back to the edit step, so one stray key loses no crop. A state opened by its address gives the focus to the dialog box, so no button shows a focus ring in a review picture.
- Screen reader: the done toast is a polite status, and the error toast is an alert, as `notices/toast` says. Escape closes the toast.

## Notes

- No Save button stands on the page. The toast is the only sign that the change is safe, so show it for every save. The toast names the change, so the person knows which row saved.
- Keep a read value with an Edit link for a fact with more than one part. A field of the page for each part would save a half-written name.
- The source pages also have parts that this sketch leaves out: a side list of sections, a company switcher, a search field, a profile picture, an account for refunds, a receipt matching switch and a form to opt in to text messages. Each is a part of one product. The agent made the page general, with no profile head, and drew the rows that the source does not show: the workspace address, the summary rows of check boxes, radio buttons and switches, the password and the request-change window.
- Every row shows its current value, or its current setting, and a way to change it. A value that a person cannot change shows a "Request change" link.
- The source screenshots show no saved, failed, request-change, password or delete-confirm state. The agent drew them. Form `toast`: the kit toast names each change.
- Sample words are neutral. The pictures hold personal data, and no record or sketch file copies it.
- A summary row: write each setting of the group as a short line that a person reads at a glance, such as "A summary email every week". Do not list each setting as its own row with a bare "On" or "Off".
- In round 1 of the Logo row, the row had two links side by side, "Upload" and "Remove". The owner said "I don't like. Try with avatar - I think I had it". The row then used the avatar control of `data/image-upload-modal#avatar-upload`. Round 5 replaced it with the picture and the Edit link.
- In round 4, the owner said: "Make image edit in the same modal. Image upload with cool progress circular. I want to edit and zoom". So the Logo row opens the whole modal of `data/image-upload-modal`, and the page has no window of its own for the logo. In round 5, the owner gave two reference pictures: a round logo with "Edit >" below it, and an "Edit profile picture" window with the current image, Remove, the drop zone, and Cancel with a disabled Save. So the row shows the logo and an Edit link, and Edit opens the pick step with the current logo.
- In round 3, the owner said about the Logo row: "show upload glyph on hover. no need for Undo. also no need to say Saved/Removed". About the settings, the owner said: "use notifications when something is changed on the settings (the same for in section settings)". So Remove has no Undo, and each save shows a toast in place of a save word on the row. Round 5 removed the hover glyph with the avatar control.
- The toast words name the change with no "(sample)", because the owner's brief gives the words, such as "Logo removed.". The kit toast stands at the foot of the screen in the centre, as in the owner's reference. The done and failed marks come from `notices/toast`.

## Variations

### `fields-in-row` — Fields edited in the row
File: sketch-fields-in-row.html

Best for: a settings page of a workspace with a small number of values, where a person changes a value in its row. The page has no small window and no Save button. Each change saves by itself, and a toast names it.

Row opens: no rows. A field in the row edits the value in place.

Related: `settings/per-section-save-settings` in its base states shows each value as text, and the Edit link opens a small window. `settings/settings` is the frame with the list of pages, which this variation does not draw.

#### States

The source shows the state `fields-in-row-default`. The agent drew each other state.

- `fields-in-row-default`: one column, 720 px wide at most, with no list of pages at the side. The quiet button "Settings" with an arrow to the left is at the top. Below it are the title "General" and the grey line "Set up the basics of your workspace.". The page has 3 sections. Each section has a small bold heading and one soft surface, with no frame and no line between its rows. A row has a bold name and one grey line at the left, and its control at the right, 320 px wide at most. The section "Workspace" has 3 rows: "Workspace icon" with a square with the first letter of the name and the button "Upload", "Workspace name" with a field, and "Workspace URL" with a field that has a fixed grey start. The section "Company context" has an expand button at the right of its heading, one grey paragraph, a large text field with a long example, and below it one grey paragraph and the count "0/2,000". The section "Danger zone" has the row "Delete workspace" with a button of the same name. Opens on: "General" in the list of settings.
- `fields-in-row-saved`: the name field has "Acme Studio", and the letter of the icon and the line of the row "Delete workspace" follow the name. The toast "Workspace name updated." is at the foot of the screen, in the centre. The source does not show this state. Opens on: a change to the name, when the focus leaves the field.
- `fields-in-row-empty`: a new workspace. The name field shows the example "Workspace name", the address field shows "your-workspace", and the square of the icon shows a dash. The row "Delete workspace" says "this workspace". The source does not show this state. Opens on: a workspace with no name.
- `fields-in-row-loading`: grey bars are in the place of each control of the section "Workspace" and of the text field. The headings, the names of the rows and the grey lines show. The expand button is not there. The source does not show this state. Opens on: the page, while the values load.
- `fields-in-row-error`: the address field keeps "acme-design" and has a thick frame. The bold line "Error: That address is taken. Choose another one. What you typed is kept." is below the field, as wide as the field. The source does not show this state. Opens on: a change that the server refuses.
- `fields-in-row-slow-network`: one line with a spinner is below the title: "Saving. The connection is slow. Your change is kept.". The name field keeps the new value "Acme Studio". The source does not show this state. Opens on: a save that takes longer than usual.
- `fields-in-row-long-text`: a long name stays in its field on one line. A long address stays in its field after the fixed start. The text field holds 2 long paragraphs and scrolls, and the count is "373/2,000". The row "Delete workspace" says "this workspace" in the place of a long name. The source does not show this state. Opens on: long values.
- `fields-in-row-narrow`: each row is one column: the name and the grey line, then the control as wide as the surface. The button "Upload" takes the space next to the square. The text field is higher. In a wide window, the sketch draws this state in a frame with the width of a phone. The source does not show this state. Opens on: a page that is narrower than 560 px.
- `fields-in-row-hover`: the look that a pointer gives to a control, drawn on each control at one time. Each button has a fill, and each field has a soft ring. The source does not show this state. Opens on: a pointer over a control.
- `fields-in-row-focus`: the outline that the Tab key gives to a control, drawn on each control at one time. The source does not show this state. Opens on: the Tab key.
- `fields-in-row-pressed`: the look of a button while a press is down, drawn on each button at one time. Each button is 1 px lower and has a darker fill. The source does not show this state. Opens on: a press on a button.

#### Transitions

The source has no recording. Each value is estimated.

- `fields-in-row-default` to `fields-in-row-saved`. Trigger: the focus leaves a field with a changed value. Moves: the toast fades in with the kit motion `open` (opacity). 120 ms, cubic-bezier(0.23, 1, 0.32, 1). estimated. The letter of the icon changes at once with each character.
- `fields-in-row-saved` to `fields-in-row-default`. Trigger: the end of the 4 s of the toast. Moves: the toast fades out with the kit motion `close` (opacity). 100 ms, cubic-bezier(0.4, 0, 1, 1). estimated.
- Each other change shows at once. 0 ms, none. estimated.
- With reduced motion, the toast shows and goes at once.

#### Hard Cases

- No Save button: a text field saves when the focus leaves it, and only when its value changed. The toast names the field, so the person knows which change was saved.
- A refused value: the field keeps what the person typed, and the error line below it says what to do.
- A slow save: one line below the title says that the change is kept. Each field stays in use.
- The address: the fixed start of the address is grey and takes no change. The grey line of the row warns that a new address breaks saved links.
- The text field: the count shows the characters in use and the limit, and the field takes no character after the limit.
- The delete row: the button asks before the workspace goes. The base state `delete-confirm` has that question.
- A long name: the line of the row "Delete workspace" says "this workspace".
- Narrow screen: the control goes below its name and takes the width of the surface.
- Keyboard: the Tab key goes down the page, control by control. Each field with no visible label has a name for a screen reader.
- Sample words replace the names that only the source has: "[app]/" for the fixed start of the address.
- "Settings", "Upload", the expand button and "Delete workspace" show a toast in the sketch. "Upload" opens `data/image-upload-modal`.
- The parts that this variation shares with the settings records of the library: the column of 720 px, the title of 24 px, the section heading of 15 px, text of 14 px and controls of 44 px.
- The source has a list of pages at the left side and a search field. The owner asked for no sidebar, so this variation has the back button "Settings".
