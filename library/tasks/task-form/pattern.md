# New ticket form

Captured: 2026-12-01, recorded by an agent. The layout comes from frames of a public video. The motion values come from a record of a public form of the same product.
Best for: a customer portal of a support team, where a customer sends a new ticket with a subject, a description and a few fields that the team chose, and sees help articles before the customer sends it.
Row opens: no rows.
Related: `navigation/action-menu` opens this page. `data/filterable-list` is the page that the back link opens. `communication/support-widget` shows the same form in one narrow column. `communication/message-box` is a field for a message with an attach button and a send button. `tasks/task-form` is a form in steps.

## States

- `empty`: a back link, the logo and the name of the form stand above one column of fields. The name and the e-mail of the customer are filled, and the e-mail is off. The subject and the description are empty. The description is a plain text field, and one button below it attaches a file or an image. 2 fields open a list of values. The last field is for a page address, with a help text in its label. The button "Submit" has the width of the column and is off. A pale box at the right has 2 links to help articles. Opens on: a click on a row of `navigation/action-menu`.
- `articles-loading`: 3 grey lines stand in the place of the article links. Opens on: the load of the page.
- `field-focus`: the frame of the subject field is dark. Opens on: a click on the field, or the Tab key.
- `description-focus`: the frame of the description is dark. Opens on: a click in the description.
- `select-open`: a list stands at the field "Product". It has a search field with the focus, and one row for each value. Each value is a small tag. The first row has a wash. Opens on: a click on the field.
- `ready`: each field with a star has a value, and the button is on. The chosen product shows as a tag in its field. Opens on: the last value that the form needs.

## Transitions

- `empty` to `field-focus`. Trigger: a click on a text field. Moves: the frame of the field gets dark (border-color). 100 ms, cubic-bezier(0.4, 0, 0.2, 1). measured. The same value plays when the focus leaves the field.
- `field-focus` to `description-focus`. Trigger: a click in the description. Moves: the frame of the description gets dark (border-color). 75 ms, cubic-bezier(0.4, 0, 0.2, 1). measured.
- `empty` to `select-open`. Trigger: a click on a field with a list. Moves: the list goes from clear to solid (opacity, filter). 100 ms, ease-out. measured duration and easing. The start value of the filter is not known, and the sketch starts at a blur of 2 px. A row under the pointer gets its wash (background-color). 100 ms, ease. measured.
- `select-open` to `empty`. Trigger: Escape, a click on a value, or a click out of the list. Moves: the list goes from solid to clear (opacity, filter). 100 ms, ease-out. measured. The list stays in the page for 110 ms (display). measured.
- `articles-loading` to `empty`. Trigger: the articles arrive. Moves: nothing. The links take the place of the grey lines at once. The source shows the grey lines for about 270 ms. This is a load time. estimated from frames of a 1920 by 1080 video at 30 frames in a second.

The capture script read each measured value from the live form at 1280 by 900 px. It pressed and pointed only, and typed nothing. The source has one more value that the sketch does not play: the list changes the property `overlay` in 100 ms when it closes. The list of the sketch is not in the top layer, so this property does nothing there.

## Hard cases

- A field with no value at "Submit": not known. The capture sent no form, so it shows no error text.
- After "Submit": not known, for the same reason. The button of the sketch shows a short message.
- A search with no match: the capture typed nothing. The sketch shows one line, "No value matches the search."
- A field that is not needed: its label says so in brackets, and it has no star.
- A long list of values: the search field stays above the values.
- Narrow screen: the box of articles moves below the form. The video is 1920 px wide, so this is the choice of the agent. The narrow form of `communication/support-widget` shows the same fields in one column.

## Notes

- The form fills the name and the e-mail from the account. The e-mail is off, so a ticket always belongs to the account that sent it.
- A star after the label marks each field that the form needs. The label of a field that is not needed says what to do when the customer is not sure.
- The articles stand beside the form, not before it. A customer can read an answer and send no ticket.
- The page of the video and the live form show the same controls with small differences. The field with a list has the placeholder "Search" in the video, and a chevron on the live form. The sketch draws the live form, because the record shows its open list. The live form has a language switch at the top right. The sketch leaves it out.
- Drawn by the agent, because the capture typed nothing and chose no value: the state `ready`, the value as a tag in its field, and the line for a search with no match. The source shows a pale "Submit" on the empty form, and the agent reads this as off.
- The description of the source has a row of tools inside its frame: 6 format tools, emoji and attach. The owner decided that the pattern needs no format tools and keeps only attach. So the sketch draws the text area of the kit and one button "Attach" below it. The button shows a short message.
- The button "Attach" takes a file or an image. In the source it is a paperclip with no words, at the left below the text. The words are the choice of the agent.
- Left out, because only the source has it: the foot line with the logo of the vendor.
- Local components: `sketch-combobox` with `sketch-combobox-list`, `sketch-skeleton`, `sketch-link`. Glyphs: `paperclip`, `document`.

## Variations

- `with-help`: the states of the variation `with-help`.
- `groups`: the states of the variation `groups`.
- `short`: the states of the variation `short`.
