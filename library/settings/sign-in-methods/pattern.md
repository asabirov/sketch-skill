# Sign-in methods

Captured: 2026-12-01, recorded by an agent
Best for: a product that holds money or private data, where each person manages the ways that prove who they are: passkeys, second steps, recovery codes and the password.
Row opens: no rows. A method has its action at the end of its row, and the row does not open.
Related: `settings/settings` is the settings page with the side list that holds this page. `account/oauth-consent` is the page where a person gives an outside app access. This page is about the person's own sign-in. `notices/inline-notice` is the pattern of the advice box, in its form `box`. `settings/recovery-codes` is the full flow of the backup codes, and it owns the list of the new codes.

## States

- `methods`: 4 groups from top to bottom, each with a heading and 1 or 2 lines that say what the group is for. "Passkeys" has a table with the name behind a key icon, the sync status, the time added, the most recent use and "Remove". The last line of the table has 2 add buttons. "Two-step sign-in" has an advice box with a heading, one sentence with a "Learn more" link and one lighter button, then a table of the methods. One method has an info mark with a tooltip, and its row has "Reset" or "Remove". The last line has one add button. "Account recovery" has one row for the backup codes with the count that is left, a pale "Required" badge and "Generate new codes". "Password" has one line and a lighter "Change password" button at the right. Each action in a table is a text button with no outline. Opens on: the security link of the settings.
- `remove-confirm`: a small window over the page. It names the method, says what changes at the next sign-in, and has "Cancel" and "Remove". Drawn by the agent, because the capture did not press "Remove". Opens on: "Remove" in the row of a method.
- `new-codes`: a small window with the new codes, a "Copy" button and a "Download" button. One line says that the old codes do not work now. `settings/recovery-codes` owns the list of the 8 codes, so the sketch shows a plain box in its place. Drawn by the agent, because the capture did not press the button. Opens on: "Generate new codes".

## Transitions

- `methods` to `remove-confirm`, and back. Trigger: a click on "Remove", on "Cancel", or Escape. Moves: the window shows and goes at once. 0 ms, none. estimated. The capture did not press the button.
- `methods` to `new-codes`, and back. Trigger: a click on "Generate new codes", on "Done", or Escape. Moves: the window shows and goes at once. 0 ms, none. estimated.

## Hard cases

- The last method: the row of the only second step has no "Remove". The person adds a second method first.
- A method that the person did not use for a long time: the last use shows the date, so the person can remove an old device.
- A required method: the row has the word "Required" and no "Remove".
- Narrow screen: each row is a block. The name comes first, then each date with its label, then the action.
- Two devices with the same name: the day added tells them apart.

## Notes

- Each group starts with what the method protects against, in plain words. A person understands why a passkey is better before they add one.
- The advice box shows only when the person can make the sign-in stronger now. It has one button, and it goes when the person uses it.
- Each row has the day added and the last use. The two dates are what a person needs to find a method that they do not know.
- The password is the last group. The page puts the stronger methods first.
- No state moves a part of the page. Each question opens in a window.
- Local components: `sketch-button quiet` is the text button of each action and of each add line. `sketch-button soft` is the lighter button of the advice box and of the password. `sketch-badge soft` is the pale "Required" badge. `sketch-tooltip` is the tooltip of the info mark. The glyph `key` is the icon of a passkey.
- Parts of the source that the sketch leaves out: the names of the source's device kinds, and one more group below the password that the capture cuts off.
