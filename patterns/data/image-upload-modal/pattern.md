# Image upload modal

Captured: 2026-12-11, recorded by an agent from the record of `profile/avatar-upload`. The agent read no new page.
Best for: a person adds or replaces one image of a record or a setting, such as a logo or a cover, and each step from the choice of the file to the end of the upload stays in one window over the page.
Row opens: no rows.
Layer: part
Contains: window: kit dialog (needs state ids `pick` to `upload-failed`); toast: kit toast (needs state id `done`); drop-zone: the drop zone of `data/file-field`, with its `ff-` classes (needs state ids `pick`, `drag-over`, `wrong-type`, `too-large`); crop-stage: the crop area and the crop rules of `profile/avatar-upload`, with its `av-` classes, and a grid of thirds (needs state ids `crop`, `crop-zoomed`, `uploading`, `upload-failed`).
Related: `profile/avatar-upload` shows each state on the avatar, and keeps the choice of the file and the file errors on the page. `data/file-field` takes files for a form and has no crop. `settings/per-section-save-settings` can open this modal from the row of an image value.

## States

The sketch shows the field Logo of a Workspace form. The field has a 72 px slot in the shape of the crop area and one button. Each step after the button opens in one kit dialog. The kit gives it the page fill, a backdrop that dims the page and its open and close motion. The dialog has a title, one help line, the work area and the foot. It has no x button: Cancel, Escape and a click outside close it. The pick steps keep one height, so a file error does not move the buttons. The crop, upload and failure steps keep one height: a 4:3 crop stage under a help line of 2 lines.

The crop area is a rectangle in the shape of the slot. One constant in the script sets the shape: `ASPECT = 1` for a logo, and `ASPECT = 3` for a cover. A second constant, `NOUN`, gives the word in the title, the button, the lines and the toast, such as "logo" or "cover".

- `no-image`: the field Logo shows a dashed empty slot and the button "Upload logo". The modal is closed. Opens on: a record with no image, or Cancel on a record with no image.
- `pick`: the modal "Upload logo" opens. The help line is "Use an image of at least 256 × 256 pixels.". The small label "New logo" sits above the drop zone. The whole zone is one button: a file icon, "Drag and drop here or click to upload" and the muted line "PNG, JPG or WebP, up to 10 MB". The foot has Cancel. Opens on: the button of the field.
- `drag-over`: the zone gets a solid line and a fill, and says "Drop to add the image". Opens on: a file dragged over the modal.
- `wrong-type`: the zone gets a thick line. The error "Error: notes.pdf is not a PNG, JPG or WebP image." shows under it. The person stays in the modal and chooses again. Opens on: a file that is not a PNG, JPG or WebP image.
- `too-large`: the same zone with "Error: team-photo-raw.png is 14 MB. The limit is 10 MB." under it. Opens on: an image larger than 10 MB.
- `crop`: the help line is "Scroll to resize the image. Drag to move it.". The image fills the stage. A dim area covers the image outside the crop area, and a thin grid of thirds divides the crop area. The foot has Cancel and Save. The step has no zoom slider and no zoom value. Opens on: a file that passes the checks.
- `crop-zoomed`: the same step with the zoom at 1.8 and the image moved. Opens on: the mouse wheel, two fingers on a touch screen, a drag on the image, the + and - keys or the arrow keys.
- `uploading`: the modal stays open, and the crop is fixed. "Uploading team-logo.png, 45%" and a thin progress bar take the place of the help line. The foot has "Cancel upload" and a disabled Save. The progress line gives the reason for the disabled Save. Opens on: Save.
- `upload-failed`: the modal stays open with the crop. The error "Error: The upload failed. Check the connection, then try again." takes the place of the help line. The foot has Cancel and "Try again". Opens on: a failed upload.
- `done`: the modal is closed. The slot shows the cropped image, and the button says "Change logo". The kit toast "Logo updated." shows at the foot of the screen and goes after 4 seconds. Opens on: the end of the upload. "Change logo" opens `pick` with the title "Change logo".

## Transitions

- `no-image` or `done` to `pick`. Trigger: the button of the field. Moves: the kit dialog motion. The backdrop fades in. Above 600 px, the window fades in and rises 8 px. Up to 600 px, the sheet slides up from the foot of the screen. 200 ms, cubic-bezier(0.23, 1, 0.32, 1). estimated: the kit value. The motion plays only when the button opens the modal. It does not play between steps or when an address opens a state directly.
- `pick` to `drag-over`. Trigger: a file dragged over the modal. Moves: the zone changes `border-color` and `background-color`. 150 ms, cubic-bezier(0.4, 0, 0.2, 1). estimated: copied from `profile/avatar-upload`.
- `pick` to `wrong-type`, `too-large` or `crop`. Trigger: a chosen or dropped file. Moves: the contents of the modal change at once. 0 ms. estimated.
- `crop` to `crop-zoomed`. Trigger: the wheel, two fingers, a drag, the + and - keys or the arrow keys. Moves: the image follows at once. 0 ms. estimated.
- `crop` to `uploading`. Trigger: Save. Moves: the help line changes to the progress line at once. Then the bar `width` moves in 300 ms, linear, at each progress step. estimated: copied from the progress ring of `profile/avatar-upload`.
- `uploading` to `upload-failed`, and `upload-failed` to `uploading`. Trigger: a failed upload, then Try again. Moves: the help line and the foot change at once. 0 ms. estimated.
- `uploading` to `done`. Trigger: the end of the upload. Moves: the dialog closes with the kit close motion, and the kit toast shows. The close is 150 ms, cubic-bezier(0.4, 0, 1, 1). estimated: the kit value. The toast shows at once, as each kit toast does.
- Each step of the modal to `no-image` or `done`. Trigger: Cancel, Escape or a click outside. Moves: the dialog closes with the kit close motion. 150 ms, cubic-bezier(0.4, 0, 1, 1). estimated: the kit value. No toast shows, because nothing changed.

## Hard cases

- Keyboard: focus goes to the drop zone when the modal opens and after a file error, to Save in the crop step, to "Cancel upload" during an upload, and to "Try again" after a failure. Enter or Space on the drop zone opens the file picker, as on each button. On the crop area, + and - zoom the image in steps of 0.1. The arrow keys move the image by 10, and Shift with an arrow key moves it by 2. The name of the crop area tells a screen reader these keys. Tab stays in the modal. After the modal closes, focus goes back to the button of the field.
- Zoom: the mouse wheel zooms in steps of 0.1. Two fingers on the crop area zoom with the distance between them. The zoom stays between 1 and 3. The page itself does not zoom or scroll while the pointer or the fingers are on the crop area.
- Escape: in the pick step, after a file error, in the crop step and after a failure, Escape, Cancel and a click outside close the modal, and the field keeps its old image. During an upload, they stop the upload and go back to the crop step with the crop kept, so one stray key loses no work.
- Errors for a screen reader: each error has `role="alert"` and starts with "Error:". The button after it names it with `aria-describedby`. The progress bar has `role="progressbar"` and its value. The toast has `role="status"`.
- Crop limits: the crop area never leaves the image. A drop on the crop area takes another image.
- Small screen: on a phone, up to 600 px wide, the kit makes the modal a full-width sheet at the foot of the screen, with no side gap. So the crop area is as large as the width permits, and the foot buttons stay in view with no scroll at 390 x 844 and 390 x 664. From 601 px, the modal is the centred kit window, at most 480 px wide. On a short screen, the stage and the drop zone get shorter, so the modal needs no scroll. The foot buttons wrap. Each target is 44 px. No width from 360 px makes the page scroll sideways.
- Reduced motion: the modal, the zone and the progress bar change at once.
- Slow network: the bar and the percent move only with real progress. "Cancel upload" works at each moment. No timer closes the modal.
- Upload error: the old image stays in the field until a new one is saved. The error stays in the modal, and no toast shows. "Try again" sends the same crop.
- A drop outside the modal while it is open: the browser does not open the file. More than one file: the modal takes the first file.
- Long file name: the error line wraps under the zone.

## Notes

- The crop rules come from `profile/avatar-upload`: the crop limits, the drag, the wheel and the arrow keys. This modal drops the zoom slider, as the owner asked in round 3 with the reference pictures of the pick and the crop steps. It also drops the press with no move that opens the file picker, because the help line does not tell it and a touch with two fingers must not open the picker.
- `profile/avatar-upload` keeps every state inside the avatar, as its owner asked in round u6. Use this pattern when the image has no avatar to hold its states, or when the product shows the upload in a window.
- The sample image is a drawing in the one ink. The sketch reads no image data from the chosen file. It uploads nothing, and each upload succeeds. Open `#upload-failed` to see the error. A direct state starts no upload. Open `#done` to see the toast.
