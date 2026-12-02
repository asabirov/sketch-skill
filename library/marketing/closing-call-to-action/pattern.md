# Closing call to action

Captured: 2026-12-01, recorded by an agent
Best for: a visitor at the end of a public product page starts with the product or talks to a person.
Row opens: no rows. The section holds actions, and it holds no records.
Related: `marketing/scene-hero` has the same main action at the start of the page. `marketing/closing-call-to-action` is 2 cards with one contact action each. `navigation/site-directory-footer` follows this section.

The last section before the footer repeats the main action of the page. The source has 2 forms of it, and the sketch draws each form as one state. No control changes one form to the other.

## States

- `default`: the first form, from the home page. A title of 2 lines in the middle. The main button and a soft button with an arrow up and right follow in one row. 2 filled cards are below, side by side. A card is a title, one line of text and a soft button. Opens on: scroll to the end of the page.
- `single-action`: the second form, from the product pages. A filled band at the full width holds a title, 2 lines of lead and one main button, all in the middle. Opens on: scroll to the end of those pages.

## Transitions

- The section has no transition. `transitions.json` is empty.

## Hard cases

- Narrow screen: the 2 cards stack. The 2 buttons stay in one row while they fit. The agent drew this, because the capture has no phone picture of this section.
- One solid button: only the main action is solid. Each other button is soft.
- New tab: the button that opens the demo shows the arrow up and right.
- Slow network and errors: the section loads with the page. The source shows no loading state and no error state.

## Notes

- Use the same words on the main button as in the hero of the page.
- In the first form, the 2 cards are for the visitor who is not ready to start. Give each card one action.
- The sketch has one part that the kit lacks: `sketch-button soft` with `pill`. It adds the glyph `arrow-up-right`.
- The words are sample content.

## Variations

- `start-or-talk`: the states of the variation `start-or-talk`.
- `route-cards`: the states of the variation `route-cards`.
