# Page drop

Captured: 2026-12-04, drawn by an agent from the parts of the source and the library
Best for: a page of files, such as a project folder or a document store, where a person drops files anywhere on the page to upload them to the open folder.
Platforms: all
Row opens: a folder row opens the folder. A file row opens nothing in the sketch.
Layer: page
Patterns: none
Related: `data/document-library` is a page of files that a product made, and it takes no upload. `data/file-field` is one file field in a form. `communication/post-editor` makes one box the drop zone.

## States

The page is the folder "Launch" of a project. It has a folder path, the title, an Upload button and a list of 3 folders and 3 files. The folder Photos has 12 files, Contracts has 4 view-only files, and Drafts has none. The drop frame and its label belong to the page, so they show over any part of it.

- `list`: the folder with its rows. The name and its second line have a 4 px gap in every row. A click anywhere on a folder row opens the folder. Each row has a type icon, the name, the size and the date. A file row has a More button that opens a kit menu with Download and Delete. The menu has no line between its items. A folder row has its file count and no menu. Opens on: the folder.
- `photos-folder`: the folder "Photos" with its 12 files. Each row has its name, its size, its date and a More button. The folder path leads back to Launch. Opens on: a click on the Photos row. The folder shows as many files as its row counts, so a file dropped on the row shows here.
- `empty-folder`: the folder "Drafts". A dashed box says "This folder is empty" and "Drop files here to upload them.", and has Choose files. Opens on: a click on the Drafts row, which says 0 files.
- `drag-over-page`: a dashed frame with a light wash covers the whole screen. A dark label at the bottom says "Drop files to upload to Launch" and the limits. The rows below stay readable. Opens on: dragging files over any part of the page. The source covers its container with a drop target that fades in. The frame and the label are drawn.
- `drag-over-folder`: the frame goes, the folder row under the pointer gets a dashed line and a wash, and the label says "Drop files to upload to Photos". Opens on: dragging files over a folder row. Drawn.
- `uploading`: each dropped file is a new row at the top of the list, with "Uploading" with a percent of the size, a progress bar and a Cancel button. A file for a folder row says "to Photos". Opens on: a drop or Upload. The source shows progress for each file.
- `uploaded`: the new rows show their size and a "New" badge below the name, and a toast gives the count. A file for a folder leaves the list, and the count of the folder grows. Opens on: the end of the uploads.
- `upload-failed`: the failed row says "Error: Upload failed." below the name, with Retry next to it. An x at the end of the row removes the file from the list. Opens on: a failed upload. The source calls an error for the file. Retry is drawn.
- `file-deleted`: the row is gone, and a line above the list says "budget.xlsx deleted." with an Undo button. Undo has the focus. Undo puts the row back in its place. Opens on: Delete in the menu of a file row. Drawn.
- `some-rejected`: a notice above the list says how many files were not uploaded and gives the name and the reason of each. The files that passed upload. Close removes the notice. Opens on: a drop with files of a type that the folder does not take, or files larger than 100 MB. The source sends one message for each rejected file. The list in one notice is drawn.
- `name-conflict`: a kit dialog says that the folder already has a file with this name. It offers Keep both, with the new name, Replace the file in the folder, and Skip this file, with Cancel and Upload. Opens on: a drop of a file whose name the folder has. Drawn.
- `view-only-folder`: the folder "Contracts" shows its 4 files. It has a "View only" badge in place of Upload, and its file menus have only Download, and one line says "Ask the owner of the folder for edit access to upload." Opens on: a click on the folder row with a lock icon. Drawn.
- `view-only-drag`: the frame covers the page with a stronger wash, and the label says "You cannot upload to Contracts" and "This folder is view only." with a lock icon. A drop uploads nothing and shows a toast. Opens on: dragging files over a view-only folder. Drawn.

## Transitions

- An idle state to `drag-over-page`. Trigger: files that enter the window. Moves: the frame and the label fade in with `opacity`. 200 ms, cubic-bezier(0, 0, 0.2, 1). measured on the drop target of the source.
- `drag-over-page` to `drag-over-folder`, and back. Trigger: the pointer moves onto a folder row or off it. Moves: the frame goes and the row gets its line at once. 0 ms. estimated.
- `drag-over-page` to the previous state. Trigger: files that leave the window, or Escape. Moves: the frame fades out with the same values. 200 ms, cubic-bezier(0, 0, 0.2, 1). measured.
- A drag state to `uploading`, `some-rejected` or `name-conflict`. Trigger: a drop. Moves: the rows, the notice or the dialog show at once. 0 ms. estimated.
- `uploading` to `uploaded`. Trigger: each progress step. Moves: the progress fill moves with `transform`. 300 ms, linear. measured.
- `upload-failed` to `uploading`. Trigger: Retry. Moves: the bar starts again at 0. 300 ms, linear, for each step. measured.
- An idle state to `file-deleted`, and back. Trigger: Delete in the menu, then Undo. Moves: the menu opens with the kit motion. The row goes or comes back at once. 0 ms. estimated.

## Hard cases

- Drop target: the whole page takes the drop, so the person does not have to find a zone. A folder row takes a drop for that folder. A locked folder row does not, and the drop goes to the open folder.
- The frame lets the pointer through, so the rows below can take a drop. The label stays at the bottom of the screen, where it does not cover the row under the pointer.
- Mixed drop: the files that pass the checks upload. One notice lists each file that did not, with its reason.
- Name in use: the dialog asks once for each file whose name the folder has. Keep both adds " (1)" before the extension. Cancel skips the file and goes on with the other files.
- View only: the page says before a drag that the folder takes no upload. A drag shows the same reason on the label.
- Delete by mistake: Undo replaces a confirm dialog.
- Keyboard: Upload opens the file picker. The More button opens its menu, and the arrow keys move in it. The dialog keeps the focus until it closes. Escape removes the frame during a drag.
- Screen reader: a drag has no words for a screen reader, so Upload stays on the page. Each bar is a progress bar with the file name. A notice has `role="alert"`.
- Narrow screen: the size and date columns go away below 600 px, and the size and the date show below the name. The "New" badge and Retry are below the name, so they stay on a phone. The icon goes away below 440 px. The label takes at most the width of the screen less 48 px.
- Reduced motion: the frame and the bars change at once.

## Notes

- Keep a visible Upload button. A drop is quicker for a mouse, and a button works for each person.
- Name the target folder on the label, so the person knows where the files go before the drop.
- The sketch reads only the name and the size of a dropped file. It uploads nothing. Each upload succeeds. Open `#upload-failed` to see an error. A direct state starts no upload.

## Fixes in round u2

The owner asked for a review of this pattern next to the other file patterns. These faults were found and fixed:

1. Retry was in the size column, which is hidden below 600 px. So a failed upload could not be retried on a phone. Retry is now next to the error, below the name, as in `data/file-field`.
2. The More buttons only showed a toast. They now open a kit menu with Download and Delete. Delete has Undo, and a view-only folder shows only Download.
3. The "New" badge was in the date column, which is hidden on a phone. It is now below the name. On a narrow screen, the size and the date also show below the name.
4. The label of a drag over a view-only folder used a cross icon, which looks like a close button. It now uses a lock icon, as the folder row does.

## Fixes in round u4

1. A click on Photos opened an empty folder, although its row said 12 files. Photos now opens with its 12 files in the new state `photos-folder`.
2. Contracts showed 2 files, although its row said 4. It now shows its 4 view-only files.
3. The empty folder needs a folder with no files, so the list has a new folder Drafts with 0 files.
4. The owner asked for less noise. The line "Drop files anywhere on this page to upload them to this folder." above the list is gone. The view-only line keeps only "Ask the owner of the folder for edit access to upload.", because the badge already says View only.

## Fixes in round u3

The owner marked a large gap between a folder name and its "12 files" line.

1. The folder name was a button with a height of 44 px, so its second line sat far below it. The button is now as tall as its text, and it takes a click on the whole folder row. The target stays large.
2. Retry in a failed row was 44 px tall, so the error line was taller than the second line of the other rows. Retry is now 28 px tall, with a 44 px target.
3. Each row now has a gap of 4 or 5 px between the name and its second line. This was measured in every state at 1366 and 390 px wide.

The drop target was checked at the 5 sizes. The frame covers the screen and the label fits at each size.
