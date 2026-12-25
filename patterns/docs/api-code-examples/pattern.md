# API code examples

Captured: 2026-12-01, recorded by an agent
Best for: a developer copies a request for one API operation in the language of the developer, and sees an example of the response.
Platforms: web
Row opens: no rows
Patterns: docs/api-endpoint-reference; docs/api-navigation; docs/docs-header
Related: `docs/help-center-home`, the home of the help center.

The code column of an API reference. A row of language buttons and a credentials field are above a request box and a response box.

## States

- `default`: one narrow column at the end of the page. A small label "Language" is above a row of 5 toggle buttons and a "more" button. Each toggle button has a mark above its name, and the chosen one has a frame. A small label "Credentials" is above one field frame, with the word "Bearer" before the field and a lock mark after it. A dark box holds the request. Its head is a menu button with the kind of the request. The code has line numbers. The foot has a copy button at the start and the "Try it!" button at the end. A light box holds the response. It has a head "Response", a line of help, the type of the content and one button for the example of the status 200. Opens on: a link of `docs/api-navigation`.
- `language`: the second language is chosen. The request box has a different name in its head, one line with an install command, and the code of that language. The response box shows the example: a status button and a copy button in its head, and the code with line numbers. Opens on: a language button. The example opens on: the example button of the response box.
- `copied`: the copy button of the request shows a check, and a screen reader hears "Request copied". The source shows no such state. The agent drew it, because the copy button must answer.

## Transitions

- The capture measured no transition of the code. `transitions.json` is empty.
- The raw record has one transition at the language step: the frame of a language button changes over 150 ms, cubic-bezier(0.16, 1, 0.3, 1). The sketch changes the frame at once.

## Hard cases

- No layout shift: the request box keeps the height of the longest request. In the source, the box is 2 lines taller for a language with an install line, and the response box moves down. The sketch keeps one height, so that the response box does not move.
- Long line: a line of code does not wrap. The code scrolls sideways in its own box, and the page does not.
- Languages: the pictures show the code of 2 languages. The agent wrote the code of the other 3.
- Marks: the source shows the mark of each language. A sketch has no brand marks, so the sketch draws one general mark for the shell and one for the others.
- Menus: the pictures do not show the menu of the request, the list of more languages, or the list of the example responses. The sketch names each in a toast.
- "Try it!": the capture did not send a request. The sketch names the result in a toast.
- Small icons: the source has a help icon after "Credentials" and an information icon after "Bearer". The pictures do not show what they open, and the sketch leaves them out.
- Loading: while the page loads, the request box is an empty dark box with a small spinner. The sketch does not draw this.
- Narrow screen: the column is below the page of the endpoint, at the full width. The agent drew this, because the capture has no phone picture of this page.
- Keyboard: each language button has `aria-pressed`. A box of code takes the focus, so that the arrow keys scroll it.
- Errors: the source shows no error state.

## Notes

- Keep the language row above the request, and the response directly below the request.
- Put the value of the credentials field and of each parameter into the request. The developer copies a request that is ready.
- Never show a real token in the field or in the code.
- The sketch has 4 parts that the kit lacks: `sketch-toggle` in the form `stacked`, `sketch-input-group` with a `sketch-addon` before and after the field, `sketch-icon-button quiet` and `sketch-dot`. It adds the glyphs `terminal`, `code`, `lock-open` and `more-vertical`.
- The words, the names and the code are sample content.
