# Split product hero

Captured: 2026-12-01, recorded by an agent
Best for: a visitor of the page of one add-on product reads its name and its promise beside one picture, and starts with an email address.
Platforms: web
Row opens: no rows. The hero holds one form, and it holds no records.
Patterns: navigation/site-mega-menu
Related: `marketing/product-preview-hero` puts the picture below the text. `marketing/scene-hero` has a scene picture behind the text. `account/email-code-signup` is the page that the form opens.

The hero is split in 2. The text and the form are in the first column, and one picture is in the second column.

## States

- `default`: the first column holds a small muted name of the product, a title of 2 lines and the email field at the full width of the column. The main button and a soft button are side by side below the field, each at half of its width. The second column holds one square picture of the product. Opens on: page load.

## Transitions

- The hero has no transition. `transitions.json` is empty.

## Hard cases

- Narrow screen: the columns stack, with the text first and the picture second. The agent drew this, because the capture has no phone picture of this section.
- The field is not joined with the button here. The column is too narrow for a field with a button inside it.
- Empty address: the source shows no error state. The sketch shows a toast that asks for the address. The agent drew this.
- Missing picture: the picture keeps a fixed ratio, so the page does not move when it loads.
- Slow network and errors: the section loads with the page. The source shows no loading state and no error state.

## Notes

- Keep the small name above the title. It tells the visitor which product of the family the page is about.
- Keep the text column short: a name, a title and the form. The source shows no lead in this hero.
- The source shows a strip with a legal notice and the cookie bar below the hero. The sketch leaves them out. The cookie bar is `notices/cookie-consent-bar`.
- The sketch has one part that the kit lacks: `sketch-button soft` with `pill`.
- The words, the names and the numbers are sample content. The pictures of the source are not in the sketch.
