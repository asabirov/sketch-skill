# File field

Captured: 2026-12-04, recorded by an agent
Best for: a form where a person adds one or more files to a record before saving, such as an application, a claim or a request.
Platforms: all
Row opens: no rows. A file row has Retry, Replace and Remove in place, and the list has Remove all.
Layer: part
Patterns: none
Related: `communication/post-editor` attaches files to a post, and its whole box is the drop zone. This pattern is one labelled field among other fields of a form. `data/form-add-rows` adds rows of typed values, not files. `data/image-upload-modal` takes one image, with a crop, in one window over the page.

## States

The sketch shows one form with 2 file fields. "CV" takes one PDF or DOCX file and is required. "Work samples" takes up to 10 files of 25 MB each and is optional: documents, sheets, archives, video, audio and images. The single-file states use "CV". The other states use "Work samples".

- `empty`: each field has its label, a drop zone with an upload icon, "Drag files here or paste an image, or" and a Choose files button, and a hint with the types and the limits below the zone. Opens on: a new form.
- `drag-over`: the zone gets a solid line and a fill, and says "Drop to add files". Opens on: dragging files over the zone.
- `reject-type`: the hint stays, and an error below it names the file and the types that the field takes. No row is added. Opens on: a drop or a choice of a file of a type that the field does not take. The source shows the message in a toast or in the field message, "File type not accepted" or a message of the product.
- `reject-size`: an error names the file and the size limit. Opens on: a file that is larger than the limit. The source message is "File too large".
- `reject-count`: the field has 10 rows, and an error says that the field takes up to 10 files and names the file that was not added. Opens on: more files than the limit. The source message is "Maximum 2 files allowed".
- `uploading`: each new file is a row with a type icon, the name, "Uploading" with a percent of the size, a progress bar and a Cancel button with a cross. A count above the rows says how many files the field has and how many upload. Opens on: a file that passes the checks.
- `upload-failed`: the row keeps the name and the size, shows "Error: Upload failed." and a Retry button, and keeps its Remove button. Opens on: a failed upload. The source shows the error below the size and has no Retry. The Retry button is drawn.
- `done`: each row shows its size. The zone stays while the field takes more files. Opens on: the end of each upload.
- `removed`: the row is gone, the other rows stay, and a status line says which file was removed. Focus goes to the zone. Opens on: Remove on a row. The source shows no status line. It is drawn.
- `many-files`: 8 rows, 3 done and 5 with progress. The list grows down the page, and the page scrolls. The count says "8 of 10 files, 5 uploading", and Remove all shows from 3 files. Opens on: a choice or a drop of many files at once. The source uploads many files at once and has a Clear part. The count and the name Remove all are drawn.
- `limit-reached`: the field has 10 rows. The zone stays in its place with a muted line and says "Limit reached: 10 of 10 files" and "Remove a file to add another." It takes no drop and opens no picker. Opens on: the tenth file. The source has a `disabled` setting for its zone. The words are drawn.
- `mixed-formats`: 5 rows, each with the icon of its type: a document, a sheet, an archive, a video and an audio file. The icon has the name of the type for a screen reader. Opens on: files of different types. The source picks the icon from the type and the extension of the file. The sheet icon is drawn, because the source gives a sheet the icon of other application files.
- `image-previews`: each image row shows a small square thumbnail of the picture in place of the icon. An image that still uploads shows its thumbnail and its bar. Opens on: PNG or JPG files. The source shows the thumbnail of each image.
- `long-name`: a long name loses characters in the middle, so the start, the end and the extension stay, such as "brand-guidelines-2026-final-vers…client.pdf". The full name is in the title. Opens on: a name longer than the row. The source cuts the end of the name. The middle cut is drawn.
- `duplicate-file`: an error says that the file is already in the list, and no row is added. Opens on: a file with the same name and size as a row. Drawn. The source has no such check.
- `pasted-image`: a row "pasted-image-1.png" with progress, and a status line "Pasted image added." Opens on: Ctrl+V or Cmd+V with an image, when the focus is in the field. The source takes files from a paste on its zone. The name of the file is drawn, because a pasted image has no name.
- `single-done`: the single-file field shows one row with Replace and Remove, and no zone. Opens on: the end of the upload of the one file. The source has no single-file demo. It is drawn.
- `single-drag-over`: the row gets a dashed line and a fill and says "Drop to replace" and the name. Opens on: dragging a file over the filled single-file field. Drawn.
- `single-replacing`: the new file takes the place of the old row, with progress and "Replaces" and the old name. Opens on: Replace, or a drop on the filled field. Drawn.
- `submit-error`: the zone of the required field gets a thick line and the focus, and an error below the hint says "Error: Add your CV.". Opens on: Send with no file in a required field. The source message is "Please select at least one file".
- `submit-uploading`: an error beside the submit button says how many files still upload. Opens on: Send while a file uploads. Drawn.
- `submit-failed`: an error beside the submit button says that a file did not upload, and tells the person to retry it or remove it. Opens on: Send with a failed row. Drawn.
- `sent`: the form gives its place to a confirmation with a button to start again, and a toast says "Application sent (sample)". Opens on: Send with all files uploaded. The source shows the values in a toast.

## Transitions

- `empty` to `drag-over`. Trigger: dragging files over the zone. Moves: the zone changes `border-color` and `background-color`. 150 ms, cubic-bezier(0.4, 0, 0.2, 1). measured.
- `drag-over` to `empty`. Trigger: leaving the zone. Moves: the same properties back. 150 ms, cubic-bezier(0.4, 0, 0.2, 1). measured.
- `drag-over` to `uploading`, or to a reject state. Trigger: a drop. Moves: the rows or the error show at once. 0 ms. estimated.
- `uploading` to `done`. Trigger: each progress step. Moves: the progress fill moves with `transform`. 300 ms, linear. measured.
- `uploading` to `many-files` or `limit-reached`. Trigger: a drop of many files, or the tenth file. Moves: the rows and the count change at once. 0 ms. estimated.
- An editing state to `pasted-image` or `duplicate-file`. Trigger: a paste, or a file that the list has. Moves: the row or the error shows at once. 0 ms. estimated.
- `upload-failed` to `uploading`. Trigger: Retry. Moves: the error goes, and the bar starts again at 0. 300 ms, linear, for each step of the fill. measured.
- A row to `removed`. Trigger: Remove. Moves: the row goes at once. 0 ms. estimated.
- `single-done` to `single-replacing`. Trigger: Replace and a choice, or a drop. Moves: the new row takes the place of the old row at once. 0 ms. estimated.
- An editing state to `submit-error`, `submit-uploading` or `submit-failed`. Trigger: Send. Moves: the error shows at once. 0 ms. estimated.

## Hard cases

- Empty: the zone says what to drag, and the hint gives the types and the limits before the person picks a file.
- Mixed drop: the field adds each file that passes the checks and names the last file that does not. The source sends one toast for each file that it rejects.
- Long name: the name loses characters in the middle, so its last 10 characters and the extension stay. The full name is in the title.
- Many files: the list grows down the page with no scroll box of its own. The count above the rows gives the total and the files that still upload. Remove all removes every row of the field at once, and a status line gives the count.
- Limit: the zone stays in its place at the limit, so the layout does not jump. It says why it takes no more files.
- Images: the thumbnail replaces the type icon. The thumbnail has the name of the file for a screen reader.
- Narrow screen: the file icon goes away below 440 px, and the bar takes the full width of the row. The buttons stay at the end of the row.
- Slow network: the percent and the bar move. Send waits and says how many files still upload.
- Upload error: the row stays with its error, so the person can retry the file or remove it. Send does not go while a row failed.
- Keyboard: Tab moves between the zone, Choose files and the buttons of each row. Enter or Space on the zone opens the file picker. The source gives the same keys.
- Screen reader: each bar is a progress bar with the file name. An error has `role="alert"`. A removal goes to a status line.
- Reduced motion: the zone and the bar change at once.

## Notes

- Keep the hint with the types and the limits under the zone in every state. The person then knows the rules before a reject.
- Keep each file as its own row with its own status and its own buttons, so one failed file does not block the others.
- A single-file field shows its row in place of the zone. Replace takes the place of the old file, and the old file stays until the new one is chosen.
- The source also shows the progress as a ring or as a fill of the file icon. The sketch keeps the bar, because a form row has the width for it.
- The source has a demo for one storage service and a list that scrolls sideways. The sketch leaves them out.
- The thumbnail of each image is the CC0 sample photo of `communication/message-box`. The sketch reads no image data from a chosen file.
- The sketch reads only the name, the type and the size of a chosen file. A pasted image gets the name "pasted-image-" with a number. It uploads nothing. Each upload succeeds after a few steps. Open `#upload-failed` to see an error. A direct state starts no upload.

## Added in round u1

The owner asked whether the field covers many files, many formats and photo previews. Each state below is a common case of a file field that the first sketch did not show.

- `many-files`: a person often picks or drops a whole folder of files at once. The list must grow with a count and a way to remove all.
- `limit-reached`: a field with a limit must say why it takes no more files, and keep its zone in place.
- `mixed-formats`: a field that takes many types needs an icon for each type, so the person can check the files at a glance. The source has these icons.
- `image-previews`: a person checks a picture by its thumbnail more quickly than by its name. The source has these thumbnails.
- `long-name`: a long name must keep its extension, so the person can tell a PDF from a DOCX.
- `duplicate-file`: a person who drops the same file twice gets an error in place of a second row.
- `pasted-image`: a person often pastes a screenshot in place of a file. The source takes files from a paste.
- The field "Work samples" now takes 10 files of 25 MB each, and 12 file types, so that these states have room. The reject messages follow the new limits.
