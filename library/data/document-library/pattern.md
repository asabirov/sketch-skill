# Document library

Captured: 2026-12-01, recorded by an agent
Best for: a business product that makes many documents for a customer over the years, such as statements, tax forms, agreements and letters. The customer comes a few times a year to get one file fast.
Row opens: no rows. A row is one file, and the menu at its end downloads it. The agent chose it, because the capture did not press a row.
Related: `data/bulk-action-bar` is the bar for the ticked rows of a list. This page uses it for the download of many files. `data/catalog` is a catalog of records with a side list of kinds. This page holds files that the product made, and each row is a download. `settings/settings` is the settings page that holds this page.

## States

- `list`: the title, then a switch of separate groups with "All" chosen. The chosen group has a fill, a dark frame and dark words. Each other group has a thin outline and muted words. Below, 2 columns with a thin rule between them. The left column lists the kinds of document, and the first kind is chosen with a wash and bold words. The right column has the name of the kind, one line about it, and a link with a download icon that makes a custom file. Then 2 fields with a label above each, the year and the accounts. Then a table with a check box at the start of each row and in the head, the period of the document, a pale "New" badge on the newest files, the account, and a button with 3 vertical dots at the end. Opens on: the link of the settings.
- `group-chosen`: one group is chosen. The left column shows only the kinds of that group, and the first of them is open. Drawn by the agent, because the capture did not press a group. Opens on: a click on a group.
- `row-menu-open`: a menu below the button of one row has "Download PDF" and "Download CSV". Drawn by the agent, because the capture did not press the button. Opens on: the button with 3 dots.
- `selected`: 2 rows are ticked and have a wash. The check box of the head shows a half mark. A filled bar at the bottom of the list has the count, "Download" and a close button. Drawn by the agent after `data/bulk-action-bar`, because the capture ticks no row. Opens on: a tick in a row.
- `empty`: the chosen kind has no files. The right column has the name of the kind, one line that says when the first file comes, and no filters. Drawn by the agent, because the source pictures show no such state. Opens on: a kind with no files.

## Transitions

- `list` to `group-chosen`, and back. Trigger: a click on a group. Moves: the kinds and the table change at once. 0 ms, none. estimated. The capture did not press a group.
- `list` to `selected`, and back. Trigger: a tick in a row, the close button of the bar, or Escape. Moves: the bar shows and goes at once in the sketch. `data/bulk-action-bar` gives the motion of the bar. estimated.
- `list` to `row-menu-open`, and back. Trigger: a click on the button with 3 dots, a click outside, or Escape. Moves: the menu shows and goes at once. 0 ms, none. estimated.
- `list` to `empty`. Trigger: a click on a kind with no files. Moves: the right column changes at once. 0 ms, none. estimated.

## Hard cases

- Many years: the year filter starts at the current year. The table has one year at one time, so it stays short.
- More than one account: the account filter says how many are chosen, and each row names its account.
- A row with no file of its own: the row has no button with 3 dots, as some rows of the source. A tick still selects it.
- A file for a custom time: the link above the table opens a small form with 2 dates.
- Narrow screen: the kinds are a select field above the table. Each row is a block with the check box at its start and the button with 3 dots at its end, and a "Select all" check box is below the table.

## Notes

- The kinds are the words that an accountant uses in a request, such as "statements" and "tax forms". A person finds the kind from the e-mail that asked for the file.
- The newest files have the word "New". A person who comes each month sees what was added.
- The groups cut 12 kinds to 3 or 4. They are a help, and the full list works without them.
- Each control works in place in each state: the groups, the kinds, the check boxes, the bar and the menu of a row.
- What moves: a group or a kind changes the left list and the right column, and no part is below them. The bar for the ticked rows has its room below the table in each state, so a tick moves no part.
- Local components: `sketch-segmented light` is the switch of the groups. `sketch-badge soft` is the pale "New" badge. The glyph `more-vertical` is the 3 vertical dots. The kit has only horizontal dots.
- A kind that the sketch does not draw in full shows its name and one placeholder for the table.
- Parts of the source that the sketch leaves out: the kinds of document of the source's own trade and the names of its account kinds.
