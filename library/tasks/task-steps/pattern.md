# Send payment steps

Captured: 2026-12-01, recorded by an agent
Best for: a payment to another party, where a person must set the method, the amount, the date and the notes, and check each fact before the money leaves.
Row opens: no rows.
Related: `pickers/record-picker` is the screen before these steps. `tasks/task-form` moves money between the person's own accounts on one screen. The template `onboarding/steps` is a general setup in steps. The template `checkout/one-page` is a purchase on one page.

## States

- `recipient`: a full page with a close button and no navigation. A list at the left names the steps, and the current step has a mark. The middle column has the recipient with its e-mail, last payment and address, a payment method field with the time and the fee below it, and the bank details of the recipient with a quiet Edit button. The address has a pin glyph in a round wash. The foot has Go back and Next, and Next has a chevron after its word. Opens on: a choice in the recipient picker.
- `method-open`: a list below the payment method field. Each row has a method at the left and its time at the right. The method of the last payment has a Recent badge. Opens on: a click on the field.
- `more-actions`: a menu with 2 rows: edit the recipient, and pay a different recipient. Opens on: the button with 3 dots in the recipient box.
- `amount`: an amount field with the currency sign inside its frame, the account that pays with its balance, the date field with no icon, a line with the arrival time, and a switch that repeats the payment. From this step on, Back has a chevron before its word. Opens on: Next.
- `from-open`: a list of the other accounts below the account field. Each row has the name and the balance. Opens on: a click on the account field.
- `date-open`: a calendar with a date field, the month and 2 arrows. Days with no bank service are off. Opens on: a click on the date field.
- `purpose`: one field asks who or what the payment is for. A text field asks for a description, with a counter of the used and the allowed characters and one sentence of help below it. One check box adds more information. The step list has this step only for a method that needs it. Opens on: Next.
- `purpose-open`: a list of 6 purposes below the field. Opens on: a click on the field.
- `details`: a memo for the recipient with a counter, a field with one chip for each address that gets the receipt, a check box, a line, a closed group for bill details with a document glyph in a round wash, an internal note, and a drop zone for attachments. Each field is optional. Opens on: Next.
- `review`: a box with the name of the recipient and the amount in large digits. Below it, 4 groups of facts: the recipient and its bank, the account and the date, the memo, and the receipt. One sentence of consent sits above the foot. The last button names the action. Opens on: Next.

## Transitions

- Any step to `recipient`, and each other change of step. Trigger: Next, Back or a done step in the list. Moves: the content of the step moves to its place (transform). 500 ms, cubic-bezier(0.32, 0.72, 0, 1). measured duration and easing. The start place is estimated: 12 px below.
- `recipient` to `method-open`, `amount` to `from-open`, `purpose` to `purpose-open`. Trigger: a click on the field. Moves: the chevron turns 180 degrees (transform). 200 ms, cubic-bezier(0.35, 0, 0.25, 1). measured. The list shows at once.
- In `amount` and in `date-open`. Trigger: focus in the amount field or the date field. Moves: the focus ring shows (outline-color). 80 ms, linear. measured.
- `details` to `review`. Trigger: Next. Moves: 3 dots move in a wave while the step loads (animation sp_wave). 1500 ms for one cycle, cubic-bezier(0.05, 0.2, 0.35, 1), delays of 0, 100 and 200 ms. measured. The source also shows the dots when other steps load.
- `recipient` to `more-actions`. Trigger: a click on the button. Moves: nothing. The menu shows at once. measured.

## Hard cases

- A method that needs more facts: the step list gets one more step, such as the purpose of a wire. The other steps keep their order.
- A method change after the bank details exist: the bank details box asks for the facts that the new method needs.
- An amount above the balance: the source does not show it. A product puts one sentence below the amount field and stops Next.
- A date in the future: the calendar turns off the days with no bank service. The last button says that the payment is scheduled.
- A long memo: the counter below the field shows the used and the allowed characters.
- A person who goes back: each done step in the list is a link, and the typed values stay.
- Narrow screen: at 390 px the step list is one row above the content, and the foot stays at the bottom of the screen.

## Notes

- Each step asks for one kind of fact. The list at the left shows how many steps are left before the person starts.
- The method list shows the time of each method beside its name, so the person sees the cost of a choice in time.
- The review shows the full account numbers, not the short form. It is the last place to find a wrong digit.
- The last button names the action, such as Send wire. Each step before it says Next.
- The optional facts come late, in one step, so a simple payment needs 3 answers.
- New components in this sketch: `sketch-input-group` with `sketch-addon`, `sketch-counter`, `sketch-disc` and `sketch-button quiet`. New glyphs: `pin`, `document` and `document-up`.
- The capture did not open the list of the receipt field. Its chevron shows only a message in the sketch.
- Left out, because only the source has them: the product mark with the company name, the round upload button at the right edge, and the assistant button.
