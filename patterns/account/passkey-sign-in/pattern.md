# Passkey sign-in

Captured: 2026-12-01, recorded by an agent
Best for: a product that holds money or private data, where people come back often on their own device. A passkey signs the person in with one press and the lock of the device, with no code to type. Use it when the product keeps a password as the other way. Use the template `account/sign-in-email` when the product has only a password. Use `account/email-code-signup` when the product has no password and sends a code to the e-mail.
Platforms: all
Row opens: no rows.
Patterns: layouts/app-frame
Related: the template `account/sign-in-email` is the sign-in with an e-mail and a password only, and this sketch shows its form as a plain box. `account/two-step-sign-in` is the second step after a password. `account/email-code-signup` signs in with a code from an e-mail and has no password. `account/oauth-consent` gives an outside app access to the account, and it is not the sign-in of the person. `account/step-up-check` proves the person again inside the product. `settings/passkey-setup` adds the passkey. `settings/sign-in-methods` is the page with each sign-in method.

## States

- `sign-in`: a bar with the product mark at the left and a link to the sign-up at the right. Below it is one card with 2 halves. The form half has the title and the e-mail and password form. The sketch shows the form as a plain box, because the template `account/sign-in-email` owns it. Below a thin line are a lighter button with a key icon for the passkey, 2 lines that say what a passkey is, with a help link, and a link to the privacy policy. The other half has a grey ground and holds a note of the product, which the sketch shows as a plain box.
- `device-prompt`: the window of the device asks for the fingerprint, the face or the lock of the device. It has "Cancel" and "Continue". Drawn by the agent, because no agent starts a passkey prompt. The window of a real device has its own look. Opens on: "Continue with passkey".
- `not-finished`: the card is there again. One line in the place of the passkey help says that the device did not finish the sign-in, and that the person can try again or use the password. The passkey button has the focus. Drawn by the agent. Opens on: "Cancel" or Escape in the window of the device.
- `signed-in`: the home page of the product, as a plain box. Opens on: "Continue" in the window of the device.

## Transitions

- `sign-in` to `device-prompt`. Trigger: a click on "Continue with passkey". Moves: the window shows at once. 0 ms, none. estimated. The capture did not press the button.
- `device-prompt` to `not-finished`. Trigger: "Cancel" or Escape. Moves: the window goes, and the error line takes the place of the help line at once. 0 ms, none. estimated.
- `device-prompt` to `signed-in`. Trigger: "Continue". Moves: the home page shows at once. 0 ms, none. estimated.

## Hard cases

- The person stops the window of the device: the card says so in one line and keeps the 2 ways to sign in.
- A device with no passkey for this product: the device says so in its own window. The person signs in with the password.
- A person with a passkey needs no e-mail: the device knows the account, so the passkey button works with empty fields.
- A wrong password: the error belongs to the password field of the template `account/sign-in-email`. This pattern does not draw it.
- Narrow screen: the form half comes first, and the note half comes below it.

## Notes

- The passkey is one button below the password form, with a line that says what it is. A person who has no passkey is not stopped by it.
- The passkey sign-in has no second step. The device has already checked the person. The password leads to `account/two-step-sign-in`.
- The e-mail and password form is a plain box, because the template `account/sign-in-email` owns it. The box has the height of the form of the source, so the card keeps its size.
- The form of the source has the e-mail field, the password field, the link for a forgotten password and the main button, in this order. The e-mail field has the focus. The main button works when both fields have text.
- The form of the source differs from the template in 3 places. The password field has an eye button that shows and hides the password, which `settings/change-password` draws. The link for a forgotten password is above the main button. The link to the sign-up is in the bar.
- This pattern owns the bar, the card with its 2 halves, the passkey button with its help line, the window of the device and the error line. `account/two-step-sign-in` shows them as plain boxes.
- The error line and the help line lie in one place, so the card keeps its size in each state.
- The button "Log out" in `signed-in` is a part of the sketch only. The agent drew it, so that a person can start the sketch again.
- Local components: `sketch-dialog system` is the window of the device. `sketch-button soft` is the passkey button. `sketch-button quiet` is the link of the bar. `sketch-link` is each small link. The glyph is `key`.
- Parts of the source that the sketch leaves out: the note of the product in the grey half, which holds private data, and the picture in it.
