# Edit dialog

Captured: 2026-12-02, recorded by an agent from the records of `settings/fact-rows`, `settings/rule-list` and `data/list-with-pane`. The agent read no new page.
Best for: a small window that changes one value, with one field, Cancel, Save and one error line.
Row opens: no rows. The Edit button of one value opens the window over the page.
Related: `settings/fact-rows` and `settings/rule-list` open this window from a row. `data/list-with-pane` changes a limit in the same window. `tasks/task-form` is a form with more than one field.

## States

- `open`: a small window over the page. Its title is the name of the value. Below it are one field with the saved value, the room of one error line, and Cancel and Save at the right. Save is the filled button. The row behind the window shows the name, the saved value and the Edit button. No row moves. Opens on: the Edit button of a value.
- `error`: the window stays open. The field has a thick frame, and one line below it says what is wrong. Cancel and Save keep their places. Opens on: Save with an empty value.
- `saved`: the window is closed, the row shows the new value, and a short message says "Saved". Opens on: Save with a valid value, or Enter in the field.

The 3 source records draw these states, and each says that its capture did not press Edit. So no state here comes from a page.

## Transitions

- The row to `open`, and back. Trigger: a click on Edit, Cancel or Escape. Moves: the window shows and goes at once, and the focus goes to the field and back to Edit. 0 ms, none. estimated.
- In `open`. Trigger: the focus goes to the field. Moves: the focus line of the field changes (outline-color). 80 ms, linear. measured, in the record of `data/list-with-pane` for the field of its limit window.
- `open` to `error`. Trigger: a click on Save, or Enter, with an empty value. Moves: the error line shows at once in its room, and no part moves. 0 ms, none. estimated.
- `error` to `open`. Trigger: the first character in the field. Moves: the error line goes at once. 0 ms, none. estimated.
- `open` to `saved`. Trigger: a click on Save, or Enter, with a valid value. Moves: the window closes, and the value of the row changes at once. 0 ms, none. estimated.

## Hard cases

- One value in each window: Save keeps one value. A page with 5 values has no "Save all" button, so one error cannot lose 5 changes.
- No change: Save with the same value closes the window, and the row stays as it is.
- Failed save: not seen. The window stays open, and the error line says that the value is not saved.
- Long value: the field keeps one line and scrolls its text. The row wraps the value.
- A value that is on: a product can add one more button at the left, such as "Turn off". `settings/rule-list` does this.
- Keyboard: the focus starts in the field. Enter saves. Escape closes the window with no change. The focus returns to the Edit button.
- Narrow screen: the window keeps a margin of 16 px at each side, and the buttons stay on one line.
- Reduced motion: the focus line changes at once.

## Notes

- The field opens in a window and not in the row, so no row moves when a person edits.
- The error line has its room in each state. So the buttons do not jump when an error shows.
- The slot contract of this part is the 3 states `open`, `saved` and `error`. A part with these states can take its place.
- Drawn by the agent: the one row behind the window, with a sample name and value.
