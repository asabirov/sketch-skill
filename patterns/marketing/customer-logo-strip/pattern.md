# Customer logo strip

Captured: 2026-12-01, recorded by an agent
Best for: a visitor of a public page sees which companies use or back the product, in one glance.
Platforms: web
Row opens: no rows. The strip holds logos, and it holds no records and no links.
Patterns: none
Related: `marketing/trust-evidence-strip` gives the same proof with numbers. `marketing/press-card-grid` gives it with press articles.

A title in the middle is above one row of logos. The row is wider than the page, and the logos at its 2 ends fade out.

## States

- `default`: a title of at most 3 lines in the middle. One row of logos in one ink follows. About 6 logos are fully in view, and the logos at the 2 ends fade out. Opens on: scroll to the section.

## Transitions

- The capture measured no motion of the row. `transitions.json` is empty. The fade at the 2 ends shows that the row can move sideways, but no picture proves it. The sketch keeps the row still.

## Hard cases

- Narrow screen: the row keeps its one line and shows fewer logos. The agent drew this, because the capture has no phone picture of this section.
- Second form: one page of the source adds one line of lead below the title. The row is the same.
- Few logos: with fewer than 5 logos, the row does not reach the ends. Then leave out the fade.
- Missing logo: a logo that does not load leaves its place empty. Each logo keeps a fixed box, so the row does not move.
- Slow network and errors: the section loads with the page. The source shows no loading state and no error state.

## Notes

- Keep all logos in one ink and at one height. A logo in its own colours is louder than the title.
- The logos are not links in the source.
- Keep the title as the claim, with the number in it. The logos are the proof.
- The words, the names and the numbers are sample content. The pictures and the logos of the source are not in the sketch.
