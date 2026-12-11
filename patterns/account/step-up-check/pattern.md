# Step-up check

Captured: 2026-12-01, recorded by an agent
Best for: a product that holds money or private data, where a signed-in person proves again who they are before a risky change, such as a new sign-in method.
Row opens: no rows.
Related: `settings/sign-in-methods` is the page that starts the check. `account/two-step-sign-in` asks for the same code at the sign-in. `settings/recovery-codes` has the backup code field. `account/passkey-sign-in` owns the window of the device for a passkey. `settings/two-step-setup` is one change that follows the check.

## States

- `page`: the security page with the button that starts a risky change. The sketch shows the page as a plain box and draws only the button "Add another verification method".
- `loading`: a small window over the page, with a loading mark while the product gets the check ready. The capture recorded the mark and its time, and the picture does not show it. So the place of the mark is drawn by the agent. Opens on: the button of the risky change.
- `code`: the window has a title, 2 lines that say why the product asks, and one large field for a 6-digit code with a dash after the third digit. Below the field are 2 links to other ways: a passkey and a backup code. Below the links are "Cancel" and the main button, at the right, as in each kit dialog. The main button works when the field has 6 digits. Opens on: the end of `loading`.
- `wrong-code`: the field has a thicker frame and one line below it that says that the code is not correct. The field is empty and has the focus. Drawn by the agent, because the capture entered no code. Opens on: the main button with a wrong code.
- `passkey`: the window of the device asks for the fingerprint, the face or the lock of the device. It lies over the check window. The sketch shows it as a plain box with "Cancel" and "Continue", because `account/passkey-sign-in` owns it. The capture did not press the link. Opens on: "Use a passkey instead".
- `backup-code`: the same window with the backup code field, which `settings/recovery-codes` owns. The sketch shows a plain box, "Cancel" and a link back to the code app. Drawn by the agent, for the same reason. Opens on: "Use a backup code instead".
- `confirmed`: the check window goes, and the next step of the change opens. The sketch shows a plain box that names `settings/two-step-setup`. Drawn by the agent. Opens on: a correct code, or "Continue" in the window of the device.

## Transitions

- `page` to `loading`. Trigger: a click on the button of the risky change. Moves: the loading mark turns one time in 800 ms, linear, and it repeats until the check is ready. measured.
- `loading` to `code`. Trigger: the check is ready. Moves: the parts of the window show at once. 0 ms, none. measured: the recorder found no other transition of the window.
- `code` to `wrong-code`, `passkey`, `backup-code` and `confirmed`. Trigger: the main button, a link, Enter in the field. Moves: the parts change at once. 0 ms, none. estimated. The capture did not press these controls.
- Each window to `page`. Trigger: "Cancel", Escape, or a click outside the window. Moves: the window goes at once. 0 ms, none. estimated.

## Hard cases

- A wrong code: the field stays, the line below it says what is wrong, and the person types again. New text takes the line away.
- No phone: the 2 links above the buttons lead to a passkey and to a backup code. The person is not blocked.
- The person stops the window of the device: the check window is there again, with the code field.
- An account with no second step: the product asks for the password or a passkey in the same window.
- A code that the person pastes: the field takes the 6 digits and adds the dash.
- Narrow screen: the window takes the width of the screen less a margin. The parts keep their order.

## Notes

- The check comes at the moment of the risky change, not at each visit of the page. The page stays readable without a check.
- The window says why the product asks. A person who did not start a change learns that something is wrong.
- The field is one field, not 6 boxes. A code from a password manager or a paste goes in with one action.
- The other ways are links above the buttons, so the buttons are the foot of the window, as in each kit dialog. The links have less weight than the main way, and they are always there.
- The window keeps one size in `loading`, `code`, `wrong-code` and `backup-code`. The line for the error keeps its room, so no part moves when the error shows.
- In the sketch, the code 000-000 is the wrong code. Each other code is correct.
- Local components: `sketch-input code` is the code field. `sketch-spinner` is the loading mark. `sketch-button quiet` is the add button of the page. `sketch-link` is each link to another way.
- Parts of the source that the sketch leaves out: the page behind the window, which `settings/sign-in-methods` owns, and the assistant button at the corner of the page, which `communication/assistant` owns.
