# Avatar upload

Captured: 2026-12-04, recorded by an agent
Best for: a person adds, replaces, crops or removes the photo that stands for them in a product.
Platforms: all
Row opens: no rows.
Layer: part
Patterns: none
Related: `agents/new-agent` gives a new agent an avatar from a shape, initials or a picture while the person makes it. This pattern changes the photo of a person who already has an account. `data/file-field` takes files for a form. `data/image-upload-modal` shows each step of an image upload, with the choice of the file and the file errors, in one window over the page.

## States

The source has the drop zone, the crop dialog, the zoom slider, the progress ring and the reject messages. The sketch draws the other parts from the kit and the library: the avatar slot with its badge, the x on the avatar and the error badge.

Every state shows only inside the avatar box. No text shows beside the avatar, so no state moves another part of the page. The words of a state are in the accessible name and the tooltip of the avatar.

The avatar is the only control. It has no Change photo button and no menu. A click on the empty avatar or a drop on it chooses a photo. A click on a saved photo opens its crop. The x on the avatar removes the photo at once, and the circle shows the initials again.

- `no-photo`: the Photo field shows the initials in a circle, with a small round upload badge at its lower edge. The limits "PNG, JPG or WebP, up to 10 MB." are only in the tooltip and the accessible description of the avatar. The circle is the drop zone and a button. Opens on: a profile with no photo, or the x on a saved photo. The avatar slot is drawn. It is round like the avatar of `profile/member-profile`.
- `drag-over`: the zone around the circle gets a solid line and a fill and says "Drop photo to upload". Opens on: dragging a file over the avatar.
- `reject-type`: the circle gets a dashed line, and the badge turns dark with a warning icon. The accessible name and the tooltip name the file and the types that the field takes, and a status line tells a screen reader. A click on the avatar chooses another photo. Opens on: a file that is not a PNG, JPG or WebP image. The source message is "File type not accepted".
- `reject-size`: the same mark as `reject-type`. The name and the tooltip name the file and the size limit of 10 MB. Opens on: a larger image. The source message is "File too large".
- `crop`: a dialog "Crop photo" shows the photo with a round crop area and a dim area outside it, a Zoom slider from 1 to 3 in steps of 0.1 with its value, and Cancel and Save photo. The words at the top say to drag the photo, and to click it or drop a file on it to use another photo. A click on the crop area with no move, Enter or Space on it, or a drop on it takes another photo. Opens on: a file that passes the checks.
- `crop-zoomed`: the same dialog with the zoom at 1.8 and the photo moved. Opens on: the slider, the mouse wheel, a drag on the photo or the arrow keys.
- `uploading`: the dialog is closed. The circle shows the new crop with a progress ring. The percent is only in the accessible name and the tooltip, such as "Uploading photo, 45%". Opens on: Save photo. The source shows the ring on a file row. The ring on the avatar is drawn from it.
- `upload-failed`: the circle keeps the old photo or the initials, with a dashed line and a dark badge with a retry icon. A click on the avatar retries. The accessible name and the tooltip are "Upload failed. Retry". Opens on: a failed upload. The source message is "Upload failed". The mark is drawn.
- `has-photo`: the circle shows the photo, with a pencil badge at its lower edge and a round x at its upper right. It has no hint, because the photo and the pencil show that a click opens its edit. Opens on: the end of the upload. Drawn.
- `adjust-crop`: the crop dialog opens on the saved photo with its saved zoom and place. A click or a drop on the crop area takes another photo, as in `crop`. Opens on: a click on the photo, or Enter or Space on it. The source opens the crop dialog again from the file row.

## Transitions

- An idle state to `drag-over`. Trigger: dragging a file over the avatar. Moves: the zone changes `border-color` and `background-color`. 150 ms, cubic-bezier(0.4, 0, 0.2, 1). measured.
- An idle state to `crop`. Trigger: a file that passes the checks. Moves: the dialog and its backdrop fade in, with the animation `enter`. 100 ms, ease. measured.
- `crop` to `uploading`, or `crop` to the previous state. Trigger: Save photo, Cancel or Close. Moves: the dialog fades out, with the animation `exit`. 100 ms, ease. measured. Escape closes the dialog at once in the sketch.
- `crop` to `crop` with another photo. Trigger: a click on the crop area and a choice, or a drop on it. Moves: the crop area gets a dashed line and "Drop photo to use it" during a drag. The new photo shows at once at zoom 1. 0 ms. estimated.
- `crop` to `crop-zoomed`. Trigger: the slider, the wheel, a drag or the arrow keys. Moves: the photo follows at once. 0 ms. measured: the source cropper has no transition.
- `uploading` to `has-photo`. Trigger: each progress step. Moves: the ring fills with `stroke-dashoffset`. 300 ms, linear. estimated from the measured progress bar of a file row.
- `uploading` to `upload-failed`, and `upload-failed` to `uploading`. Trigger: a failed upload, then a click on the avatar. Moves: the circle and the badge change at once. 0 ms. estimated.
- `has-photo` to `adjust-crop`. Trigger: a click on the photo. Moves: the dialog fades in as in `crop`. 100 ms, ease. measured.
- `has-photo` to `no-photo`. Trigger: the x. Moves: the photo and the initials change at once. 0 ms. estimated.

## Hard cases

- Wrong file: the mark shows on the avatar, the name and the tooltip name the file and the types, and the photo does not change.
- Large photo: the mark shows, and the name and the tooltip give the limit before the crop dialog opens.
- Crop limits: the crop area never leaves the photo. The zoom stays between 1 and 3.
- Keyboard: the avatar is a button. Enter or Space chooses a photo, opens the crop, or retries a failed upload. The x is a separate button after it in the Tab order. In the dialog, Enter or Space on the crop area opens the file picker. The arrow keys move the photo in steps, and Shift with an arrow key moves it in smaller steps. Escape closes the dialog.
- Remove by mistake: the x removes the photo at once, with no Undo and no confirm dialog. The person can upload the photo again. A status line tells a screen reader "Photo removed.".
- Target size: the x is a 24 px circle, and its target is 44 px. It sits on the upper right of the circle, away from the badge.
- Touch: a tap on the photo opens the crop, and a drag in the dialog moves the photo. The source also zooms and turns the photo with 2 fingers.
- Small screen: the crop area gets smaller on a short screen, so the whole dialog fits without a scroll.
- Slow network: the ring moves, and the percent in the accessible name changes. The x and the click on the avatar wait until the end.
- Upload error: the old photo stays, so the person never has a blank avatar.
- Reduced motion: the dialog and the zone change at once.

## Notes

- Show the photo in the round shape that the product uses in every place, so the crop shows the result.
- Keep the old photo until the new one is saved.
- In round u6 the owner said "no need that block. keep everything inside the avatar box". The progress words, the limits line and the error line beside the avatar are gone. Every state shows in the avatar only: the ring, or a dashed circle with a dark badge. A failed upload retries on a click on the avatar. The prototype `profile/profile-page` uses the same rules for the photo and the header image.
- In round u5 the owner crossed out the error block of `upload-failed`: Retry, Choose another photo, the limits and the long error. The state now has one line, "Upload failed." with a Retry link. The prototype `profile/profile-page` uses the same line for the header image and the photo.
- In round u4 the owner asked for less noise. The crop badge is now a pencil. The x removes the photo at once, so the state `photo-removed` with its Undo line is gone, and the avatar has 10 states. The hint shows only on an empty avatar, and the toast after an upload is gone. The crop words are shorter.
- In round u3 the owner said that the crop dialog had too many buttons. Reset and Upload another photo are gone. The foot has only Cancel and Save photo. A press with no move on the crop area opens the file picker. A press that moves drags the photo.
- In round u1 the sketch had a Change photo button with a menu. The owner asked to remove it. The menu also had a fault: the line above Remove photo was curved and ran past the left edge of the menu. The cause was a top border on a kit menu item, whose corners use the wobble radius of the kit. The new sketch has no menu, so the fault is gone. No other sketch in this round has a line between menu items.
- The prototype `profile/profile-page` uses this pattern on a whole profile page, with a header image that follows the same rules.
- The source also has a rotation slider, a choice of shapes and a cropper for video. The sketch leaves them out.
- The sample photo is a drawing in the one ink. The sketch reads no image data from the chosen file. It uploads nothing, and each upload succeeds. Open `#upload-failed` to see an error. A direct state starts no upload.
