# Image upload modal

Captured: 2026-12-11, recorded by an agent from the record of `profile/avatar-upload`. The agent read no new page.
Best for: a person adds or replaces one image of a record or a setting, such as a logo or a cover, and each step from the choice of the file to the end of the upload stays in one window over the page.
Row opens: no rows.
Layer: part
Contains: window: kit dialog (needs state ids `pick` to `upload-failed`); drop-zone: the drop zone of `data/file-field`, with its `ff-` classes (needs state ids `pick`, `drag-over`, `wrong-type`, `too-large`); crop-stage: the crop area, the zoom slider and the crop rules of `profile/avatar-upload`, with its `av-` classes (needs state ids `crop`, `crop-zoomed`, `uploading`, `upload-failed`).
Related: `profile/avatar-upload` shows each state on the avatar, and keeps the choice of the file and the file errors on the page. `data/file-field` takes files for a form and has no crop. `settings/per-section-save-settings` can open this modal from the row of an image value.

## States

The sketch shows the field Logo of a Workspace form. The field has a 72 px slot in the shape of the crop area and one button. Each step after the button opens in one kit dialog. The kit gives it the page fill and a backdrop that dims the page. The dialog keeps one height in each step, so no step moves its buttons: a 4:3 crop stage with one row of 68 px under it. In the steps `pick`, `drag-over`, `wrong-type` and `too-large`, the drop zone fills both rows.

The crop area is a rectangle in the shape of the slot. One constant in the script sets the shape: `ASPECT = 1` for a logo, and `ASPECT = 3` for a cover. A second constant, `NOUN`, gives the word in the title, the button and the lines, such as "logo" or "cover".

- `no-image`: the field Logo shows a dashed empty slot and the button "Upload logo". The modal is closed. Opens on: a record with no image, or Cancel on a record with no image.
- `pick`: the modal "Upload logo" opens on the drop zone of `data/file-field`: an upload icon, "Drag an image here", "or" and the button "Choose an image". The line under the title gives the limits "PNG, JPG or WebP, up to 10 MB.". Opens on: the button of the field.
- `drag-over`: the zone gets a solid line and a fill, and says "Drop to add the image". Opens on: a file dragged over the modal.
- `wrong-type`: the zone gets a thick line and fills the stage row. The error "Error: notes.pdf is not a PNG, JPG or WebP image." shows in the row under it. The person stays in the modal and chooses again. Opens on: a file that is not a PNG, JPG or WebP image.
- `too-large`: the same zone with "Error: team-photo-raw.png is 14 MB. The limit is 10 MB." under it. Opens on: an image larger than 10 MB.
- `crop`: the image with a crop area and a dim area outside it, a Zoom slider from 1 to 3 in steps of 0.1 with its value, and Cancel and Save. The line under the title says to drag the image, and to click it or drop a file on it to use another image. Opens on: a file that passes the checks.
- `crop-zoomed`: the same step with the zoom at 1.8 and the image moved. Opens on: the slider, the mouse wheel, a drag on the image or the arrow keys.
- `uploading`: the modal stays open, and the crop is fixed. "Uploading team-logo.png, 45%" and a progress bar take the place of the slider. The foot has "Cancel upload" and a disabled Save. The progress line above the foot gives the reason for the disabled Save. The line under the title is "The logo changes when the upload ends.". Opens on: Save.
- `upload-failed`: the modal stays open with the crop. The error "Error: The upload failed. Check the connection, then try again." takes the place of the progress bar. The foot has Cancel and "Try again". The line under the title is "The logo did not change.". Opens on: a failed upload.
- `done`: the modal is closed. The slot shows the cropped image, and the button says "Change logo". A status line tells a screen reader "The logo is saved.". Opens on: the end of the upload. "Change logo" opens `pick` with the title "Change logo".

## Transitions

- `no-image` or `done` to `pick`. Trigger: the button of the field. Moves: the dialog and its backdrop fade in with the open motion of the kit. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). estimated: the kit value. The fade plays only when the button opens the modal. It does not play between steps or when an address opens a state directly.
- `pick` to `drag-over`. Trigger: a file dragged over the modal. Moves: the zone changes `border-color` and `background-color`. 150 ms, cubic-bezier(0.4, 0, 0.2, 1). estimated: copied from `profile/avatar-upload`.
- `pick` to `wrong-type`, `too-large` or `crop`. Trigger: a chosen or dropped file. Moves: the contents of the modal change at once. 0 ms. estimated.
- `crop` to `crop-zoomed`. Trigger: the slider, the wheel, a drag or the arrow keys. Moves: the image follows at once. 0 ms. estimated.
- `crop` to `uploading`. Trigger: Save. Moves: the slider row changes to the progress row at once. Then the bar `width` moves in 300 ms, linear, at each progress step. estimated: copied from the progress ring of `profile/avatar-upload`.
- `uploading` to `upload-failed`, and `upload-failed` to `uploading`. Trigger: a failed upload, then Try again. Moves: the row under the stage and the foot change at once. 0 ms. estimated.
- `uploading` to `done`. Trigger: the end of the upload. Moves: the dialog closes at once, as each kit dialog does. 0 ms. estimated.
- Each step of the modal to `no-image` or `done`. Trigger: Cancel, the x, Escape or a click outside. Moves: the dialog closes at once. 0 ms. estimated.

## Hard cases

- Keyboard: focus goes to "Choose an image" when the modal opens and after a file error, to Save in the crop step, to "Cancel upload" during an upload, and to "Try again" after a failure. On the drop zone and on the crop area, Enter or Space opens the file picker. The arrow keys move the image by 10, and Shift with an arrow key moves it by 2. Tab stays in the modal. After the modal closes, focus goes back to the button of the field.
- Escape: in the pick step, after a file error, in the crop step and after a failure, Escape, the x and a click outside close the modal, and the field keeps its old image. During an upload, they stop the upload and go back to the crop step with the crop kept, so one stray key loses no work.
- Errors for a screen reader: each error has `role="alert"` and starts with "Error:". The button after it names it with `aria-describedby`. The progress bar has `role="progressbar"` and its value.
- Crop limits: the crop area never leaves the image. The zoom stays between 1 and 3. A press with no move on the crop area opens the file picker, and a drop on it takes another image.
- Small screen: on a phone, up to 600 px wide, the kit makes the modal a full-width sheet at the foot of the screen, with no side gap. So the crop area is as large as the width permits, and the foot buttons stay in view with no scroll at 390 x 844 and 390 x 664. From 601 px, the modal is the centred kit window, at most 480 px wide. On a short screen, the stage gets shorter, so the modal needs no scroll. The foot buttons wrap. Each target is 44 px. No width from 360 px makes the page scroll sideways.
- Reduced motion: the modal, the zone and the progress bar change at once.
- Slow network: the bar and the percent move only with real progress. "Cancel upload" works at each moment. No timer closes the modal.
- Upload error: the old image stays in the field until a new one is saved. "Try again" sends the same crop.
- A drop outside the modal while it is open: the browser does not open the file. More than one file: the modal takes the first file.
- Long file name: the error line wraps in the row under the zone.

## Notes

- The crop rules come from `profile/avatar-upload`: the crop limits, the drag, the wheel, the arrow keys, and a press with no move that opens the file picker. The foot has no Reset and no "Upload another" button, as the owner decided for `profile/avatar-upload` in round u3.
- `profile/avatar-upload` keeps every state inside the avatar, as its owner asked in round u6. Use this pattern when the image has no avatar to hold its states, or when the product shows the upload in a window.
- The sample image is a drawing in the one ink. The sketch reads no image data from the chosen file. It uploads nothing, and each upload succeeds. Open `#upload-failed` to see the error. A direct state starts no upload.
