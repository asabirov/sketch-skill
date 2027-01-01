# Email code signup

Captured: 2026-11-09, recorded by an agent
Best for: the sign-up of a work tool that signs in with an emailed code, creates a workspace, and waits while the workspace is built. Use it for a passwordless sign-in, a "building your workspace" wait, and the new-login security email.
Platforms: all
Row opens: no rows.
Opens: `onboarding/workspace-setup-steps` at `profile`.
Patterns: none
Related: `account/live-preview-signup`, a sign-up with a live preview of the app. `account/waitlist`, an emailed code with no workspace.

## States

- `start`: a centred card "Create your workspace" with three sign-in methods (a third-party account, email, single sign-on) and a terms note. Light theme. Opens on: the sign-up link.
- `email`: one field "What's your email address?" and one continue button. A back link returns to `start`. Opens on: Continue with email.
- `check-email`: "Check your email" with the message that a temporary login link was sent. Two links: Enter code manually, and Back to sign-up. Opens on: continue in `email`.
- `code-email`: the email that the user gets. A narrow white card with a thin border on a light grey page. A small logo mark and the product name sit at the top left. The heading is "Your login code for <product>". A primary button "Log in to <product>" holds the login link. A paragraph says the link and the code are valid for 5 minutes. The code is 10 capital letters and digits in a grey monospace chip. The company name sits below the card. Layout from the owner's screenshot, no transition measured. Opens on: the send in `email`.
- `enter-code`: one field for the code and one button "Continue with login code". Opens on: Enter code manually.
- `code-expired`: the same screen with a red message that the login link expired and the user must ask for a new one. Opens on: continue with an old code.
- `create-workspace`: a form with the workspace name, the workspace address (a fixed address prefix and an editable part that follows the name), a region select and Create workspace. The footer shows "Using <email>" and "Use a different email". Opens on: a correct code.
- `building`: a dark full-screen wait. The product mark draws itself stroke by stroke, then the text changes to "Your workspace is ready." and the open button shows. Opens on: Create workspace. It ends the pattern and opens `onboarding/workspace-setup-steps` at `profile`.
- `new-login-email`: the security email that the user gets on a new device. The same narrow card and logo mark as `code-email`. The heading is "New login to <product>". A sentence says a login came from a new device or browser. A divider, then Platform, Location and Time lines (a bold label and a value; the place and address are made up). A divider, then a sentence with an inline link to the security settings. A primary button carries the same name as the link. A final paragraph says to log out sessions and contact the workspace admin if this was not the user. Layout from the owner's screenshot, no transition measured. Opens on: its URL hash or the state list. No state links to it.

## Transitions

- `start` to `email` to `check-email`. Trigger: click a continue button. Moves: the card content and the links (opacity and transform 200 ms, ease-out). measured.
- any link or button, hover. Trigger: pointer. Moves: the background and text colour. 150 ms, ease. measured.
- `enter-code` to `code-expired`. Trigger: continue with an old code. Moves: a status layer fades (opacity 200 ms, ease-in-out). measured.
- `create-workspace`, submit. Trigger: click Create workspace. Moves: a loading bar (an animation of 2000 ms, linear). measured.
- `building`. Trigger: none, it plays once. Moves: the whole mark builds in 3400 ms. Four strokes draw in 800 ms each, with delays 500, 750, 1000 and 1250 ms (a stagger of 250 ms). Four fills follow in 600 ms each, with delays 900, 1150, 1400 and 1650 ms. The mark settles in 500 ms at 2350 ms. All linear. measured.
- `building`, end. Trigger: none, at 4050 ms. Moves: the wait text changes and the open button shows. No motion. measured.

## Hard cases

- Expired code: the code screen shows a red message and keeps the field. The user asks for a new link from `check-email`.
- Wrong code: not seen.
- Empty workspace name: the address follows the name. An empty name was not tried.
- The emailed code has a short life. The test code expired after a few minutes.
- Narrow screen and slow network: not seen.

## Notes

- Keep the sign-in passwordless: one email field, then a link or a code. Give the code path as a secondary link, not as the main action.
- Show the email on the workspace form, with a way to change it.
- Use the wait in `building` as a brand moment. It is long (about 4 s), so use it only once, after the main commitment.
- The wait ends with the open button, which continues into `onboarding/workspace-setup-steps`.
- Not seen: the third-party sign-in, single sign-on, and the photo upload. The test did not subscribe.

## Variations

### `centered` — Sign-in with a code in a centered card
File: sketch-centered.html

Best for: the sign-in with an emailed code in one card in the middle of the page, as the other way next to a passkey. The person types an address, gets a six-digit code and types the code in the same card.

Row opens: no rows.

Related: `account/email-code-signup` in its base states signs up and makes a workspace. `account/passkey-sign-in#centered` is the first card of this page, with the passkey button.

#### States

The source shows the state `centered-email`. The agent drew each other state.

- `centered-email`: the page has the same bar and the same card as `account/passkey-sign-in#centered`. The card has the title "Sign in with email", the grey line "Get a six-digit code by email.", the field "Email" with the example "name@example.com", the filled button "Send code", and the quiet button "Use a passkey instead" with a fingerprint icon in the middle. The grey line "We will email you a sign in code" is at the lower left of the page, next to the links "Terms" and "Privacy". Opens on: "Use email instead" in `account/passkey-sign-in#centered`.
- `centered-empty`: the field is empty. The grey line "Enter an email address to send a code." is directly above the button "Send code", and the button is off. The button works when the field has text. The source does not show this state. Opens on: "Send code" with an empty field.
- `centered-error`: the field keeps "name@example" and has a thick frame. The bold line "Error: Enter an address like name@example.com. What you typed is kept." is directly above the button. The source does not show this state. Opens on: "Send code" with text that is not an address.
- `centered-loading`: the button reads "Sending code…" with a spinner and is off. The field keeps the address and takes no change. The source does not show this state. Opens on: "Send code" with an address.
- `centered-slow-network`: the field keeps the address. The line "This takes longer than usual. Your address is kept." with the link "Try again" is directly above the button "Send code". The source does not show this state. Opens on: a request that takes longer than usual.
- `centered-long-text`: the title has a long product name and goes to 3 lines. A long address stays in the field on one line, and the field scrolls. The source does not show this state. Opens on: long values.
- `centered-code`: the card has the title "Enter your code", the grey line "We sent a six-digit code to name@example.com.", 6 boxes for the digits in one row, the filled button "Verify", and the quiet buttons "Send again" and "Use another email". The grey line at the lower left of the page is not there. The source does not show this state. Opens on: the end of `centered-loading`.
- `centered-success`: the card has the title "You are signed in" and the filled button "Continue to [Product]". The source does not show this state. Opens on: "Verify".

#### Transitions

Each value of this variation is estimated. The agent read the value from the recording, which has 10 frames each second.

- `centered-email` to `centered-loading` to `centered-code`. Trigger: "Send code" with an address. Moves: the button changes at once. Then the card with the code form fades in (animation `cen_show`, opacity). 200 ms, ease-out. estimated. In the sketch, the request takes 900 ms.
- `centered-code` to `centered-email`. Trigger: "Use another email". Moves: the card with the email form fades in (animation `cen_show`, opacity). 200 ms, ease-out. estimated. The source shows this fade when the email form takes the place of the passkey choices.
- `centered-code` to `centered-success`. Trigger: "Verify". Moves: the card fades in (animation `cen_show`, opacity). 200 ms, ease-out. estimated.
- `centered-email` to `centered-empty` or `centered-error`. Trigger: "Send code". Moves: the message shows at once. 0 ms, none. estimated.
- With reduced motion, each card shows at once.

#### Hard Cases

- An empty field: the button is off, and the line directly above it says why.
- Text that is not an address: the text stays, and the error line gives an example.
- A second press on "Send code" with the same fault: the focus goes to the field.
- A slow request: the address stays, and the person can try again.
- A long address: the field keeps one line and scrolls.
- A wrong address after the code is sent: "Use another email" goes back to the email form.
- No code arrives: "Send again" sends a new code.
- The code: a digit moves the focus to the next box. The first box takes a code from the keyboard of a phone.
- Narrow screen: the 6 boxes share the width of the card. The grey line at the lower left goes above the 2 links.
- Sample words replace the names that only the source has: "[Product]" for the name of the product.
- "Use a passkey instead" shows a toast that names `account/passkey-sign-in#centered`. "Send again", "Continue to [Product]", "Sign up", "Terms" and "Privacy" show a toast in the sketch. In the sketch, each code signs in.
