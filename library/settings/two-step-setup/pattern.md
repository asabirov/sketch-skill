# Two-step sign-in setup

Captured: 2026-12-01, recorded by an agent
Best for: a product that holds money or private data, where a signed-in person turns on a second sign-in step with a code app: a check, a choice of method, a code to scan and a first code as the proof.
Row opens: no rows. A method has its action at the end of its row, and the row does not open.
Related: `settings/sign-in-methods` is the page with each sign-in method. `account/step-up-check` is the check before the setup, and it owns the code field. `account/two-step-sign-in` is the sign-in with the new method. `settings/recovery-codes` has the backup codes. `notices/inline-notice` is the advice box. `settings/passkey-setup` has the window of the device.

## States

- `off`: the group "Two-step sign-in" of the security page, with no method. It has a heading, one line that says what the second step is for, the advice box as a plain box, and a table with the columns of the capture: the method, the time added, the most recent use and the action. One row says that there is no method, and the last line has the add button. Drawn by the agent, because the account of the capture has methods. The row has the height of a method row.
- `check`: the check before a risky change, which `account/step-up-check` owns. The sketch shows a plain box with "Cancel" and "Confirm". The capture shows this window. Opens on: the add button.
- `choose-method`: a small window with 2 choices, each with one line that says what it is: a code app, or a security key. It has "Cancel" and "Continue". Drawn by the agent, because the capture stopped at the check. Opens on: "Confirm" in the check.
- `scan`: the same window shows a QR code for the code app, and a setup key for a person who cannot scan. The sketch draws a plain box in the place of the QR code and dots in the place of the key. It has "Back" and "Continue". Drawn by the agent, because no agent opens a QR code or a setup key. Opens on: "Continue" with the code app.
- `confirm-code`: the same window has one field for the 6-digit code of the code app. The sketch shows the field as a plain box, because `account/step-up-check` owns it. The title, the line, "Back" and "Turn on" are drawn by the agent. Opens on: "Continue" in `scan`.
- `wrong-code`: the plain box says that the field has a thicker frame and a line that says that the code is not correct. Opens on: "Turn on" with a wrong code. In the sketch, the first press of "Turn on" opens it.
- `on`: the table has a row for the code app with the time of now, and the add button says "Add another verification method". The table of the capture has this form. Opens on: "Turn on" with a correct code. In the sketch, "Turn on" in `wrong-code` opens it.

## Transitions

- `off` to `check`, and back. Trigger: a click on the add button, on "Cancel", or Escape. Moves: the window shows and goes at once. 0 ms, none. measured: the recorder found no transition of the window.
- `check` to `choose-method`, to `scan`, to `confirm-code`. Trigger: the main button of each step, or "Back". Moves: the parts of the window change at once. 0 ms, none. estimated. The capture did not go past the check.
- `confirm-code` to `wrong-code` or to `on`. Trigger: "Turn on". Moves: the error line shows at once, or the window goes and the row shows at once. 0 ms, none. estimated.

## Hard cases

- A wrong code: the field stays, and one line says what is wrong. The method is not on until a code is correct.
- A person who cannot scan: the setup key below the QR code does the same work.
- The person closes the window before the last step: no method is added, and the page is as before.
- A security key: the window of the device takes over, as in `settings/passkey-setup`. The sketch shows a message for this choice.
- The first method: the product shows the backup codes after `on`, as `settings/recovery-codes` shows.
- Narrow screen: the window takes the width of the screen less a margin. Each row of the table is a block.

## Notes

- The method is on only after the first correct code. A person who scanned the wrong account cannot lock the account.
- The steps are one window with one job each: choose, scan, prove. "Back" goes one step back and keeps the choice.
- The window keeps one size in each step, and the buttons keep their place at its foot. The plain box of the code field has the height of the field and its error line.
- The empty row of `off` has the height of a method row, so from 600 px no part moves when the method shows. On a phone the row of the method is higher than the empty row, and the parts below it move down by the difference.
- The sketch has no field to type in. The first press of "Turn on" opens `wrong-code`, and the second press opens `on`. In the product, the field has the focus, and "Turn on" works when the field has 6 digits.
- Local components: `sketch-secret` is the row of dots in the place of the setup key. `sketch-button quiet` is the add button and "Remove". `sketch-button soft` is "Cancel" and "Back".
- Parts of the source that the sketch leaves out: the other groups of the page and the advice box, which `settings/sign-in-methods` and `notices/inline-notice` own, and the names of the source's methods.
