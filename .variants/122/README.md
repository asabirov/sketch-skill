# Issue 122 variants: attachment states in the message box

The owner picks one variant. The pattern `communication/message-box` does not change in this stage.
Each page uses only `assets/sketch.css` and `assets/sketch.js`. No value on a page is a design-system token.

## Criteria

These criteria come from the issue. They were written before the variants.

1. A person sees the state of each file without a click: uploading with its progress, failed with its reason, or done.
2. Retry and Remove sit with one file and change only that file.
3. The files leave room for the draft at 390 px and at 1280 px.
4. A file keeps its size when its state changes.
5. A file uses the two-line file row, or the page says why not.

## Variants

The height is the height of 4 files above the draft: 2 done, 1 uploading and 1 failed.

| Variant | Page | What differs | Height at 390 px | Height at 1280 px | When it is right | Cost |
| --- | --- | --- | --- | --- | --- | --- |
| A, rows | `rows.html` | Each file is a two-line row in a list of one column. Retry and Remove are at the end of the row. | 224 px | 224 px | The product shows files as rows on its other pages. | Each file adds 56 px at each width. |
| B, wide tiles | `tiles.html` | Each file is a framed two-line tile. From a box width of about 660 px, 2 tiles sit side by side. Remove is on the corner of the tile. | 294 px | 141 px | The message box is wide and holds many files. | On a phone, it is taller than the rows. |
| C, compact tiles | `compact.html` | A done file and an uploading file keep the 56 px tile of the pattern. Only a failed tile grows to the two-line form. | 141 px | 65 px | The message box is in a chat or a reply on a phone. | A tile changes its width when it fails, and again after Retry. A done tile shows no size. |

Why variant C does not use the two-line row for each file: the owner approved the compact tile of the pattern from a reference photo, and a message box must keep the draft in view.

## The same in each variant

- Attach is a button with the word "Attach" and no plus sign. It opens the kit menu with Files and Images.
- An uploading file shows a percent and a bar. Its remove button cancels the upload.
- A failed file shows a warning icon and a line that starts with "Error:". A failed upload has Retry and Remove. A refused type or a refused size has Remove only, because Retry cannot correct it.
- Send is disabled while a file uploads. The text "Waiting for 1 upload" is beside Send.
- When each upload has ended or failed, Send is enabled. The text "Failed files are not sent" is beside Send while a failed file stays. This text is a proposal.

## States

| Address | What it shows |
| --- | --- |
| no address | The upload of `inventory.xlsx` runs to its end. Then Send is enabled. |
| `#uploading` | A still frame: 2 done files, 1 file at 40% and 1 failed upload. |
| `#refused` | A still frame: 2 done files, 1 file that is too large and 1 file of a refused type. |

Retry and a file from the Attach menu start a sample upload in each state. The pages read no file and upload nothing.

## Kit parts

- The row and the wide tile take their two lines from `sketch-row-card`: the name in `b`, and the size or the progress in `small`.
- Variant A puts the rows in a `sketch-list`.
- The file icon and the warning icon sit in a `sketch-disc`. The bar is a `sketch-meter`. The fault line is a `sketch-error`.
- The buttons are `sketch-button` and `sketch-icon-button`. The Attach menu is a `sketch-menu`.
- The kit frame of `sketch-row-card` is for one link or one button. A file holds its own buttons, so the file is a list item, and the frame of a tile is a local rule.
- The corner remove button, the compact tile and the photo come from the pattern, which keeps them as local rules.
