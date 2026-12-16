# Option row cards

Captured: 2026-12-01, recorded by an agent
Best for: a page where a person chooses one of a few ways to do a task, and each way opens its own screen.
Row opens: on the screen of that choice. The whole row is one link.
Patterns: none
Related: `pickers/method-choice` uses these rows below an open card. `data/new-item` uses one row below the form of its variation form. Its variation steps has a row of the same form that opens in place, with a chevron that points down. `onboarding/path-choice-cards` shows 2 large cards side by side for a first choice. `navigation/action-row` is a row of buttons, not of cards.

## States

- `rows`: a list of 4 row cards with the same width. Each card has a glyph in a round wash at the left, a title, and a chevron at the right end. The first card has a badge after its title. The first 2 cards have a second line in a smaller size, and the last 2 have a title only, so those cards are less tall. Opens on: the page that offers the choices.
- `single`: one row card below a form. It leads to a related task. It has a glyph in a round wash, a title and a chevron. The form above it is a plain box. Opens on: the page of the form.

## Transitions

- A page to `rows`. Trigger: the page opens. Moves: nothing. measured. The recorder read no transition on a row.
- A row to its screen. Trigger: a click on any part of the row. Moves: the source capture did not click a row. The sketch shows a message. estimated.

## Hard cases

- A long title: the title and the second line wrap, and the chevron stays at the right end, in the middle of the height.
- A badge on a narrow screen: at 390 px the badge goes to the next line when the title is long.
- More than about 6 rows: a list of links or a table is easier to scan than a column of cards.
- A choice that the person cannot use: the source does not show it. A product keeps the row and says why it is off.
- Keyboard: each row is one stop. Enter opens it.
- Pointer: the sketch gives the row a wash on hover. The source capture has no hover picture.

## Notes

- The whole card is the link, so the target is as wide as the column. The chevron says that the row leads to another screen.
- The second line holds the one fact that the rows compare on, such as the time that each way takes.
- One badge marks the row that fits most people. More than one badge in a list makes each badge weaker.
- The glyph in a round wash gives each row a mark, but the title carries the meaning. A row is clear with no glyph.
- New components in this sketch: `sketch-row-card` and `sketch-disc`. New glyphs: `transfer`, `check-paper`, `sign` and `repeat`.
