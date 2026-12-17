# Paired service offer

Captured: 2026-12-01, recorded by an agent
Best for: a visitor of the page of an add-on product reads the offer of the add-on beside the base product that it needs.
Platforms: web
Row opens: no rows. The card holds 2 offers, and it holds no records.
Patterns: none
Related: `marketing/pricing-plan-columns` compares 3 plans with a switch for the billing period. `marketing/closing-call-to-action` ends a page with one action. `marketing/pricing-feature-matrix` lists each feature of each plan.

A title and a lead are above one card with 2 columns. The first column is the add-on, and the second column is the base product.

## States

- `default`: a title of 2 lines and 2 lines of lead at the start. One card follows, with a small label in capitals in its head. The card has 2 columns with a rule between them. The first column holds the name of the add-on, its price, one muted line, the main button at the full width of the column and a list of what it adds, with checks. The second column holds the name of the base product, its price, 2 muted lines, a soft button at the full width, a list of 9 links with icons and a small note. The foot of the card is one link at the full width with an arrow. Opens on: scroll to the section.

## Transitions

- The card has no transition. `transitions.json` is empty.

## Hard cases

- Narrow screen: the 2 columns stack inside the card, with the add-on first. The agent drew this, because the capture has no phone picture of this section.
- Second list: one page of the source adds a second list with the title "Add-ons" and small notes below the first list. The columns then have different heights, and each column starts at the top.
- One solid button: the add-on has the main button. The base product has a soft button.
- The links of the second column go to sections of the pricing page. In the sketch each link shows a toast.
- Slow network and errors: the section loads with the page. The source shows no loading state and no error state.

## Notes

- Keep the 2 offers in one card. The card says that the add-on and the base product go together.
- Keep the head of each column in the same order: name, price, one or 2 muted lines, button.
- The sketch has one part that the kit lacks: `sketch-button soft` with `pill`.
- The words, the names and the numbers are sample content. The pictures of the source are not in the sketch.
