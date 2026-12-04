# CSV import

Best for: a person brings many records into a product from a CSV or spreadsheet file, such as contacts, products or members, and checks them before the import. The prototype shows the whole import, from the choice of the file to the column match, the fix of the rows with errors, and the import.
Sides: 1. The importer side has 11 states.
Related: `data/file-field`, the pattern of the drop zone and the progress bar. `data/table-cell-edit`, a table whose cell becomes a field in place.

A prototype is a whole run of one task, with one sketch for each side. Each state is one picture or one step between pictures. Use a prototype to review the order of the steps and what each side sees at each step. Use a pattern to draw one part of a page, and a template to draw one whole page.

This prototype is drawn, not recorded from one app. The owner asked to keep the import as a prototype and not as a library pattern, because it is a whole flow.

## Sides

| Side | Sketch | Record | States |
| --- | --- | --- | ---: |
| The importer brings contacts in from a file | `importer.html` | `importer.md` | 11 |

The sketch is one page. It opens on its first state, and the address `#state-id` shows any other state. The record of the side holds its decisions, the motion of each state, the controls that work, the layout at each width and the checks.

## Importer side states

1. `empty`
2. `drag-over`
3. `reject-type`
4. `reading`
5. `match-columns`
6. `rows-with-errors`
7. `errors-only`
8. `row-fixed`
9. `importing`
10. `import-failed`
11. `imported`
