# Passkey setup

Captured: 2026-12-01, recorded by an agent
Best for: a product that holds money or private data, where a signed-in person adds a passkey of this device or of a phone, so that the next sign-in needs no password and no code.
Platforms: all
Row opens: no rows. A passkey has its action at the end of its row, and the row does not open.
Layer: region
Patterns: settings/sign-in-methods
Related: `account/passkey-sign-in` is the sign-in with the new passkey. `account/step-up-check` is the check before a risky change.

## States

- `list`: the group "Passkeys" of the security page. It has a heading, 2 lines that say what a passkey is good for, and a table: the name behind a key icon, the sync status, the time added, the most recent use and "Remove". The last line of the table has 2 add buttons: one for this device and one for a phone. The other groups of the page are a plain box.
- `device-prompt`: the window of the device asks if it must make a passkey for the account. It has "Cancel" and "Continue". Drawn by the agent, because the capture did not press the add button and no agent starts a passkey prompt. The window of a real device has its own look. Opens on: "Add passkey".
- `added`: the table has a new row for the passkey of this device, with the time of now in both date columns. Drawn by the agent from the row of the capture. Opens on: "Continue" in the window of the device.
- `not-added`: a small window of the product says that the device did not finish the steps and that nothing changed. It has "Close" and "Try again". Drawn by the agent. Opens on: "Cancel" or Escape in the window of the device.
- `phone-code`: the window of the browser shows a QR code for the camera of a phone, the words "Waiting for the phone" and "Cancel". The sketch draws a plain box in the place of the QR code. Drawn by the agent, because no agent opens a QR code. Opens on: "Add passkey with a phone".
- `empty`: the account has no passkey. The group has a heading, one grey help line and one card. The card has one row: "No passkeys registered" at the left and "New passkey" at the right. One light tone lies behind the card, and the page colour fills the drawn outline of the card. From an owner picture of 2027-01-01. Opens on: the page load of an account with no passkey. "New passkey" opens `device-prompt`.

## Transitions

- `list` to `device-prompt` and to `phone-code`, and back. Trigger: a click on an add button, on "Cancel", or Escape. Moves: the window shows and goes at once. 0 ms, none. estimated. The capture did not press the buttons.
- `device-prompt` to `added`. Trigger: "Continue". Moves: the window goes, and the new row shows at once. 0 ms, none. estimated.
- `device-prompt` to `not-added`, and on to `list` or back to `device-prompt`. Trigger: "Cancel", "Close", "Try again". Moves: the windows change at once. 0 ms, none. estimated.

## Hard cases

- The person stops the window of the device, or the device waits too long: the product says that no passkey was added and offers a new try.
- A device with no fingerprint reader, face reader or lock: the product hides the first add button, and the person adds a passkey with a phone.
- A passkey that this device has already: the device says so in its own window, and the list does not change.
- The first row has "Synced" and the new row has "This device only". The sync status tells the person on which devices the passkey works.
- A product that asks before a risky change: `account/step-up-check` comes before the window of the device.
- Empty: the state `empty` keeps the card and puts the words and the add button in its one row. It has one add button, and the device or the browser offers the phone in its own window. A failed attempt keeps the account in `empty`, and "Continue" shows only the new passkey. The `apply_account` and `go` functions in [sketch.html](sketch.html) keep the starting account.
- Narrow screen: each row is a block. The name comes first, then each value with its label, then "Remove".

## Notes

- The product owns only the list and the 2 buttons. The device or the browser owns the window that makes the passkey, so a product cannot change its look or its words.
- The 2 add buttons name where the passkey lives: this device, or a phone. The person makes the choice before a window opens.
- The words above the table say what a passkey is good for in plain words. A person understands why a passkey is better before they add one.
- The new row is the one change of the page. In `added` the table grows by one row, and the parts below it move down by the height of the row. No other state moves a part.
- Local components: `sketch-dialog system` is the window of the device and of the browser, with a dashed frame and a line that says whose window it is. `sketch-button quiet` is each add button and "Remove". The glyph `key` is the icon of a passkey.
- Parts of the source that the sketch leaves out: the other groups of the page, which `settings/sign-in-methods` owns, and the names of the source's device kinds.
