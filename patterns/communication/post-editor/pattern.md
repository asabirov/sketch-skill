# Post editor

Captured: 2026-12-04, recorded by an agent
Best for: a person writes a short post for a team feed, a community or a project page, and attaches files to it.
Row opens: no rows. A file tile has Remove in place. A failed tile has Retry below the tiles.
Layer: part
Related: `communication/message-box` writes a reply in a conversation. This pattern uses its box and its attachment tiles, adds progress and failed tiles, and makes the whole box the drop zone. `data/file-field` is one labelled file field in a form, with a full row for each file.

## States

The box keeps the layout of `communication/message-box`: the text above, the tiles below the text, the controls below the tiles, all in one outline. The tiles are the tiles of message-box: a file tile is 88 by 56 px with a file icon and the end of the name, and an image tile is a 56 px square with the photo. The + button attaches files at once. It opens no menu.

- `empty`: the box shows "Share an update with the team…", the + button and a disabled Post button. The reason "Write text or attach a file." shows beside Post. Opens on: a new post.
- `typed`: the text is in the box, and Post is in use. Opens on: typing.
- `drag-over`: a dashed drop target covers the whole box, with "Drop files to attach" and the limits. Opens on: dragging files over any part of the box.
- `uploading`: each file is a tile below the text. A tile that uploads is pale and has a thin progress bar at its bottom. Its remove button cancels the upload. Post is disabled, and the reason says to wait for the files. Opens on: + and a choice, or a drop. The source also disables the text field while files upload. The sketch keeps the text field in use.
- `upload-failed`: the failed tile has a thick dashed line. A file tile says "Failed" in place of its name, and an image tile shows "!" over the photo. Below the tiles, an error names the file and has a Retry button. Post is disabled, and the reason says to retry or remove the file. Opens on: a failed upload. The source has no Retry. The Retry button is drawn.
- `attached`: a file tile and an image tile, and Post is in use. Opens on: the end of the uploads.
- `file-removed`: the tile is gone, and the text and the other tiles stay. Focus goes to the text. Opens on: Remove on a tile.
- `reject-size`: an error in the box names the file and the size limit. The other tiles stay. Opens on: a file that is larger than 5 MB. The source shows "File too large" in a toast.
- `reject-count`: the box has 10 tiles in 2 or more rows, and an error says that a post takes up to 10 files and names the file that was not attached. Opens on: an eleventh file. The source shows "Maximum 10 files allowed" in a toast.
- `posting`: the text and the tiles stay, the controls are disabled, and the reason says "Posting…". Opens on: Post, or Ctrl+Enter or Cmd+Enter. Drawn.
- `post-error`: the box keeps the text and the tiles, shows an error, and Post becomes Retry. Opens on: a failed post. Drawn.
- `posted`: the new post shows above the box with its author and its text. The avatar has its own column. The name, the text, the images and the tiles share one left edge. Each image shows at the full width of the post, at 3 to 2, with a thin outline. Other files show as tiles with no remove buttons. The box is empty again, and a toast says "Posted (sample)". Opens on: a post that succeeds. The source clears the box. The post above the box is drawn. In round u2 the owner asked for the images at full size after the post.

## Transitions

- An editing state to `drag-over`. Trigger: dragging files over the box. Moves: the drop target fades in with `opacity`. 200 ms, cubic-bezier(0, 0, 0.2, 1). measured.
- `drag-over` to the previous state. Trigger: leaving the box or Escape. Moves: the drop target fades out with the same values. 200 ms, cubic-bezier(0, 0, 0.2, 1). measured.
- `drag-over` to `uploading`. Trigger: a drop. Moves: the tiles show at once below the text. 0 ms. estimated.
- `uploading` to `attached`. Trigger: each progress step. Moves: the progress fill of each tile moves with `transform`. 300 ms, linear. measured.
- `upload-failed` to `uploading`. Trigger: Retry. Moves: the error goes, and the bar starts again at 0. 300 ms, linear, for each step. measured.
- An editing state to `posting` to `posted`. Trigger: Post. Moves: the post shows above the box at once, and the box clears. 0 ms. estimated.
- `posting` to `post-error`, and `post-error` to `posting`. Trigger: a failed post, then Retry. Moves: the error shows or goes at once. 0 ms. estimated.

## Hard cases

- Empty post: Post stays disabled until the box has text that is not only spaces, or a file.
- Upload in progress: Post waits for every file, and the reason beside it says why.
- Mixed drop: the box attaches each file that passes the checks and names the last file that does not.
- Many files: the tiles wrap to more rows, as in message-box. The text keeps its place at the top.
- Tile names: a name of more than 12 characters shows "..." and its last 9 characters, as in message-box. The title and a hidden text give the full name, and the size or the progress.
- Remove target: the remove button of a tile is 24 px, and its target is 44 px. The tiles are 20 px apart, so the targets do not cover the next tile.
- Long text: the field grows to 280 px, then scrolls. The limit is an unmeasured sketch choice.
- Narrow screen: the reason moves below the controls, so Post keeps its place. The tiles wrap.
- Keyboard: Enter adds a line. Ctrl+Enter or Cmd+Enter posts. Tab reaches +, each remove button, Retry and Post. Escape takes the drop target away.
- Screen reader: each tile bar is a progress bar with the file name. A removal goes to a status line. An error has `role="alert"`.
- Reduced motion: the drop target and the bar change at once.

## Notes

- Keep the whole box as the drop zone, so a person can drop a file on the text or on the controls.
- Use the small tiles of message-box for files in an editor. A full-width row for each file pushes the text and Post apart.
- Keep the Retry of a failed tile below the tiles. A tile is too small for a 44 px button.
- The + button attaches files at once. A product that needs images and files from different places can use the attach menu of `communication/message-box`.
- The source puts the drop target over the whole page in its demo. The sketch keeps it on the box. `data/page-drop` covers the whole page.
- The image tile uses the CC0 sample photo of message-box. The sketch reads only the name and the size of a chosen file. It uploads and posts nothing. Each upload and each post succeeds. Open `#upload-failed` or `#post-error` to see an error. A direct state starts no upload.
- The sample photo is small, so a posted image at the full width looks soft. A product shows the uploaded image at its own size.
- The `wysiwyg` variation needs an editor library. Its notes give the dependency and a recommendation.

## Variations

The base file `sketch.html` has a plain text field. The variation keeps the box, the tiles, the drop zone and Post. It changes only how the person formats the text.

### `wysiwyg` — Post editor with format as you type
File: sketch-wysiwyg.html

Best for: a team product whose people write short posts and need bold, lists or links without a toolbar.

Choose when: the product shows posts in its own pages, can store formatted text as JSON or HTML, and accepts about 115 KB gzip for the editor.

Row opens: no rows.

Related: the base file has no format.

#### States

- `wysiwyg-empty`: the box has no toolbar, no hint line and no reason line. Post is disabled until the box has text or a file. Opens on: a new post.
- `wysiwyg-typed`: plain text in the box. Opens on: typing.
- `wysiwyg-formatted`: some words are bold. The marks are gone from the text. Opens on: typing `**words**`, or Ctrl+B or Cmd+B on selected words. The editor has no italic, so `_words_` stays as typed and Ctrl+I does nothing.
- `wysiwyg-list`: two lines are a bulleted list. Opens on: a dash and a space at the start of a line. A star and a space also start a list.
- `wysiwyg-link`: the selected words are a link to the pasted address, and a status line says "Link added to release plan.". Opens on: a paste of an address on selected words. A paste with no selection adds the address as a link.
- `wysiwyg-link-dialog`: a dialog "Add a link" has a Text field with the selected words, an Address field, Cancel and Save. Opens on: Ctrl+K or Cmd+K. An address that does not start with https:// or / gives an error in the dialog.
- `wysiwyg-attached`: the formatted text with a file tile and an image tile. Opens on: + or a drop, and the end of the uploads.
- `wysiwyg-pasted-image`: the text stays, and the pasted image is a new image tile with its upload progress. Post waits until the upload ends. A status line says "Image attached.". Opens on: Ctrl+V or Cmd+V of an image in the box. The image goes through the same checks as + and a drop: up to 10 files, 5 MB each. Drawn.
- `wysiwyg-posted`: the post above the box shows the bold words, the list, the link and the image at the full width. The name, the text, the bullets and the image share one left edge. Opens on: a post that succeeds.

#### Transitions

- A mark or a key changes the format at once. 0 ms. estimated.
- `wysiwyg-link-dialog` opens and closes with the kit dialog. Escape and Cancel put the focus back in the text. estimated.
- The tile and post transitions are those of the base states.

#### Hard Cases

- Alignment: the editor and the post use one spacing scale of 4, 8, 12 and 16 px. Blocks are 8 px apart, list items are 4 px apart, and list text starts 16 px after its bullet. The sketch has no rule that makes a quote. Its style is ready: a 2 px line on the left edge and the text 16 px from the edge. A link in text keeps the height of the line.
- No toolbar and no hint line: the marks and the keys are the common ones of chat products. The round u4 owner review removed the hint line as noise.
- A single star stays as typed. Only a closed pair makes a format. An underscore makes no format.
- Undo: Ctrl+Z after a format rule gives back the typed marks in a product editor. The sketch uses the undo of the browser.
- Paste: text from other apps is pasted as plain text. Only an address makes a link. An image from the clipboard becomes an attachment tile, not an image in the text.
- Keyboard: Ctrl+B or Cmd+B, and Ctrl+K or Cmd+K. The editor blocks the Ctrl+I and Cmd+I of the browser. Enter on an empty list line ends the list.
- Screen reader: the text field has the name "Post". A new link goes to a status line.

#### Notes

- The sketch uses the editing commands of the browser. A product uses an editor library. The next 4 notes give the dependency.
- Recommendation: use an editor kit whose starter set has input rules for bold, lists and links. The kit and its UI bindings are about 115 KB gzip, measured on 2026-12-04 as the minified bundle with its dependencies. Each rule of the sketch except Ctrl+K is built in. The team adds one key binding for Ctrl+K and the link dialog.
- Turn off the parts of the starter set that a post does not use, such as headings, code blocks, quotes, rules and italic. This keeps the input rules to bold, lists and links. Store the post as JSON, and make plain text for e-mail, notifications and search on the server.
- The other option is a smaller editor core with separate plugins. Its core with the rich text, list, link and markdown packages is about 91 KB gzip before its UI bindings, so about 24 KB gzip smaller. It needs a markdown shortcut plugin for bold and lists, an auto-link plugin and a paste command that the team writes. The team pays the smaller size back in custom code and tests. Choose it only if the product already uses it, or if the smaller core is important.
- Keep the plain text field of `sketch.html` if posts never need bold, lists or links. It adds no editor dependency.
- A post that shows in e-mail or notifications needs its JSON or HTML changed to text first.
- In round u4 the owner asked for less noise. The hint line below the box and the reason "Write text or attach a file." are gone. Italic is gone. A pasted image is an attachment, in the new state `wysiwyg-pasted-image`. On a phone, Post now stays at the right edge when a reason line shows.
- In round u3 the owner marked a published list that was indented away from the author name. The list kept the 40 px indent of the browser, and the body started at the edge of the avatar. Both are fixed.
