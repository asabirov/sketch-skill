# Sign-up with a live preview

Captured: 2026-11-09, recorded by an agent
Best for: the sign-up of a team product, where each answer can show its result at once. Use it when a new team names its workspace, gives the name of the person who signs up, and gets the welcome email.
Platforms: all
Row opens: no rows.
Opens: `onboarding/workspace-setup-steps` at `profile`.
Patterns: none
Related: `account/email-code-signup`, a sign-up with an emailed code. `onboarding/workspace-setup-steps` opens at the profile step after the sign-up.

## States

- `workspace-name`: step 1 of 2. One field for the workspace name, with a counter of the characters that remain (50 when empty). On the right, a live preview of the app shows the typed name, or "Your workspace" when the field is empty. Next stays disabled while the field is empty. Opens on: Create a workspace.
- `your-name`: step 2 of 2. One field for your name and an optional photo. The preview lights up your name in the direct messages list, with the tag "you". Opens on: Next. It ends the pattern and opens `onboarding/workspace-setup-steps` at `profile`.
- `welcome-email`: a general welcome email by the owner's choice. A narrow column holds a logo, a "Welcome to [Product], <name>" heading, the workspace name and its address, one "Open your workspace" button, a numbered list of three first steps, a help line and a footer. The source email had more parts: an avatar across a card edge, two invite rows with an invite link, a "Better together" box with three columns and a row of social icons. No transition measured. Opens on: its URL hash or the state list. No state links to it.

## Transitions

- `workspace-name` to `your-name`. Trigger: click Next. Moves: the filled progress pill colour. 300 ms, ease-in-out. measured.
- any field, focus. Trigger: focus. Moves: the field border colour and the focus ring shadow. 80 ms, ease-out. measured.
- any button, hover and press. Trigger: pointer. Moves: the background, border and text colour. 80 ms, cubic-bezier(0.36, 0.19, 0.29, 1). measured.

## Hard cases

- Empty field: Next stays disabled. The preview shows the placeholder name.
- Long text: the counter shows the characters that remain. The workspace name has a limit of 50 characters.
- Narrow screen and slow network: not seen.

## Notes

- Keep the live preview. Each answer changes the preview at once, and the preview lights up only the part that the current step changes.
- Keep one question on each screen, with a step count of two.
- The style stays quiet. Field and button feedback is 80 ms.
- Not seen: the photo upload and the welcome email that was sent. The test did not send the email.
