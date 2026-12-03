# Recovery codes

Captured: 2026-12-01, recorded by an agent
Best for: a product with a second sign-in step, where a person gets a set of one-time backup codes, saves them, replaces them, and signs in with one code when the phone or the passkey is not there.
Row opens: no rows. The backup codes have their action at the end of the row, and the row does not open.
Related: `settings/sign-in-methods` is the page with each sign-in method. `account/two-step-sign-in` is the second step that leads to the backup code field. `account/passkey-sign-in` owns the bar and the card of the sign-in page. `account/step-up-check` is the check before a risky change. `notices/inline-notice` is the line that says how many codes are left. `settings/change-password` is the group below this one.

## States

- `codes-row`: the group "Account recovery" of the security page. It has a heading, one line that says what the codes are for, and a table with one row: the name with the number of codes that are left, a pale badge "Required", the time added, the most recent use and the button "Generate new codes". The other groups of the page are plain boxes.
- `replace-confirm`: a small window asks before the old codes stop. It has "Cancel" and "Generate new codes". Drawn by the agent, because the capture did not press the button. Opens on: "Generate new codes" in the row.
- `new-codes`: a small window with 8 codes in 2 columns, "Copy", "Download", a check box "I saved the codes" and "Done". "Done" works when the check box is on. The sketch draws dots in the place of each code. Drawn by the agent, because no agent opens a recovery code. Opens on: "Generate new codes" in the question.
- `saved`: the row shows 8 of 8 codes, the time of now, and "Not used". Drawn by the agent from the row of the capture. Opens on: "Done", or Escape in `new-codes`.
- `use-code`: the sign-in card with a title, one line that says that each code works one time, one field for a backup code, the main button and a link back to the code app. The main button works when the field has text. The bar and the note half of the card are plain boxes, because `account/passkey-sign-in` owns them. The field and its parts are drawn by the agent. Opens on: "Use a backup code instead" in `account/two-step-sign-in`.
- `wrong-code`: the field has a thicker frame and one line below it that says that the code is not correct. Drawn by the agent. Opens on: the main button with a wrong code.
- `code-used`: the home page of the product with one line above it that says how many codes are left and leads to the security page. The sketch shows both as plain boxes. Drawn by the agent. Opens on: the main button with a correct code.

## Transitions

- `codes-row` to `replace-confirm`, and back. Trigger: a click on "Generate new codes", on "Cancel", or Escape. Moves: the window shows and goes at once. 0 ms, none. estimated. The capture did not press the button.
- `replace-confirm` to `new-codes` to `saved`. Trigger: "Generate new codes", then "Done". Moves: the windows change at once, and the row shows its new values at once. 0 ms, none. estimated.
- `use-code` to `wrong-code` or to `code-used`. Trigger: the main button, or Enter in the field. Moves: the error line or the home page shows at once. 0 ms, none. estimated.

## Hard cases

- The person closes `new-codes` before they save the codes: the new codes are active, and the old ones do not work. The person generates a new set.
- A code that was used before: the sign-in says that the code is not correct. It does not say which codes are used.
- The last code: the line after the sign-in says that no code is left, and it leads to the security page.
- A required method: the row has the word "Required" and no "Remove".
- A product that asks before a risky change: `account/step-up-check` comes before `replace-confirm`.
- Narrow screen: the row is a block, and the 8 codes keep 2 columns.

## Notes

- The row shows how many codes are left. A person sees when to get a new set before the codes are gone.
- The product shows the codes one time, with 2 ways to keep them. The check box makes the person stop before the window closes.
- A new set stops the old set. The question says so before it happens, because a person can have the old codes on paper.
- After a sign-in with a backup code, the product says how many codes are left. That is the moment when the person can lose access next.
- `settings/sign-in-methods` has a state `new-codes` too. It shows the window in short. This pattern has the full flow.
- In the sketch, the backup code 0000 is the wrong code. Each other text is correct.
- The buttons "Security page" and "Log out" in `code-used` are parts of the sketch only. The agent drew them, so that a person can go on in the sketch.
- Local components: `sketch-secret` is the dots in the place of each code. `sketch-badge soft` is the pale badge "Required". `sketch-button quiet` is the button of the row. `sketch-button soft` is "Cancel", "Copy" and "Download". `sketch-link` is the link back to the code app.
- Parts of the source that the sketch leaves out: the other groups of the page, which `settings/sign-in-methods` owns, and the bar and the note half of the sign-in card, which `account/passkey-sign-in` owns.
