# Product preview hero

Captured: 2026-12-01, recorded by an agent
Best for: a visitor of a public product page reads what one product does, sees its screen and starts with an email address.
Platforms: web
Row opens: no rows. The hero holds one form, and it holds no records.
Patterns: navigation/site-mega-menu
Related: `marketing/scene-hero` has a scene picture behind the text and no product screen. `marketing/split-product-hero` puts the text and the picture side by side. `account/email-code-signup` is the page that the form opens.

The title, the lead and one row of actions are in the middle. A large picture of the product screen is below them.

## States

- `default`: the title of 2 lines and 2 lines of lead in the middle. The row of actions is an email field with the main button inside its end, and a soft button beside it. A picture of the product screen follows. It is as wide as the text column, and its lower part fades out into the page. Opens on: page load.

## Transitions

- The hero has no transition. `transitions.json` is empty.

## Hard cases

- Narrow screen: the field takes the full width. The main button and the soft button share the next row. The picture keeps its ratio. The agent drew this, because the capture has no phone picture of this section.
- Dark form: some pages of the source put the text on a dark band and the picture across the edge of the band. The layout is the same.
- One button: some pages show the field with its button and no soft button.
- Empty address: the source shows no error state. The sketch shows a toast that asks for the address. The agent drew this.
- Missing picture: the picture keeps a fixed ratio, so the page does not move when it loads.
- Slow network and errors: the section loads with the page. The source shows no loading state and no error state.

## Notes

- Show a real screen of the product, at a size at which its main parts can be read.
- Keep the fade at the foot of the picture. It tells the visitor that the page goes on.
- The source shows a strip with a legal notice over the picture. It belongs to the source, and the sketch leaves it out.
- The sketch has 2 parts that the kit lacks: `sketch-input-group` in the forms `pill` and `stack`, and `sketch-button soft` with `pill`.
- The words, the names and the numbers are sample content. The pictures of the source are not in the sketch.
