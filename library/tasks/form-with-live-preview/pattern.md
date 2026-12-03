# Create an invoice

Captured: 2026-12-01, recorded by an agent
Best for: a product that lets a business ask its customers for money, where a person writes an invoice and must see the document, the page that the payer opens and the e-mail before anything is sent.
Row opens: no rows
Related: `account/live-preview-signup` shows a live preview beside a sign-up form. `tasks/form-with-live-preview` uses the same split window with a preview for a card. `onboarding/feature-tour` is the page that starts this flow. `data/filterable-list` collects the bills that a business gets, in its variation stage-tabs, and this flow makes the invoice that a business sends.

## States

- `start`: the flow takes the full window, split in 2 halves. The left half is one narrow column: the question as the title, a customer field with the label "Name", and "Compare options" with 3 choice cards. Each card has a radio mark, a title and one sentence. The first card is on. The card of the recurring series has a badge at its right, because it needs a paid plan. Below the cards, a dashed box drafts the invoice from a file. Back and Next are at the foot of the left half, above a line, at the right edge of the column. The right half is a quiet ground with the close button at its top right and the invoice document, with grey bars for each fact that the form does not have yet. Opens on: Create an invoice.
- `option-picked`: the second card is on. It has the dark border and the fill, and the first card is quiet again. The badge keeps its place. Opens on: a click on a card.
- `editor`: the title is "Invoice setup". The form has the customer, the currency, one line with a handle, the item, the quantity, the unit price with the currency sign inside the field, and a remove button. Below the line are a soft "Add line item" button, "Add sales tax" as a text button, the total under a rule, a memo, an attachment link and the account that gets the money. The preview has 3 tabs above it: Invoice, Payer page and E-mail. Next is off. Opens on: Next in `start`.
- `customer-menu`: the customer field has a ring and a fill, and its arrow points up. A menu under it lists the customers, and "Add new customer" is the last item. Opens on: a click on the customer field.
- `price-typed`: the form has 2 lines, and the first line has a price. The total under the lines and the preview show the amount. The second line is still grey bars in the preview. Opens on: Add line item, then a price in the first line.
- `preview-payer-page`: the preview shows the page that the payer opens, inside the frame of a browser window: who sent the invoice, a box with the amount, the due date and a small picture of the invoice, a download button, and the payment methods as a list of 3 rows with a glyph each. Opens on: the Payer page tab.
- `preview-email`: the preview shows the e-mail. The send day is above the letter, with a calendar glyph. The letter has the subject, the preview text, the receiver and the sender, then a headline, one sentence with the amount and the due date, a box with the amount, and a Pay invoice button. Opens on: the E-mail tab.

## Transitions

- `start` to `option-picked`. Trigger: click on a choice. Moves: the choice changes its fill, its border and its text ink. 100 ms, cubic-bezier(0.35, 0, 0.5, 1). Measured.
- `start` to `option-picked`. Trigger: the same click. Moves: the grey bars of the preview pulse while the preview loads. 1000 ms for each pulse, ease. Measured.
- `editor` to `customer-menu`. Trigger: click on the customer field. Moves: the arrow of the field turns. 200 ms, cubic-bezier(0.35, 0, 0.25, 1). Measured.
- `editor` to `customer-menu`. Trigger: the same click. Moves: the field changes its fill and its ring. 80 ms, linear. Measured.
- `editor` to `price-typed`, `preview-payer-page` and `preview-email`. The capture read no transition. The preview changes at once.

## Hard cases

- Fact that the form does not have yet: the preview shows a grey bar in its place. It does not show an empty space or a sample value.
- No customer yet: the menu has only "Add new customer". The capture shows this case.
- Next that is off: the button is pale, and the source gives no reason. The sketch gives none.
- Long item name: the name breaks in the preview, and the amounts keep their columns.
- Narrow screen: the preview goes under the form, and each line of the invoice takes 2 rows. The source has no phone layout.
- One line only: the remove button and the handle of the line are off.
- Order of the lines: a drag of the handle moves a line, and the up and down arrow keys do the same on the handle.

## Notes

- The window has 2 halves with one job each. The left half asks, and the right half shows the result. The buttons that go on are at the foot of the half that asks.
- The preview has the 3 things that the customer of the business gets: the document, the payment page and the e-mail. The person checks each one before the send.
- A grey bar marks each fact that is missing. The person sees what is left to fill without a list of errors.
- The total shows 2 times, under the lines and in the preview, and both change while the person types.
- The first step is one question with 3 answers. Each answer is a card with one sentence that says when to use it. A badge on a card says that the answer needs a paid plan, before the click.
- The dashed box is a second way into the same form. It sits below the answers, so it does not compete with them.
- "Add new customer" is in the menu of the field, so the person does not leave the form.
- The customer that the person picks in step 1 stays in step 2.
- An earlier sketch of this pattern had one column with the close button beside the title, choices without a badge, no customer field and no dashed box in step 1, and buttons with a border. It also changed the title of the document with the choice, and no capture shows that. The owner asked for the layout of the source, and this sketch has it.
- An earlier sketch of this pattern had a sentence above the buttons that gave the reason of the disabled Next button. It came from a rule for sketches that asks for the reason of a disabled control. No capture shows the sentence, and it is removed.
- Drawn by the agent, with the reason: Next is on in step 1, so that a person can walk the flow. The source shows it pale there. The move of a line with the arrow keys, because a handle needs a keyboard way. The word on the badge, the names, the amounts and the accounts are samples.
- Left out, because only the source has them: the moving border of the dashed box, the name and the mark of the assistant, a second preview that shows behind the document in step 1, a flag in the currency field, and the address in the bar of the browser frame.

## Variations

- `steps`: the invoice states `start`, `option-picked`, `editor`, `customer-menu`, `price-typed`, `preview-payer-page` and `preview-email` above.

### `one-form` — Create a card

Best for: a product that gives payment cards to the people of a business, where an admin makes a card for a person and sets its type and its spend limit before the card exists.

Row opens: no rows

Related: `account/live-preview-signup` shows a live preview beside a sign-up form. `tasks/form-with-live-preview` uses the same split window for an invoice. `data/list-with-pane` is the list that this form returns to. `data/list-with-pane` shows the card after it exists.

#### States

- `one-form-form`: the flow takes the full window in 2 halves. The left half has the mark and the name of the company, the title, and 4 named groups: basics, type, spend controls and expiration. The name of each group stands in its own column on the left. Create card stays at the foot of the left half. The right half is a quiet ground with a close button at the top right. It shows the face of the card above a box with 4 facts, the label on the left and the value on the right. Opens on: Create card in the card list.
- `one-form-choices-changed`: the fields have other answers, and the preview shows them: the name on the face, the type with the usage, the nickname and the limit with its period. The source has this state, but the capture did not change a field. The sketch draws it. Opens on: each change of a field.
- `one-form-custom-expiry`: the check box is on, a date field shows below it, and the preview shows the date. The source shows only the check box. The sketch draws this state. Opens on: the check box "Set a custom card expiration date".

#### Transitions

- The capture read no transition in this form. Each change shows at once.

#### Hard Cases

- Long nickname: the preview shows it on 2 lines. The face of the card shows only the name of the person and the company.
- Two usages at the same time: the sketch lets a person check both. Decide in the product if one excludes the other.
- Narrow screen: the preview goes below the form, the close button stays at the top right, and the action stays at the foot of the window.
- Limit of zero or no limit: the sketch does not draw it. Refuse an empty limit with a sentence below the field.
- Date field: its space is kept while the field is hidden, so the preview on a narrow screen does not move.

#### Notes

- The preview shows the result of each choice at once. The admin sees the card before it exists, so a wrong type or limit shows before Create card.
- Each pair of types is 2 choice cards with a radio mark, side by side. The full card is the target, and the chosen card has a thick border.
- Each optional usage is a choice card with a check mark, at full width, with a help button after its name. The help button opens a small box and does not change the check mark.
- The limit field has the currency sign inside the field, before the value. The name of the field follows the limit type, and the preview uses the same words.
- The expiration has a good default. One check box opens the date field only for the person who needs it.
- The groups have names in their own column, so a long form scans as 4 short ones.
- An earlier sketch of this pattern had one sentence below each type, one check box in place of the 2 usage cards, the currency sign outside the field, and an error state for an empty cardholder. No capture shows these parts, and the cardholder field of the source always has a value. They are removed.
- Drawn by the agent, with the reason: the words of the 2 help boxes, because the capture did not open them. The usage in the Type fact of the preview, so that each check box has a result that shows. The options of the 3 lists below their first value, because the capture did not open the lists. The names, the amounts and the dates are samples.
- Left out, because only the source has them: the art of the card in the preview and the mark of the card network.
