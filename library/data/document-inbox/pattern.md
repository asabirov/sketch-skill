# Bill inbox

Captured: 2026-12-01, recorded by an agent
Best for: a business that gets bills from suppliers, where a person collects the bills in one place and moves each bill from received to approved, scheduled and paid.
Row opens: on the record's own page. The source shows no bill, so this value is the designer's choice.
Related: `data/document-match` puts an uploaded document beside the record that it becomes. `pickers/record-picker` starts a payment with no bill. `data/table-cell-edit` lists the payments after they leave. The template `list/rows-with-tabs` is a general list with tabs.

## States

- `inbox-empty`: the title with 2 buttons: a quiet Send money and Upload bill with an outline. 4 tabs name the stages of a bill: inbox, needs approval, scheduled and paid. At the right end of the tabs, a chip with an envelope glyph shows the e-mail address of the inbox, and an icon button with a gear opens the settings of the inbox. The pointer or the keyboard focus on the gear shows its name in a tooltip below the gear. The table shows its head and a message in the middle: the inbox is empty, and a bill arrives by a drop on the page or by e-mail to the address of the inbox. Opens on: the payments item of the main menu.
- `upload-open`: a popover below Upload bill with 2 parts. The first part gives the e-mail address of the inbox with a copy button. The second part is a drop zone that names the file types. Opens on: a click on Upload bill.
- `bills`: the inbox has 3 bills. Each row has a check box, the due date, a status, the recipient, the amount, the invoice number and the date of the last change. One bill is overdue, and one bill is still read by the product. The source shows no bill, so the sketch draws this state. Opens on: an upload or a forwarded e-mail.

## Transitions

- `inbox-empty` to `upload-open`. Trigger: a click on Upload bill. Moves: nothing. The popover shows at once. measured. The recorder read no transition on the popover.
- `inbox-empty` to `bills`. Trigger: an upload. Moves: the row shows at once. estimated.

## Hard cases

- A bill that the product cannot read: the row keeps the file name in place of the recipient, with a status that asks for a check by a person.
- An overdue bill: the status says Overdue, and the due date stays in the first column.
- A file of a wrong type: the drop zone names the allowed types before the person chooses.
- Many bills: the check boxes select bills for one action, as `data/bulk-action-bar` shows.
- Narrow screen: at 390 px each bill is 2 lines, and the tabs scroll sideways.

## Notes

- The kit makes the chosen tab bold, and then the next tabs move. This sketch keeps one weight for each tab and makes the other tabs muted, so no tab moves.
- The tabs are the stages of a bill in order. A bill moves from left to right, and a person sees where the work waits.
- The empty table says how a bill arrives, in the place where the bills will show.
- An e-mail address for the inbox lets a supplier or a colleague send a bill with no sign-in.
- The upload and the address sit in one popover, so one button answers "how do I add a bill".
- The page has no filled button. Upload bill has an outline, and Send money is quiet, because it starts a different task.
- New components in this sketch: `sketch-button quiet` and `sketch-tooltip`. New glyphs: `mail` and `gear`.
- The settings icon of the kit looks like a sun. The gear glyph and the tooltip make the settings button clear. The capture did not point at the button, so the words of the tooltip are drawn.
- The capture did not click the address chip or the settings button. Each shows only a message in the sketch.
- Left out, because only the source has them: the placeholder rows with a blur behind the empty message, and the New badge of the first tab.
