# Change password

Captured: 2026-12-01, recorded by an agent
Best for: a product with a password, where a signed-in person changes it in a small window: the old password, the new one 2 times, and one choice to log out the other devices.
Row opens: no rows.
Related: `settings/sign-in-methods` is the page with each sign-in method. `account/step-up-check` is the check before a risky change. `account/passkey-sign-in` is the sign-in page that takes the new password. `settings/recovery-codes` is the group above this one.

## States

- `password-row`: the group "Password" of the security page, the last group. It has a heading and one line at the left, and one lighter button "Change password" at the right. The other groups of the page are a plain box.
- `form`: a small window with the title and 3 fields: the old password, the new password and the new password again. Each field has an eye button that shows and hides its text. Below the fields is a check box "Log out of all other devices", which is on, with an info mark. At the right are "Cancel" and the main button. The main button works when the 3 fields have text. The first field has the focus. Opens on: "Change password".
- `mismatch`: the third field has a thicker frame and one line below it that says that the new passwords are different. The fields keep their text. Drawn by the agent, because the capture typed no password. Opens on: the main button when the 2 new passwords are different.
- `wrong-old`: the first field has a thicker frame and one line below it that says that the old password is not correct. Drawn by the agent, for the same reason. Opens on: the main button with a wrong old password.

## Transitions

- `password-row` to `form`, and back. Trigger: a click on "Change password", on "Cancel", or Escape. Moves: the window shows and goes at once. 0 ms, none. measured: the recorder found no transition of the window.
- `form` to `mismatch` or to `wrong-old`. Trigger: the main button, or Enter in a field. Moves: the error line shows at once. 0 ms, none. estimated. The capture did not press the main button.
- `form` to `password-row`. Trigger: the main button with correct values. Moves: the window goes, and a short message says that the password changed. 0 ms, none. estimated.

## Hard cases

- The 2 new passwords are different: the error is at the third field, and the fields keep their text. The person corrects one field.
- A wrong old password: the error is at the first field. The product does not change the password.
- A long password: the field scrolls its text, and the eye button stays at the end of the field.
- The check box is off: the other devices stay signed in. The info mark says what the check box does.
- A product that asks before a risky change: `account/step-up-check` comes before the window.
- Narrow screen: the window takes the width of the screen less a margin, and the group puts its button at the right of its words.

## Notes

- The window asks for the old password. A person who finds an open session cannot take the account.
- The new password is typed 2 times, and each field has its own eye button. A person can check the text before the change.
- The check box is on at the start. The safe choice needs no action.
- Each field has a line below it that keeps its room, so no part moves when an error shows.
- In the sketch, the word "wrong" as the old password opens `wrong-old`. No password in the sketch is a real one.
- Local components: `sketch-input-group` with `sketch-addon` is each field with its eye button. `sketch-info-button` with `sketch-tooltip` is the info mark and its note. `sketch-button soft` is the button of the group and "Cancel". The glyph is `eye-off`.
- Parts of the source that the sketch leaves out: the other groups of the page, which `settings/sign-in-methods` owns, and the assistant button at the corner of the page.
