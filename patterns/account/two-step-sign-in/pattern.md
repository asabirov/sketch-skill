# Two-step sign-in

Captured: 2026-12-01, recorded by an agent
Best for: a product that holds money or private data, where a correct password is not enough proof of the person. Use it as the step after a sign-in with a password, for a person who has a code app. A sign-in with a passkey does not need this step, because the device has already checked the person. Use `account/step-up-check` when the person is already in the product and starts a risky change.
Row opens: no rows.
Related: `account/passkey-sign-in` is the sign-in page before this step, and it owns the bar, the card and the window of the device. The template `account/sign-in-email` is the form with the password that leads to this step. `account/step-up-check` asks for the same code inside the product, and it owns the code field. `account/email-code-signup` has a code from an e-mail as its only step, with no password. `account/oauth-consent` gives an outside app access to the account, and it is not the sign-in of the person. `settings/two-step-setup` turns the second step on. `settings/recovery-codes` has the backup code field. `settings/sign-in-methods` is the page with each sign-in method.

## States

- `code`: the sign-in card, with the bar of the sign-in page above it. The bar and the note half are plain boxes, because `account/passkey-sign-in` owns them. The form half has a title, one line that says which code to enter, the code field, then "Back" and the main button. The code field is a plain box, because `account/step-up-check` owns it. Below the buttons are 2 links to other ways: a passkey and a backup code. Opens on: the main button of the sign-in page with a correct password.
- `wrong-code`: the plain box of the code field says that the field has a thicker frame and a line that says that the code is not correct. Opens on: the main button with a wrong code. In the sketch, the first press of the main button opens it.
- `passkey`: the window of the device asks for the fingerprint, the face or the lock of the device. The sketch shows it as a plain box with "Cancel" and "Continue", because `account/passkey-sign-in` owns it. Opens on: "Use a passkey instead".
- `backup-code`: the card has the backup code field, which `settings/recovery-codes` owns. The sketch shows a plain box and a link back to the code app. Opens on: "Use a backup code instead".
- `signed-in`: the home page of the product, as a plain box. Opens on: a correct code, or "Continue" in the window of the device. In the sketch, the main button of `wrong-code` opens it.

No capture shows this step. The agent drew the title, the line, the 2 buttons and the 2 links. Each other part is a plain box that names the pattern that owns it.

## Transitions

- `code` to `wrong-code`, `passkey`, `backup-code` and `signed-in`. Trigger: the main button or a link. Moves: the parts change at once. 0 ms, none. estimated. No capture shows this step.
- `passkey` to `code`. Trigger: "Cancel" or Escape. Moves: the window goes at once. 0 ms, none. estimated.

## Hard cases

- A wrong code: the field stays, and one line says what is wrong. New text takes the line away. `account/step-up-check` draws this.
- No phone: the 2 links lead to a passkey and to a backup code.
- Too many wrong codes: the product stops the sign-in for a time and says for how long. The sketch does not draw this.
- The person goes back: "Back" opens the sign-in page with the e-mail filled in.
- Narrow screen: the form half comes first, and the note half comes below it.

## Notes

- The second step uses the card of the sign-in page. The person sees that the sign-in goes on, not that a new page starts.
- The code field and the 2 links are the same as in `account/step-up-check`. A person learns them one time. The sketch keeps the 2 links, because they open the states `passkey` and `backup-code`.
- Parts of other patterns are plain boxes: the bar, the note half and the window of the device (`account/passkey-sign-in`), the code field with its error line (`account/step-up-check`) and the backup code field (`settings/recovery-codes`). The page before this step is the form of the template `account/sign-in-email` in the card of `account/passkey-sign-in`.
- In the product, the code field has the focus, and the main button works when the field has 6 digits.
- The card keeps its size in each state. The plain box of the code field has the height of the field and its error line, and the backup code step lies in the place of the code step.
- The sketch has no field to type in. The first press of "Log in" opens `wrong-code`, and the second press opens `signed-in`.
- The button "Log out" in `signed-in` is a part of the sketch only. The agent drew it, so that a person can start the sketch again.
- Local components: `sketch-button soft` is "Back". `sketch-button quiet` is "Log out". `sketch-link` is each link to another way.
