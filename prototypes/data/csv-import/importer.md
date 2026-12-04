# CSV import: importer side

Sketch: `importer.html`. It has 11 states. It draws the page "Import contacts", where a person brings contacts in from a file and checks them before the import.

## How to use the sketch

- Each state has a name, such as `#rows-with-errors`. The address `#state-id` shows a state, and a change of the address switches it.
- The page has its own state bar. The screen has no step bar.
- The control that the person uses goes to the next state. A real file starts the read in the sketch, and Import starts the import. A direct state starts no read and no import.
- Open `#import-failed` to see a failed import. Each import in the sketch succeeds.

## Decisions

- **One page.** The file, the column match, the preview and the import show one below the other on one page, with no steps of a wizard.
- **The checks.** A file must be CSV, XLSX, XLS or TSV. Name and Email are required. Each column of the file goes to one field, or to "Do not import". 2 columns cannot have the same field. A row has an error when its name or its email is empty, when its email has no address form, or when an earlier row has the same email.
- **Rows with errors.** Import takes the rows that pass the checks and skips the rows with errors. The reason beside Import gives the count of skipped rows. "Rows with errors" shows only those rows, and each cell with an error becomes a field in place.
- **Sample words.** The file is `contacts-2026.csv`, 18 KB, with 48 rows and 5 columns: Full name, E-mail, Phone, Company and Notes. Rows 7, 15 and 31 have errors. The names, the companies and the `.example` addresses are samples. The sketch has no brand, no logo and no personal data.
- **Template.** "Download a template" gives a sample CSV file with the column names. It shows a toast in the sketch.

## States

| # | State | What shows, and the next step | Motion into the state |
| --- | --- | --- | --- |
| 1 | `empty` | The page "Import contacts" with a drop zone, "Choose a file" and the hint "CSV, XLSX or TSV, up to 5,000 rows. The first row must have the column names.". Next: drag a file over the zone. | None. |
| 2 | `drag-over` | The zone gets a solid line and a fill and says "Drop to read the file". Next: drop the file. | Zone: border-color and background-color 150 ms, cubic-bezier(0.4, 0, 0.2, 1). measured. |
| 3 | `reject-type` | An error below the hint says that `contacts.pdf` is not a CSV or spreadsheet file. Next: choose another file. | None. |
| 4 | `reading` | The file row shows "Reading" with a percent and a progress bar. Next: the read ends (no click). | Progress fill: transform 300 ms, linear. measured. |
| 5 | `match-columns` | "Match the columns" shows the first 8 rows, with a field menu above each column. The Notes column has no field yet, so Import is disabled and the reason names the column. Next: choose a field or "Do not import" for Notes. | None. |
| 6 | `rows-with-errors` | The preview marks each cell with an error. The summary says 45 ready and 3 with errors. Next: choose "Rows with errors". | None. |
| 7 | `errors-only` | Only the 3 rows with errors show, and each cell with an error is a field with its error. Next: fix the email of row 7. | None. |
| 8 | `row-fixed` | Row 7 has a valid email, and a status line says "Row 7 fixed.". Next: click Import. | None. |
| 9 | `importing` | A progress row says "Importing contacts" with a count. Next: the import ends (no click). | Progress fill: transform 300 ms, linear. measured. |
| 10 | `import-failed` | An error says at which row the import stopped and how many contacts were imported. Retry imports the other rows. Next: click Retry. | None. |
| 11 | `imported` | A summary says how many contacts were imported and how many rows were skipped, with "Download skipped rows" and "Import another file". A toast gives the count. | None. |

## Steps with no picture

The prototype is drawn, so no state has a recorded picture. The drop zone and the progress bar follow `data/file-field`.

## Motion notes

- The durations come from the measured transitions of the drop zone and the progress fill of `data/file-field`. Each other change is at once.
- With reduced motion, the zone and the bar change at once.

## Layout by width

- The page is at most 960 px wide. The preview table scrolls sideways in its own box.
- Below 440 px, the page has less padding, the file icon is hidden, and the progress bar takes the full width of the file row.

## Controls that work in place

- The zone and "Choose a file" open the file picker. Enter or Space on the zone also opens it. "Replace file" chooses another file.
- Each field menu changes the match, and the summary and the reason follow.
- "All rows" and "Rows with errors" switch the rows of the preview.
- A fixed value is checked on Enter or when the field loses focus.
- "Download a template" and "Download skipped rows" show a toast.

## Checks

- `python3 scripts/check_library.py` passes for this folder.
- In the review rounds, the click tests and the check at 5 sizes found no fault. `capture.py compare` did not run, because Playwright for Python was not installed.
