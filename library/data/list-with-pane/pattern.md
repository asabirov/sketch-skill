# List with pane

Captured: 2026-12-01, recorded by an agent
Best for: a list of records where a person checks one record after the other in a pane, and keeps the place in the list.
Row opens: in a pane
Related: `data/filterable-list` has a list of tickets whose row opens this pane. `data/table-cell-edit` is a full table with an edit in the row. `settings/fact-rows` changes a fact in its row. `data/filter-bar` is the menu that Add filter opens. `communication/channel-thread-panel` opens a pane beside a list of messages. `data/catalog` opens one record in a dialog over the list.

## States

- `pane`: the plain pane of one record, alone. The head has 2 sides. The name and the number of the record are on the left. The status and the date of the last change are on the right. Below them are 3 text buttons in one row, the facts with the label on the left and the value on the right, and a note. Opens on: a click on a row of the list.
- `more-menu`: a menu with 3 actions, each with an icon: Rename, Duplicate and Archive. Opens on: More.

## Transitions

- The capture read no transition for the More menu. The menu opens at once.
- The move of the pane into the page is a part of each variation below.

## Hard cases

- Long record name: the name takes a second line, and the status stays at the top right.
- Record with no note: the pane says "No note." in the place of the note. The pane keeps its parts and their order.
- Narrow screen: the pane takes the full width, and the 3 actions stay in one row.

## Notes

- The pane is a plain box with square corners. It shows where the facts of a record go, and it shows no product.
- The head uses both sides. The words are on the left and the status is on the right, so the eye finds the status at the same place for each record.
- The 3 actions are text buttons without a border and without a fill. The pane has no loud part.
- The records, the names and the dates are samples. The owner chose the plain rows and the plain pane.
- An earlier record of this pattern showed the pane of one payments product, with a meter, a window for a limit and the controls of that product. The owner removed these parts. `analytics/usage-meter` keeps the meter, and `data/edit-dialog` keeps the window that changes one value.

## Variations

- `pane-pushes`: the pane stands beside the table. The table gets narrower and closes 3 columns.
- `pane-floats`: the pane floats over the right side of the list. The list does not move.

### `pane-pushes` — Pane beside the table
File: sketch-pane-pushes.html

Best for: a list where a person compares records and opens one record without leaving the others. The columns that close are the columns that the pane shows again.

Row opens: in a pane. The pane stands beside the table, and the table gets narrower.

Related: `data/filter-bar` is the menu that Add filter opens. `settings/members-list` lists people, and its row opens the page of the person.

#### States

- `pane-pushes-list`: the title, an Add filter button with the words "No filters applied" after a thin line, and the table. Each row is one record: its number, its name, its owner, its status and the date of its last change. Opens on: the address of the page.
- `pane-pushes-row-open`: the full row has a fill, from the number to the end of the table. A small arrow stands between the table and the pane, on the line of the row. The table is narrower and shows only the number and the name. The pane stands beside the table and has a close button. Opens on: a click on a row.

#### Transitions

- `pane-pushes-list` to `pane-pushes-row-open`. Trigger: click on a row. Moves: the pane goes from clear to solid and moves into place. 350 ms, ease. Measured.
- `pane-pushes-list` to `pane-pushes-row-open`. Trigger: the same click. Moves: the table changes its width, and the 3 last columns close with `max-width`, `opacity` and `padding`. 350 ms, ease. Measured. The number, the name, the rows and each part above the table keep their place.
- `pane-pushes-row-open` to `pane-pushes-list`. Trigger: click on the open row, the close button, or Escape. Moves: the same parts, back. 350 ms, ease. Estimated, the recorder did not run on the close.
- `pane-pushes-row-open` to `pane-pushes-row-open`. Trigger: click on another row. Moves: nothing. The fill and the arrow change row at once, and the pane shows the other record. The pane does not close between the two.

#### Hard Cases

- Narrow screen: the source has no phone layout. Below 800 px, the open record takes the place of the table, because the table and the pane do not fit side by side. There the pane only fades in. Below 900 px, the table has no Updated column, and below 700 px it has no Status column. On a phone, the owner stands on a second line below the name.
- Long record name: on a wide screen the name stays on one line, and the second column takes the free room.
- Filter with no result: the source keeps the table header and shows one line of text. The sketch does not draw it.
- Escape with the More menu open: the key closes the menu first. A second press closes the pane.

#### Notes

- The list stays in view while a record is open. A person can go from record to record with one click each, and compare the records.
- The columns that close are the columns that the pane shows again. No fact is lost when the pane opens.
- The address of the page changes to the open record, so a person can share a link to one record.
- The sketch draws the filter as one button. The filter menu, with a list of fields on the left and the choices on the right, is `data/filter-bar`.
- A click moves only the parts that the capture shows: the pane, the width of the table and the 3 columns that close.
- The first column has one width, and the second column takes the free room. This keeps the number and the name in place at each width of the table.
- Drawn by the agent, with the reason: the close button of the pane, because a phone needs a way back. The records are samples.
- The owner removed the parts of one payments product from this variation: the banner, the second tab, the button that makes a record, and the groups by person.

### `pane-floats` — Pane over the list
File: sketch-pane-floats.html

Best for: a long list where a person checks one record after the other, adds a note or a file, and keeps the place in the list.

Row opens: in a pane. The pane floats over the right side of the list.

Related: `data/table-cell-edit` is the full table with an edit in the row. `communication/channel-thread-panel` opens a pane beside a list of messages. `data/catalog` opens one record in a dialog over the list.

#### States

- `pane-floats-list`: the list of records, with no pane. Opens on: the address of the page.
- `pane-floats-detail-open`: a pane floats over the right side of the list. Its head has the name of the record and a close button. Its body has the facts of the record with the label on the left and the value on the right, the notes and the attachments. Its foot has a comment field with a hint, and 3 icon buttons: copy the link, flag and more. The open row keeps a wash. Opens on: a click on a row.
- `pane-floats-detail-second`: the pane shows a second record. The wash moves to its row. The pane stays open. Opens on: a click on another row while the pane is open.

#### Transitions

- `pane-floats-list` to `pane-floats-detail-open`. Trigger: a click on a row. Moves: the pane fades in and moves to its place (opacity, transform). 150 ms, cubic-bezier(0.16, 1, 0.3, 1). measured duration and easing. The start place is estimated: 16 px to the right. A helper animation of 400 ms, steps(1, start), runs with it. The recorder does not say what it changes, so the sketch does not play it.
- `pane-floats-detail-open` to `pane-floats-detail-second`. Trigger: a click on another row. Moves: nothing. The content changes at once. estimated.
- In `pane-floats-detail-second`, while the page scrolls. Trigger: scroll. Moves: the pane moves up to stay near the top edge of the screen (top). 150 ms, cubic-bezier(0.16, 1, 0.3, 1). measured.

#### Hard Cases

- No note, no file: each field shows empty and ready for input. The pane keeps the same order for each record.
- Long record name: it wraps in the head of the pane.
- A pane taller than the screen: the body of the pane scrolls on its own. The head and the foot stay.
- Narrow screen: at 390 px the pane takes the width of the screen and covers the list. The close button returns to the list.
- Share: the address changes to the id of the open record, so a link opens the same pane.

#### Notes

- The pane floats over the list and does not push it. The columns of the list do not move when the pane opens.
- A click on the next row changes the pane and does not close it. A person steps through many records with one click for each.
- The pane is the new component `sketch-drawer`, with `sketch-drawer-head`, `sketch-drawer-body` and `sketch-drawer-foot`. Use it for each record that opens over the side of a list. New glyph: `flag`.
- The owner removed the parts of one payments product from this variation: the amount, the path of the money, the method and the category.
