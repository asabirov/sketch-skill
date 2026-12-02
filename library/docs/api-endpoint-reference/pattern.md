# API endpoint reference

Captured: 2026-12-01, recorded by an agent
Best for: a developer reads what one API operation needs and what it returns, before the developer writes the call.
Row opens: no rows
Related: `docs/api-navigation` is the list that opens this page. `docs/api-code-examples` is the column of code beside this page. `marketing/question-accordion` opens an answer below its row in the same way.

The page of one API operation. It gives the address, the last requests, the parameters and the responses in one reading column.

## States

- `default`: a split button "Copy page" is at the top end. Then the title, and one line with the method, the address of the endpoint in a code font and a copy button. One line of text says what the operation does. A rule follows. "Recent requests" has a link to the sign-in at its end, and a small table with 3 columns. With no request, the table has one line of text and a count of the month below. "Path params" is a box with one parameter: its name, its type and "required" in one line, a line of text below, and a field at the end of the row. "Responses" is a box with one row for each status. The row of the status 200 is a button with a chevron at its end. The row of the status 404 has one line of text and no chevron. The date of the last change is below the box. Opens on: a link of `docs/api-navigation`.
- `schema-open`: the row of the status 200 is open, and its chevron points down. A small label "Response body" and a box are below the row. The box starts with the type "object". Each field is one row with its name, its type and "required". A field can have a line of text or a row of allowed values. The field with a list of objects holds a second box, with the type, a line of text and the fields of one object. Opens on: the row of the status 200.

## Transitions

- The capture measured no transition with a step on this page. `transitions.json` is empty.
- The raw record has one transition with no step: the chevron of a row turns over 300 ms, ease. The sketch uses it for the chevron. The body shows and hides at once.

## Hard cases

- Layout: the open body moves the rows below it down. The parts above the row do not move.
- First form: the picture of the page while it loads shows the row closed. The pictures of the loaded page show the row open. The capture does not prove which form a new page has.
- Loading: while the page loads, the table of the requests says "Retrieving recent requests…" and has a small spinner in its head row. The sketch does not draw this.
- Long address: the address scrolls in its own box. The source cuts a long address and shows a "more" button in the place of the copy button.
- Object in a field: the source shows the box of an object open. The pictures do not show if a reader can close it.
- Small icon after the title: the source has a small tag icon after the title. The pictures do not show what it does, and the sketch leaves it out.
- Copy menu: the pictures do not show the menu of the split button. The sketch names it in a toast.
- Narrow screen: the list of the endpoints is above the page, and the code examples are below it. The table scrolls in its own box. The agent drew this, because the capture has no phone picture of this page.
- Colour: the source gives each status a green or a red dot and writes "required" in red. The sketch has one ink: a filled dot or a hollow dot, and "required" in italics.
- Errors: the source shows no error state of the page.

## Notes

- Keep the name, the type and "required" of a field in one line. A developer scans the names first.
- Put the field for a parameter in the row of that parameter. The value goes into the code example at once.
- Keep the responses closed until the developer asks. A body can have 30 fields.
- The sketch has 4 parts that the kit lacks: `sketch-split-button`, `sketch-icon-button quiet`, `sketch-dot` and `sketch-link`. It adds the glyph `key`. The method is the `sketch-badge` of the kit at a small size.
- The words, the names and the code are sample content.
