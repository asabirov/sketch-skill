# Page feedback

Captured: 2026-12-17, owner pictures
Best for: people send feedback about the current page without leaving it.
Platforms: web
Row opens: no rows
Layer: part
Patterns: none
Related: `communication/support-widget`, a small widget that opens a support chat. `notices/toast`, the confirmation after the feedback is sent.
Contains: message: kit textarea; actions: kit buttons; support and documents: kit links (optional).

## States

- `closed`: The Feedback button opens the popover. Opens on: load or close. Drawn. The picture does not show this state.
- `empty`: The popover opens below the Feedback button and covers the page content. It has no heading. The empty text box keeps Send disabled. Cancel is at the left and Send is at the right. Send shows its key shortcut as small monospace text. A footer band with a drawn fill holds the help links. Opens on: Feedback. Based on the picture.
- `writing`: The text box holds a draft and Send is enabled. Opens on: its hash or typing. Drawn. The picture does not show this state.
- `sending`: The popover stays open with the draft. The text box is read-only. Send shows Sending… and is disabled, so a second send cannot start. Cancel and the help links are disabled. Opens on: Send or the key shortcut. Drawn. The picture does not show this state.
- `sent`: A check glyph, thanks line, next step, and Done button confirm the send. It stays open above the page content until closed. Opens on: a send that succeeds. Drawn. The picture does not show this state.
- `send-error`: The error keeps the draft, and Send starts another attempt. Opens on: a send that fails. Drawn. The picture does not show this state.
- `support`: A sample support destination has a way back. Feedback opens the popover there on the first click. Opens on: Support. Drawn. The picture does not show this state.
- `documents`: A sample document destination has a way back. Feedback opens the popover there on the first click. Opens on: Documents. Drawn. The picture does not show this state.

## Transitions

- Opening the popover uses the kit motion `open`: opacity over 120 ms, cubic-bezier(0.23, 1, 0.32, 1), with 0 ms delay. All values are estimated.
- Closing changes at once. Duration 0 ms and delay 0 ms are estimated.
- `writing` or `send-error` to `sending`: Send or the key shortcut starts the send and disables the controls.
- `sending` to `sent`: a send that succeeds clears the draft.
- `sending` to `send-error`: a send that fails keeps the draft and enables Send again.
- A change between two states of the open popover has no motion. Duration 0 ms and delay 0 ms are estimated.

## Hard cases

- Narrow width: the content stays within the viewport.
- Keyboard: Tab reaches controls. Escape closes at once and returns focus to Feedback. Command and Enter send on an Apple device. Ctrl and Enter send on each other device, and the shortcut text then starts with Ctrl.
- Reduced motion: the opacity animation is removed.
- Long text: content wraps. No source timing was measured.
- Unsent text: Cancel, Escape, an outside click, or the opener closes without a question. Reopening restores the text.
- Draft lifetime: unsent text stays in memory during this page visit. Reloading starts a new sample.
- Send in progress: Send, the key shortcut, Cancel, Escape, an outside click and the Feedback button do nothing until the send ends. Focus stays in the text box.
- Send error: the text stays available for retry or a later reopen.
- Success: a send that succeeds clears the draft. Done closes the message. There is no automatic close.

## Notes

- Support and document links are optional. Their destinations are sample placeholders. No message leaves this sketch.
- The send is a local simulation. It succeeds after 1.5 seconds. This delay is not an animation value.
- Add `?send=fail` to the address to make the first send fail. The next send succeeds.
- Open `#sending` to review the state. Open `#send-error` to review the error and the retry. These direct states do not start a send.
- The popover has no visible heading, as in the picture. The Feedback button names it, and the text box keeps the accessible name Feedback.
- The footer band is a kit frame with a fill and no line, so its edge has the drawn wobble. It stops 6 px inside the outline of the popover.
- The Feedback button has a local glyph, a speech bubble with round corners. The kit `comment` icon has square corners.
- The key shortcut is a `kbd` element with 12 px monospace text. The kit has no rule for a key shortcut in a button.
- The sample page has 3 cards, so the sketch shows that the popover covers page content. The cards are not part of the pattern.
- Started from `communication/message-box` and retained its kit controls.
- No drag reordering, saved tabs, or rating variation is included.
- Every duration is an estimate. Values are proposals for design review only.
- The popover follows the Feedback button with a 6 px gap. Opening it does not move the page content.
- Popover placement changes without motion. The placement duration and delay are estimated at 0 ms.
