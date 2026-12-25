# Press card grid

Captured: 2026-12-01, recorded by an agent
Best for: a visitor of a public page reads what the press says about a company and opens an article.
Platforms: web
Row opens: on the record's own page. A card opens the article on the site of its publication, in a new tab.
Patterns: none
Related: `marketing/article-card-carousel` is a row of the company's own articles. `marketing/customer-logo-strip` shows logos with no link. `data/fact-cards#card-strips` is a row of cards that scrolls sideways.

A title is above a grid of filled cards, one for each article. The source has 2 forms of this grid, and the sketch draws each form as one state. No control changes one form to the other.

## States

- `default`: the first form. A rule, then a title at the start. 3 filled cards follow in one row. A card is the logo of the publication, the headline and a round arrow button on its lower left corner. Opens on: scroll to the section.
- `quote-cards`: the second form, from the company page of the source. A title in the middle. 6 filled cards follow, 3 in a row. A card is the name of the publication as its title, a short quote and a small soft button with an arrow up and right. Opens on: scroll to the section on that page.

## Transitions

- The grid has no transition. `transitions.json` is empty.

## Hard cases

- Narrow screen: one card in a row. The agent drew this, because the capture has no phone picture of this section.
- Uneven text: the cards of one row have the same height. The button stays at the foot of the card.
- New tab: an article opens on a different site. The second form shows this with the arrow up and right. The first form shows a plain arrow.
- Missing logo: the logo keeps a fixed box, so the headline does not move.
- Slow network and errors: the section loads with the page. The source shows no loading state and no error state.

## Notes

- Keep the headline or the quote as the publication wrote it. Keep a quote to 4 lines.
- Keep the cards in one ink. A logo in its own colours is louder than the headline.
- The sketch has 3 parts that the kit lacks: `sketch-icon-button soft`, and `sketch-button soft` with `pill` and a small size. It adds the glyph `arrow-up-right`.
- The words, the names and the numbers are sample content. The pictures and the logos of the source are not in the sketch.
