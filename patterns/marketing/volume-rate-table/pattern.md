# Volume rate table

Captured: 2026-12-01, recorded by an agent
Best for: a visitor of a public product page finds the rate for the size of the company and for one of 3 options.
Platforms: web
Row opens: no rows. A row holds one band of volume and its rates, and it opens nothing.
Patterns: none
Related: `data/leaderboard#sort-heads` is a table with heads that sort. `data/table-pager` is a table of records with pages. `marketing/pricing-feature-matrix` compares features, not rates.

A title and a small button are above a table of rates. The rows are bands of volume, and the columns are options.

## States

- `default`: a title, one line of lead and a small soft button in the middle. A caption at the start is above the table. The table has 4 columns. The first column holds 6 bands of volume, from the largest to the smallest. Each other column is one option, with its name and one muted line in its head. The row of the largest band shows "Contact us" in each cell. One cell of the last row is empty. A rule is below each row. A note with a star is below the table. Opens on: scroll to the section.

## Transitions

- The table has no transition. `transitions.json` is empty.

## Hard cases

- Narrow screen: the table keeps its 4 columns and scrolls sideways inside its own box. The page does not scroll sideways. The sketch does not use the stacked rows of the kit table, because a rate has no meaning without its column. The agent drew this, because the capture has no phone picture of this section.
- Empty cell: an option that has no rate for a band leaves the cell empty. The source shows this in the last row.
- No rate for the largest band: the cell holds words, not a number. In the source the words are plain text.
- Note marks: a head with a star has its note below the table.
- Keyboard: the box of the table takes the focus, so that the arrow keys scroll it.
- Slow network and errors: the section loads with the page. The source shows no loading state and no error state.

## Notes

- Order the bands from the largest to the smallest, as the source does.
- Keep the numbers in one form, with the same count of digits after the point.
- The table has no fill and no vertical rules. A thin rule is below each row.
- The sketch has one part that the kit lacks: `sketch-button soft` with `pill` and a small size.
- The words, the names and the numbers are sample content. The pictures of the source are not in the sketch.
