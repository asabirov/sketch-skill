# Code block

Captured: 2026-12-31, recorded by the owner
Best for: a reader of docs or of a review sees the code of one file, sees which lines changed, and copies or downloads the file.
Platforms: web
Row opens: no rows
Layer: part
Patterns: none
Related: `docs/api-code-examples` is the code column of an API reference, with a choice of the language and an example of the response. This pattern is one box for one file.

One box with a head and the code of one file. The head names the file and holds the counts of the changed lines, a download button and a copy button.

## States

- `default`: the diff form. The head has a code mark and the name of the file at the left. At the right it has the count of the added lines, the count of the removed lines, a download button and a copy button. The code has 2 columns of line numbers, one for the old file and one for the new file, and a sign column. An added line has a plus, a wash and a full bar at the left edge. A removed line has a minus, a wash and a hatched bar. Opens on: a file with changed lines.
- `plain`: the same box with no diff. The code has one column of line numbers, and no sign, wash or bar. The head has no counts. Opens on: a file with no change to show, or a product that turns the diff off.
- `hover`: the copy button has a wash, and a tooltip above it says "Copy". Opens on: the pointer on the copy button.
- `copied`: the icon of the copy button is a check, and the tooltip says "Copied". After 1600 ms the button shows the copy icon again. A screen reader hears "Copied". Opens on: a click on the copy button.
- `empty`: the head with the name of the file, and 2 centred lines in the place of the code. The first line says that the file has no changes, and the second says that the file is the same as before. The 2 buttons are off. The source shows no empty state. Opens on: a file with no changed line, in a product that shows only the changes.
- `error`: 2 centred lines and the button "Retry" in the place of the code. The first line says that the file could not load, and the second says what to do. The 2 buttons of the head are off. The source shows no error state. Opens on: a failed read of the file.
- `loading`: the words "Loading file" and 5 quiet lines of different lengths in the place of the code. The 2 buttons of the head are off. The source shows no loading state. Opens on: a read of the file that runs, and "Retry" in the `error` state.
- `long-text`: the name of the file is a long path. It goes to a second line in the head, and the counts and the buttons keep their place. The source shows no long name. Opens on: a file with a long path.
- `narrow`: the box is 320 px wide. The head keeps each part. The code keeps its lines whole and scrolls sideways in its own box. The source shows no narrow box. Opens on: a narrow screen or a narrow column.
- `slow-network`: the code stays, and the head shows a turning mark and the word "Updating" before the counts. The source shows no such state. Opens on: a new read of the file with no answer yet.
- `focus`: the copy button has the focus outline of the kit, and the tooltip shows. The source shows no focus. Opens on: Tab to the copy button.
- `pressed`: the copy button has a darker fill and sits 1 px lower, and the tooltip shows. The source shows no press. Opens on: a press on the copy button.

## Transitions

- `default` to `hover`, and back. Trigger: the pointer moves on or off the copy button. Moves: the wash and the tooltip show and go at once. 0 ms, none. estimated.
- `hover` to `copied`. Trigger: a click on the copy button. Moves: the check fades in, in the place of the copy icon (cb_copied, opacity). 100 ms, cubic-bezier(0.35, 0, 0.5, 1). estimated from a 10 fps recording, so the error is about 100 ms. The tooltip changes its word at once.
- `copied` to `default`. Trigger: 1600 ms after the click. Moves: the copy icon and the word "Copy" come back at once. 0 ms, none. estimated. In the recording the check stays for about 1.5 s.
- `error` to `loading`. Trigger: the button "Retry". Moves: the quiet lines show at once. 0 ms, none. estimated. The source shows no such change.
- In `slow-network`. Trigger: time. Moves: the mark turns with the kit loop `sketch-spin`, 800 ms for one turn. It is no change between states, so `transitions.json` has no record for it.

## Hard cases

- Empty: the `empty` state. The head stays, so the reader sees which file is empty.
- Error: the `error` state. The message stands in the place of the code, with "Retry" below it.
- Loading: the `loading` state. The head shows the name of the file at once.
- Long text: the `long-text` state. A long path breaks at any character and goes to a second line.
- Long line: a line of code does not wrap. The code scrolls sideways in its own box, and the page does not. The box of the code takes the focus, so the arrow keys scroll it.
- Narrow screen: the `narrow` state.
- Slow network: the `slow-network` state. The old code stays in view until the new code arrives.
- Hover and focus: the `hover` and `focus` states. The tooltip shows for the pointer and for the keyboard.
- Meaning with no colour: an added line has a plus and a full bar, and a removed line has a minus and a hatched bar. The counts have an accessible name, "3 lines added, 1 line removed".
- Copy 2 times: the second click starts the 1600 ms again. A screen reader hears "Copied again", because it does not repeat the same words.

## Notes

- The file name, the counts and the 2 buttons are in one head line, so the code starts directly below it.
- The feedback of the copy is in the button itself. No message covers the code.
- The source colours the added lines green and the removed lines red. The sketch has one ink, so the bar and the sign carry the meaning.
- The source shows a download button and a copy button. The sketch names the download in a toast.
- The recording ends with a window that sells the component. It is not a part of the pattern.
- The code is sample content.
