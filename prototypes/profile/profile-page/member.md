# Profile page: member side

Sketch: `member.html`. It has 18 states. It draws the page where a member edits their own profile: the header image, the photo, and the profile fields with Save.

## How to use the sketch

- Each state has a name, such as `#cover-uploading`. The address `#state-id` shows a state, and a change of the address switches it.
- The page has its own state bar. The screen has no step bar.
- Every control works by a click. A click on an empty image area or a drop on it chooses an image. A click on a saved image opens its edit. The x removes an image at once.
- A real file starts a real upload in the sketch. A direct state starts no upload.
- Escape closes the crop dialog.

## Decisions

- **One rule for both images.** The header image uses the rules of `data/image-upload-modal#avatar-upload`. Progress, a failed upload and a rejected file show only inside the image, so no other part of the page moves.
- **Save.** The header image and the photo save when their upload ends. The fields save with Save changes.
- **No state moves the page.** The name, the fields and Save keep their place in each state. Each field keeps one line for its hint or its error. The save words have their own line, and Save keeps its label.
- **Sample words.** The member is "Robin Park", with the username `robinpark`, a headline, an About text, a location and the website `robinpark.example`. The sketch has no brand, no logo and no personal data.
- **Left out.** The edit has no Undo after the x. The page has no toast after an upload or after Save. The crop dialog has only Cancel and Save photo.

## States

| # | State | What shows, and the next step | Motion into the state |
| --- | --- | --- | --- |
| 1 | `profile` | The profile with a header image and a photo, and the fields. Next: the x on the header image and the x on the photo give `no-images`. | None. |
| 2 | `no-images` | The profile with no header image and no photo. Next: drag an image over the header area. | None. |
| 3 | `cover-drag-over` | An image is dragged over the header area. The area gets a solid line and a fill. Next: drop the image. | Header area: border-color and background-color 150 ms, cubic-bezier(0.4, 0, 0.2, 1). measured. |
| 4 | `cover-reject` | A header image that is larger than 10 MB. The error shows inside the header area. Next: choose another image. | None. |
| 5 | `cover-reposition` | The new header image, to drag up or down into place. Next: apply the place. | None. |
| 6 | `cover-uploading` | The header image uploads, with its progress inside the image. Next: the upload ends (no click). | Progress fill: transform 300 ms, linear. measured. |
| 7 | `cover-upload-failed` | The upload of the header image failed. The image shows one line, "Upload failed." with a retry mark. Next: click the image to retry. | None. |
| 8 | `cover-edit` | The saved header image, to reposition. Next: apply or cancel. | None. |
| 9 | `cover-removed` | The profile with no header image. A status line tells a screen reader "Header image removed.". Next: drag a photo over the avatar. | None. |
| 10 | `photo-drag-over` | A photo is dragged over the avatar. Next: drop the photo. | Avatar zone: border-color and background-color 150 ms, cubic-bezier(0.4, 0, 0.2, 1). measured. |
| 11 | `photo-crop` | The crop dialog for the new photo, with Zoom, Cancel and Save photo. Next: click Save photo. | Dialog and backdrop: opacity 100 ms, ease. measured. |
| 12 | `photo-uploading` | The photo uploads, with a progress ring on the avatar. Next: the upload ends (no click). | Dialog and backdrop: opacity 100 ms, ease, out. Ring: stroke-dashoffset 300 ms, linear. |
| 13 | `photo-removed` | The profile with no photo. The avatar shows the initials. A status line tells a screen reader "Photo removed.". Next: change a field. | None. |
| 14 | `edited` | The headline and the location are changed and not saved. Next: click Save changes. | None. |
| 15 | `field-errors` | Save with a wrong username and a website with no `https` address. Each field shows its error on its own hint line. Next: fix the fields. | None. |
| 16 | `saving` | The fields save. Next: the save ends (no click). | None. |
| 17 | `saved` | The fields are saved, and the save line says "All changes saved.". | None. |
| 18 | `save-error` | The save failed. The error says to check the connection and try again, and Save retries. | None. |

## Steps with no picture

The prototype is drawn, so no state has a recorded picture. Each state follows the rules of `data/image-upload-modal#avatar-upload` and `data/file-field`.

## Motion notes

- The durations come from the measured transitions of `data/image-upload-modal#avatar-upload` and `data/file-field`. Each other change is at once.
- With reduced motion, the drop areas, the ring, the bars and the dialog change at once.

## Layout by width

- The page is at most 880 px wide.
- Below 600 px, the page has less padding, the avatar moves up into the header image, and the hint of the empty header area and the words of each image mark are hidden.
- On a screen less than 500 px tall, the crop area gets smaller, so the whole dialog fits with no scroll.

## Controls that work in place

- The header image: choose, drop, reposition, apply, cancel, edit and remove.
- The photo: choose, drop, crop, zoom, save, retry and remove.
- The fields: each field checks its value on Save. Discard puts back the saved values.

## Checks

- `python3 scripts/check_library.py` passes for this folder.
- In the review rounds, the click tests and the check at 5 sizes found no fault after the round u6 fixes. The name, the fields and Save were measured in each state at the 5 sizes, and none moved.

## Fixes in the review rounds

- Round u3: the avatar row lay over the Edit label of the header image and took its clicks. Edit is now a button, and the row lets clicks through. A toast covered Save on a phone. The page now keeps room below Save. The crop dialog has only Cancel and Save photo.
- Round u4: the owner asked for less noise. The edit icon on the photo and on the header image is a pencil. The x removes an image at once, with no Undo. The lines "Click the photo to adjust it or to upload another", "Your page is /@...", "No changes to save." are gone, and so is the hint that told the member to start the address with `https` and 2 slashes, and the Website field shows `https` and 2 slashes as its placeholder. The toasts after an upload and after Save are gone.
- Round u5: the "@" before the Username field pushed the field away from its label and its hint. The "@" is now inside the field, and every field of the page has its label, field and hint on one left edge. A failed upload of the header image or the photo shows one line, "Upload failed." with a Retry link, in place of Retry and Choose another image.
- Round u6: "Uploading the photo: 68%" below the name moved the page. Each upload state of the photo and the header image now shows inside its image, and a click on a failed image retries. A field error made its field 3 px taller and added a line, and the save words moved Save on a phone. Each field now keeps one line for its hint or error, the error border keeps the field size, the save words have their own line, and Save keeps its label.
