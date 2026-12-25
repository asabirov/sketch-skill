# Feature card grid

Captured: 2026-12-01, recorded by an agent
Best for: a visitor of a public product page compares 4 to 6 areas of a product that have the same weight.
Platforms: web
Row opens: on the record's own page, in the second form. In the first form a card opens no page.
Patterns: none
Related: `data/fact-cards` is a grid of facts with no picture. `data/fact-cards#wide-grid` is a grid of records in an app. `marketing/benefit-summary-grid` is a grid with icons and no pictures.

A title is above a grid of cards with equal size. The source has 2 forms of this grid, and the sketch draws each form as one state. No control changes one form to the other.

## States

- `default`: the first form. A rule, then a title of 2 lines at the start. 4 cards follow, 2 in a row. A card is a large preview, a bold title and 2 lines of text. 2 previews have a round play button on their lower left corner. Opens on: scroll to the section.
- `link-cards`: the second form, from other pages of the source. A title in the middle. 6 filled cards follow, 3 in a row. A card is a small picture, a title, 3 lines of text and a round arrow button on its lower left corner. Opens on: scroll to the section on those pages.

## Transitions

- The grid has no transition. `transitions.json` is empty.
- The play button changes to a pause button at once.

## Hard cases

- Narrow screen: one card in a row. The agent drew this, because the capture has no phone picture of this section.
- Play: the round button starts the motion of its preview and changes to a pause button. The sketch changes only the button, because its preview is a still box.
- Uneven text: the cards of one row have the same height. In the second form the arrow button stays at the foot of the card.
- Odd number of cards: the last row is not full. Keep the cards at the start of the row.
- Slow network and errors: the section loads with the page. The source shows no loading state and no error state.

## Notes

- Use the first form for 4 areas that need a large preview. Use the second form for 6 links to pages of the product.
- In the second form, the arrow button is the link. The sketch gives it the name of its page.
- The sketch has 2 parts that the kit lacks: `sketch-media-button` and `sketch-icon-button soft`. It adds the glyphs `play` and `pause`.
- The words, the names and the numbers are sample content. The pictures and the logos of the source are not in the sketch.
