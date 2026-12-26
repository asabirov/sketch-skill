# Message box

Captured: 2026-11-29, from public pictures
Best for: a person writes a message or a reply in a chat, comment thread, or support conversation.
Platforms: all
Row opens: no rows. The attach menu changes the draft.
Patterns: none
Related: `communication/messenger#conversation-pane` covers reading a conversation. This pattern covers writing a message or a reply.

## States

Each state is drawn for general use. The pictures do not establish every state or control arrangement below.
The attachment tiles follow an approved reference photo. The photo gives the layout. It gives no sizes or motion values.

- `empty`: the box shows “Write a reply…” with Attach and disabled Send. No visible text gives the reason. Send names the hidden text “Add text or a file” in `aria-describedby`. Opens on: a new draft.
- `typed`: the box holds a short draft with enabled Send. Opens on: typing text.
- `multiline`: the field grows above the controls. Opens on: wrapped text or a newline.
- `max-height`: the field stops growing and scrolls inside the box. Opens on: a long draft. Drawn. The pictures show no such state.
- `attach-menu`: a menu offers files and images. Opens on: the “+” button. Its accessible name is “Attach”. Drawn. The pictures show no such state.
- `file-attached`: a file tile sits above the draft. The tile shows a file icon and the name. Opens on: selecting or dropping a file.
- `image-attached`: a square image tile sits above the draft. The tile shows a real photo, cropped to the square. Opens on: selecting, pasting, or dropping an image.
- `mixed-attached`: an image tile and a file tile sit side by side above the draft. Opens on: adding an image and a file.
- `long-name`: a file tile shows a long name shortened to its end, such as “...13508.pdf”. Opens on: adding a file with a name of more than 12 characters.
- `paste-attached`: a text tile with the name “Pasted text” sits above the draft. Opens on: a long paste. Drawn. The pictures show no such state.
- `uploading`: a file tile keeps its size and shows the percent, a bar and the short name. An image tile shows the percent and a bar over its photo. Send is disabled, and the text “Waiting for 2 uploads” is beside Send. The remove button cancels the upload. Opens on: selecting, dropping or pasting a file, or Retry. Drawn. The pictures show no such state.
- `upload-failed`: the failed file grows to a two-line row: a warning mark, the full name, and “Error: Connection lost.”. The row has Retry and a remove button for that file only. The done tiles stay small. Send is enabled, and the text “Failed files are not sent” is beside Send. Opens on: an upload that stops. Drawn. The pictures show no such state.
- `file-refused`: each refused file is a two-line row with its reason, such as “Error: Larger than 25 MB.” or “Error: DWG files are not accepted.”. The row has a remove button and no Retry, because Retry cannot change the type or the size. Opens on: selecting, dropping or pasting a file of a refused type or of more than 25 MB. Drawn. The pictures show no such state.
- `drag-over`: a dashed drop target covers the box. Opens on: dragging files over the box. Drawn. The pictures show no such state.
- `sending`: the draft and tiles remain visible with disabled controls and “Sending…”. Opens on: Send or Retry. Drawn. The pictures show no such state.
- `dictating`: optional dictation shows sample status and Stop. Opens on: Dictate, when the product includes dictation. Drawn. The pictures show no such state.
- `send-error`: the box keeps the draft and tiles, with an error and Retry. Opens on: a failed send. Drawn. The pictures show no such state.
- `narrow`: the page is at most 390 px wide, including on a wide screen. Opens on: a narrow screen or `#narrow`. On a wide screen, typing in `#narrow` goes to `typed` at the full page width.
- `sent`: the box clears and accepts another draft. Opens on: successful delivery. Drawn. The pictures show no such state.

## Transitions

All durations, delays, and easing values are unmeasured. The pictures do not establish animation values.
`transitions.json` holds the upload transitions, each estimated at 0 ms. The older transitions have no record, because no animation values were measured. This does not prove that a product has no animations.
The sketch uses immediate changes, estimated at 0 ms, with no delay or easing. No value is a design-system token.

- `empty` to `typed`: typing replaces the hint and enables Send.
- `typed` to `multiline` to `max-height`: typing, Enter, or Shift+Enter grows the field, then scrolls its content.
- An editing state to `empty`: deleting all text and tiles disables Send.
- An editing state to `attach-menu`: the “+” button opens a menu beside the button.
- `attach-menu` to the previous editing state: Escape, Tab, an outside click, or file-picker cancellation closes the menu and returns focus.
- `attach-menu` to `uploading`: file selection adds an uploading tile for each file and keeps the draft.
- `attach-menu` to `file-refused`: a file of a refused type or of more than 25 MB adds a failed row with its reason. The other files upload.
- `uploading` to an attachment state: when the last upload ends, each tile shows its icon or photo again. An image and a file together open `mixed-attached`. A failed file that stays opens `upload-failed` or `file-refused`.
- `upload-failed` to `uploading`: Retry on a row starts the upload of that file only. The row becomes a small tile again. Focus moves to the remove button of that tile.
- An editing state to `paste-attached`: a paste of 1,000 or more characters adds a text tile and keeps the draft.
- An editing state to `drag-over`: dragging files over the box reveals the drop target.
- `drag-over` to `uploading`: dropping files adds uploading tiles and keeps the draft.
- `drag-over` to an editing state: leaving the box, pressing Escape, or selecting Cancel removes the drop target.
- An attachment state to an editing state: Remove deletes one tile or row and keeps the draft and the other tiles. On an uploading tile, it cancels the upload. Focus moves to the field.
- An editing state to `sending`: Send, Cmd+Enter, or Ctrl+Enter starts delivery and disables the controls.
- `sending` to `sent`: successful delivery clears the draft and tiles, then restores editing.
- `sending` to `send-error`: failed delivery keeps the draft and tiles, then enables Retry.
- `send-error` to `sending`: Retry starts delivery of the retained draft and tiles.
- An editing state to `dictating`: optional Dictate starts a local speech preview.
- `dictating` to an editing state: Stop adds sample text to the draft. The person can edit it before sending.

## Hard cases

- Empty draft: Send stays disabled until text or a done tile exists. Spaces alone do not enable Send. A failed file alone does not enable Send.
- Long draft: the field grows from 80 px to 240 px, then scrolls. These limits are unmeasured sketch choices.
- Long paste: 1,000 characters is an unmeasured sketch threshold. The sketch keeps a tile name, without retaining the pasted text.
- Attachment tiles: the tiles sit above the text, inside the outline. The controls stay below the text. An image tile is a 56 px square. A file tile and a text tile are 88 px wide and 56 px high. These sizes are unmeasured sketch choices.
- Attachment names: a name of more than 12 characters shows “...” and its last 9 characters. The tile title shows the full name on hover. A label that is still wider than its tile loses characters at its start and shows “…”, so the end of the name and the extension stay. A hidden text gives the full name to assistive technology.
- Image tile: the tile shows a real photo, cropped to the square, with no icon. This is the one place where a sketch shows a photo. The owner accepted this exception to the one-ink rule in round `rev_32efe038a783`.
- Image tile photo: the sketch shows the same sample photo for each image. It reads no image data from the selected file. The photo is a JPEG of 112 by 112 px, embedded in the sketch, so the sketch loads nothing from the network.
- Photo license: the photo is “Living room (Unsplash).jpg” by Jarosław Ceborski, from Wikimedia Commons. Its license is CC0 1.0, a public domain dedication.
- Remove: each tile has a round remove button at its top-right corner. The button is 24 px and its target is 44 px. The tiles are 20 px apart, so the targets do not cover the next tile. Keyboard focus shows a dashed outline. Remove deletes one tile.
- Many attachments: the tiles wrap to more rows.
- Upload progress: the sketch adds 20% each 700 ms, so a sample upload ends after 3.5 seconds. These values are not animation values. The address `#uploading` shows a still frame at 70% and 40%. A file from the menu, a drop, a paste or Retry runs a sample upload.
- Send during an upload: Send, Cmd+Enter and Ctrl+Enter do nothing until each upload ends or fails. The text beside Send counts the uploads that run. Send names this text in `aria-describedby`.
- Failed files: a failed file is not sent. While one stays, the text “Failed files are not sent” is beside Send. This text is a proposal.
- Failed row: a failed file is a two-line row from the kit `sketch-row-card`: a `sketch-disc` with the warning icon, the name in `b`, and a `sketch-error` line that starts with “Error:”. The row is a list item with a local frame, because the kit frame of `sketch-row-card` is for one link or one button. Its height is at least 56 px, as a tile. It is as wide as its content, up to the box width. The name wraps.
- Refused files: the 25 MB limit and the refused types DWG and EXE are sample rules. The sketch reads only the name, the type and the size of a selected file.
- Failed upload: no file fails to upload in the sketch. Open `#upload-failed` to review the state.
- Tile size: a done tile and an uploading tile have the same size. A tile changes its width when its file fails, and again after Retry. The tiles after it can move to another line.
- File selection: the sketch keeps file names only. It reads no file contents and uploads nothing.
- Slow send: the draft and tiles stay visible. Send, editing, attachments, and dictation stay disabled until delivery ends.
- Failed send: the draft and tiles stay available for editing or Retry. The error state has no test button.
- Narrow screen: the box uses the available width. Tiles and controls wrap when needed, and Send remains visible.
- Dictation: the default box omits Dictate. Add `?dictation=1` to show it, or open `#dictating` to review its state.
- Dictation preview: Stop inserts sample text. The sketch does not record audio or request microphone access.
- Keyboard: Enter and Shift+Enter add a line. Enter never sends. Cmd+Enter on a Mac and Ctrl+Enter on Windows and Linux send. The sketch accepts both on every platform. Enter during text composition does nothing special. The Send title names the shortcut, such as "Send (⌘↵)" on a Mac and "Send (Ctrl+Enter)" on other platforms.
- Attach menu: arrow keys move focus. Home and End reach the first and last item. Escape returns focus to the “+” button.
- Reduced motion: each state changes immediately, including when reduced motion is requested.

## Notes

- The box has no visible label. Its accessible name is “Reply”, and the hint stays visible when the field is empty.
- A form with several fields shows a visible label for each field.

- Keep the draft above its controls inside one outline. Keep tiles above the draft they support.
- Form `dictating` is optional. It converts speech into editable text before the person sends it.
- The sketch retains the message area from `templates/communication/conversation-with-side-panel/sketch.html`. Navigation and the side panel are outside this pattern.
- The sketch has no conversation content. A product can place it below a chat, comment thread, or support reply.
- Sending, attachments, dictation, and Retry are local simulations. They perform no external action.
- The send simulation succeeds after 1.5 seconds. This delay is not an animation value.
- Open `#sending` to review pending delivery. Open `#send-error` to review failure and Retry. These direct states do not start delivery.

- Model, thinking, research, tools, connectors, voice controls, and a reply that streams are outside this pattern.
