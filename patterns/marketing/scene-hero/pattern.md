# Scene hero

Captured: 2026-12-01, recorded by an agent
Best for: a visitor of a public product page reads one promise and starts with an email address.
Platforms: web
Row opens: no rows. The hero holds one form, and it holds no records.
Patterns: navigation/site-mega-menu
Related: `account/email-code-signup` is the page that the form opens. `account/waitlist` takes an email address when the product is not open yet. `marketing/product-preview-hero` shows the product in place of a scene.

A scene picture fills the first screen behind the header. The title, 2 lines of lead and one row of actions are in the middle of its upper half.

## States

- `default`: the title, the lead and the row of actions. The row is an email field with the main button inside its end, and a soft button beside it. Opens on: page load, Escape, or when the focus leaves the field.
- `field-focus`: a small note opens under the field. It holds 2 lines about email from the company and one "Opt out" checkbox. Opens on: focus in the email field.

## Transitions

- `default` to `field-focus`. Trigger: focus in the email field. Moves: the note fades in. opacity, 150 ms, cubic-bezier(0.4, 0, 0.2, 1). measured.
- `field-focus` to `default`. The sketch hides the note at once. The capture did not record this direction.

## Hard cases

- Narrow screen: the field takes the full width. The main button and the soft button share the next row. The capture of the phone header shows this layout. The note opens below the buttons, so that it covers no control. The agent drew this place of the note.
- No layout shift: the note is over the picture. It moves no part of the page.
- Typed address: the note stays open while the visitor types. The source shows this in the capture with a typed address.
- Empty address: the source shows no error state. The sketch shows a toast that asks for the address. The agent drew this.
- Keyboard: Tab goes from the field to the main button, then to the checkbox. Escape closes the note.
- Reduced motion: the note shows at once.
- Slow network and errors: the source shows no loading state and no error state of the form.

## Notes

- Keep one title, one lead of 2 lines and one row of actions. The scene carries the mood, so the text stays short.
- Keep the main button inside the field on a wide screen. The field and the button read as one control.
- The sketch has 3 parts that the kit lacks: `sketch-input-group` in the forms `pill` and `stack`, and `sketch-button soft` with `pill`.
- The source shows a strip with a legal notice over the foot of the scene. It belongs to the source, and the sketch leaves it out.
- Other pages of the source use this hero with a different scene and a different second button.
- The words are sample content. The scene of the source is not in the sketch.
