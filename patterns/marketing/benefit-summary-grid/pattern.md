# Benefit summary grid

Captured: 2026-12-01, recorded by an agent
Best for: a visitor of a public product page reads 4 to 6 short benefits of a service before the long sections.
Platforms: web
Row opens: no rows. The grid holds benefits, and it holds no records and no links.
Patterns: none
Related: `data/fact-cards` shows facts of a record in an app. `marketing/feature-card-grid` is a grid with pictures. `marketing/alternating-feature-bands` follows this grid with the long sections.

A title and one small button are above a grid of short benefits. Each benefit is an icon, a bold title and a short text.

## States

- `default`: a title of 2 lines in the middle, then a small soft button with an arrow up and right. 6 cells follow, 3 in a row. A cell is a line icon, a bold title and one or 2 lines of muted text, all in the middle. The cells have no box and no rule. Opens on: scroll to the section.

## Transitions

- The grid has no transition. `transitions.json` is empty.

## Hard cases

- Narrow screen: 2 cells in a row. The agent drew this, because the capture has no phone picture of this section.
- Second form: one page of the source puts 4 cells, 2 in a row, below a wide preview. The cells are the same.
- Uneven text: the cells of one row start on one line. A longer text makes only its row taller.
- No button: some pages of the source show the grid with no button below the title.
- Slow network and errors: the section loads with the page. The source shows no loading state and no error state.

## Notes

- Keep the title of a cell to 4 words and its text to 2 lines. The long text is in the sections that follow.
- Use one icon set at one size. An icon is in the ink of the text, with no circle and no tile behind it.
- The sketch has one part that the kit lacks: `sketch-button soft` with `pill` and a small size. It adds the glyph `arrow-up-right`.
- The words are sample content. The icons are from the kit, not from the source.
