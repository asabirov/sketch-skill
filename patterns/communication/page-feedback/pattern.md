# Page feedback

Captured: 2026-12-17, owner pictures
Best for: People send feedback about the current page without leaving it.
Row opens: no rows
Platform: web
Layer: part
Patterns: none
Contains: message: kit textarea; actions: kit buttons; support and documents: kit links (optional).

## States

- `closed`: The Feedback button opens the popover. Opens on: load or close. Drawn. The picture does not show this state.
- `empty`: The empty text box keeps Send disabled. Opens on: Feedback. Based on the picture.
- `writing`: The text box holds a draft and Send is enabled. Opens on: its hash or typing. Drawn. The picture does not show this state.
- `sent`: A check glyph, thanks line, next step, and Done button confirm the send. It stays open above the page content until closed. Opens on: Send or the key shortcut. Drawn. The picture does not show this state.
- `send-error`: The error keeps the draft for another send attempt. Opens on: its hash. Drawn. The picture does not show this state.
- `support`: A sample support destination has a way back. Opens on: Support. Drawn. The picture does not show this state.
- `documents`: A sample document destination has a way back. Opens on: Documents. Drawn. The picture does not show this state.

## Transitions

- Opening a menu or popover fades its opacity over 120 ms, ease, with 0 ms delay. All values are estimated.
- Closing changes at once. Duration 0 ms and delay 0 ms are estimated.

## Hard cases

- Narrow width: the content stays within the viewport.
- Keyboard: Tab reaches controls. Escape closes at once and returns focus to Feedback.
- Reduced motion: the opacity animation is removed.
- Long text: content wraps. No source timing was measured.
- Unsent text: Cancel, Escape, an outside click, or the opener closes without a question. Reopening restores the text.
- Draft lifetime: unsent text stays in memory during this page visit. Reloading starts a new sample.
- Send error: the text stays available for retry or a later reopen.
- Success: sending clears the draft. Done closes the message. There is no automatic close.

## Notes

- Support and document links are optional. Their destinations are sample placeholders. No message leaves this sketch.
- Started from `communication/message-box` and retained its kit controls.
- No drag reordering, saved tabs, or rating variation is included.
- Every duration is an estimate. Values are proposals for design review only.
- The popover follows the Feedback button with a 6 px gap. Opening it does not move the page content.
- Popover placement changes without motion. The placement duration and delay are estimated at 0 ms.
