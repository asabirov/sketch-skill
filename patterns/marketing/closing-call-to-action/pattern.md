# Closing call to action

Captured: 2026-12-01, recorded by an agent
Best for: a visitor at the end of a public product page starts with the product or talks to a person.
Platforms: web
Row opens: no rows. The section holds actions, and it holds no records.
Patterns: none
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

- `start-or-talk`: the states `default` and `single-action` above. File: sketch.html.

### `route-cards` — Contact route cards
File: sketch-route-cards.html

Best for: a visitor of a company page chooses the right team for a question and writes to it.

Row opens: no rows. Each card holds one action, and the section holds no records.

Related: `marketing/closing-call-to-action` ends a product page with the main action. `communication/message-box` is the box in which a member writes a message in an app.

#### States

- `route-cards-default`: a title and one line of lead in the middle. 2 filled cards follow side by side. A card is a title, one line of text and a small soft button at its lower left corner. The 2 buttons have the same words. Opens on: scroll to the section.

#### Transitions

- The section has no transition. `transitions.json` is empty.

#### Hard Cases

- Narrow screen: the 2 cards stack. The agent drew this, because the capture has no phone picture of this section.
- Same words on 2 buttons: the title of the card tells the 2 buttons apart. For a screen reader, give each button a name with its team.
- The button opens the mail program of the visitor. The source shows no form and no sent state.
- Slow network and errors: the section loads with the page. The source shows no loading state and no error state.

#### Notes

- Keep to 2 or 3 cards. With more teams, use a form with a subject field.
- No button is solid, because no route is the main one.
- The sketch has one part that the kit lacks: `sketch-button soft` with `pill` and a small size.
- The words are sample content.
