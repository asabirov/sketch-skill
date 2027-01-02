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

- The states `default` and `single-action` have no transition. `transitions.json` has records only for the variations `split` and `banner`.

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

- This variation has no transition. `transitions.json` has no record for it.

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

### `centered` — Centered offer
File: sketch-centered.html

Best for: a visitor at the end of a public product page starts a free trial or talks to the sales team.

Row opens: no rows. The section holds actions, and it holds no records.

Related: `marketing/alternating-feature-bands` holds the features of a product page. This variation is the last section of such a page.

#### States

- `centered-default`: one frame. A title, one line of lead, and 2 buttons in one row, all in the middle. The main button is solid and has an arrow after its words. The second button has an outline. Below the buttons, 4 small faces that overlap and one quiet line, "No credit card required". Opens on: scroll to the end of the page.
- `centered-long-text`: the title is a long sentence and goes to 2 lines. Each button has long words, and the 2 buttons keep one row in a frame that is 760 px wide. In a narrower frame the 2 buttons stack, and a button whose words do not fit in one line gets a second line. The source shows no long text. Opens on: long words.
- `centered-narrow`: the frame is 360 px wide. The title is smaller. The 2 buttons stay in one row while they fit. The source shows no narrow frame. Opens on: a narrow screen.
- `centered-hover`: the main button has a lighter fill. The source shows no hover. Opens on: the pointer on the main button.
- `centered-focus`: the main button has the focus outline of the kit. The source shows no focus. Opens on: Tab to the main button.
- `centered-pressed`: the main button has a lighter fill and sits 1 px lower. The source shows no press. Opens on: a press on the main button.

#### Transitions

- This variation has no transition. `transitions.json` has no record for it.

#### Hard Cases

- Long text: the `centered-long-text` state.
- Narrow screen: the `centered-narrow` state.
- Hover and focus: the `centered-hover` and `centered-focus` states.
- Empty, error, loading and slow network: the section loads with the page, and each button opens a different page. The owner chose no such state for this record.
- One solid button: only the main action is solid.

#### Notes

- The line of proof is below the buttons, so it answers the last doubt before the click.
- The base state `single-action` is a filled band with one button. This variation has 2 buttons and a line of proof.
- The faces are decoration. A screen reader does not read them.
- The trial time and the promise are sample content. A product writes its own.

### `split` — Split offer with a setup card
File: sketch-split.html

Best for: a visitor at the end of a public product page sees how fast the start is, and creates a workspace or books a demo.

Row opens: no rows. The section holds actions, and it holds no records.

Related: `marketing/split-product-hero` has the same 2 columns at the start of a page, with a picture of the product.

#### States

- `split-default`: one frame with 2 columns. At the left, a title, one line of lead, 3 short lines with a check each, and 2 buttons in one row. The main button is solid and has an arrow. The second button has an outline. At the right, a small filled card with the label "Example" shows a workspace setup. Its words are smaller than the words of the offer. Its head has a square mark, a name and the status "Setting up". A thin bar is below the head. 3 steps follow, and the step in work has a wash. The steps finish one by one. Then each step has a check, the last step shows 4 small faces, the bar is full, and the status says "Ready". Opens on: scroll to the end of the page.
- `split-long-text`: the title is a long sentence and goes to 4 lines. Each button has long words, and the 2 buttons stack. The card stays at the centre of the height. The source shows no long text. Opens on: long words.
- `split-narrow`: the frame is 360 px wide. The card goes below the text, in the middle, and keeps its small size. The source shows no narrow frame. Opens on: a frame that is less than 640 px wide.
- `split-hover`: the main button has a lighter fill. The source shows no hover. Opens on: the pointer on the main button.
- `split-focus`: the main button has the focus outline of the kit. The source shows no focus. Opens on: Tab to the main button.
- `split-pressed`: the main button has a lighter fill and sits 1 px lower. The source shows no press. Opens on: a press on the main button.

#### Transitions

- In `split-default`. Trigger: the section shows. Moves: a step finishes in each 500 ms, and its check shows at once. The bar grows to the part that is done (width). 400 ms, ease. estimated from a 10 fps recording. After 1500 ms the status changes to "Ready" at once.
- With reduced motion, the card shows its finished form at once.

#### Hard Cases

- Long text: the `split-long-text` state.
- Narrow screen: the `split-narrow` state.
- Hover and focus: the `split-hover` and `split-focus` states.
- Empty, error, loading and slow network: the section loads with the page. The owner chose no such state for this record.
- The card is a picture of the product, not a control. It takes no click and no focus. A screen reader reads it as one picture with the name "Example of a workspace setup".
- A card that looks like the app: the label "Example", the small words and the small size show that it is a sample. A person does not look for these steps in the product.
- The setup plays one time. Each other state shows the finished card.

#### Notes

- The card shows the result of the main button before the click. Keep its steps to 3.
- The 3 lines with a check answer the common doubts. Keep each line short.
- The square mark and the name in the card are placeholders for the company of the visitor.
- The words are sample content.

### `banner` — Announcement banner
File: sketch-banner.html

Best for: a visitor or a member sees one piece of product news at the top of a page, and opens it or closes it.

Row opens: no rows. The band holds actions, and it holds no records.

Related: `notices/inline-notice` gives a fact about the page itself, and it has no main button.

#### States

- `banner-default`: one thin band above the page. At the left, a bold title and one quiet line below it. At the right, the main button with an arrow and a close button with an icon. Opens on: the page, when the person has not closed the band.
- `banner-long-text`: the title and the line are long, and each goes to a second line. The button keeps its words in one line while they fit, and the band gets taller. The source shows no long text. Opens on: long words.
- `banner-narrow`: the band is 360 px wide. The text takes the full width, and the 2 buttons go below it. The source shows no narrow band. Opens on: a band that is less than 520 px wide.
- `banner-hover`: the main button has a lighter fill. The source shows no hover. Opens on: the pointer on the main button.
- `banner-focus`: the main button has the focus outline of the kit. The source shows no focus. Opens on: Tab to the main button.
- `banner-pressed`: the main button has a lighter fill and sits 1 px lower. The source shows no press. Opens on: a press on the main button.
- `banner-dismissed`: the band is gone, and the page starts where the band was. The source shows the close button and no closed band. Opens on: a click on the close button.

#### Transitions

- `banner-default` to `banner-dismissed`. Trigger: a click on the close button. Moves: the band fades out (opacity). 150 ms, ease. estimated. Then the page moves up at once.
- With reduced motion, the band goes at once.

#### Hard Cases

- Long text: the `banner-long-text` state.
- Narrow screen: the `banner-narrow` state.
- Hover and focus: the `banner-hover` and `banner-focus` states.
- Closed band: it does not come back on the next page. The product keeps the choice of the person.
- Focus after the close: the focus goes to the first control of the page.
- Empty, error, loading and slow network: the band loads with the page. The owner chose no such state for this record.

#### Notes

- One band at a time. With 2 pieces of news, show the newer one.
- The close button has an accessible name, "Dismiss".
- The box below the band is a placeholder for the page.
- The words are sample content.
