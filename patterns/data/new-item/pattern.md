# New item

Captured: 2026-12-01, recorded by an agent. The 3 variations come from 3 earlier records of this library: a form, a set of steps and a form with a live preview.
Best for: a product where a person makes a new record, such as a ticket, a recipient, a payment or an invoice. The variation form asks on one page. The variation steps asks in steps. The variation live-preview shows the result beside the form.
Row opens: no rows.
Patterns: none
Related: `data/edit-dialog` changes one value of a record that exists. `layouts/focus-page` is the page that holds each variation. `pickers/record-picker` is the screen before the steps. `data/form-add-rows` is the list of rows in the form of the variation live-preview. `navigation/action-menu` opens the form. `communication/support-widget` shows the form in one narrow column. The template `data/form-single-column` is a general form, and the template `onboarding/steps` is a general setup in steps.

## Variations

The pattern is the 3 variations below. It has no other states. The name of each state starts with the name of its variation.

- `form`: one form on one page. Use it when the record needs few facts, or when the person must see each field at once.
- `steps`: one kind of fact in each step, and a review at the end. Use it when the record needs many facts and a wrong fact costs money.
- `live-preview`: the form in one half of the window, and the result in the other half. Use it when another person gets the result.

### `form` — One form on one page
File: sketch.html

Scenario: a person makes one record on one page, and the page shows each field at once. This sentence is for the owner to confirm.

The variation has 3 sub-variations. Each is a present record of this library.

- `with-help`: a ticket form with a box of help articles beside it. States: `form-with-help-empty`, `form-with-help-articles-loading`, `form-with-help-field-focus`, `form-with-help-description-focus`, `form-with-help-select-open`, `form-with-help-ready`.
- `groups`: a long form in named groups, with its buttons in a foot. States: `form-groups-form`, `form-groups-errors`.
- `short`: a card with 3 fields, and a switch that shows the optional fields. States: `form-short-form`, `form-short-errors`, `form-short-more-details`.

#### `with-help` — New ticket form

Best for: a customer portal of a support team, where a customer sends a new ticket with a subject, a description and a few fields that the team chose, and sees help articles before the customer sends it.

Row opens: no rows.

Related: `navigation/action-menu` opens this page. `data/filterable-list` is the page that the back link opens. `communication/support-widget` shows the same form in one narrow column. `communication/message-box` is a field for a message with an attach button and a send button. The variation steps is a form in steps.

The layout comes from frames of a public video. The motion values come from a record of a public form of the same product.

##### States

- `form-with-help-empty`: a back link, the logo and the name of the form stand above one column of fields. The name and the e-mail of the customer are filled, and the e-mail is off. The subject and the description are empty. The description is a plain text field, and one button below it attaches a file or an image. 2 fields open a list of values. The last field is for a page address, with a help text in its label. The button "Submit" has the width of the column and is off. A pale box at the right has 2 links to help articles. Opens on: a click on a row of `navigation/action-menu`.
- `form-with-help-articles-loading`: 3 grey lines stand in the place of the article links. Opens on: the load of the page.
- `form-with-help-field-focus`: the frame of the subject field is dark. Opens on: a click on the field, or the Tab key.
- `form-with-help-description-focus`: the frame of the description is dark. Opens on: a click in the description.
- `form-with-help-select-open`: a list stands at the field "Product". It has a search field with the focus, and one row for each value. Each value is a small tag. The first row has a wash. Opens on: a click on the field.
- `form-with-help-ready`: each field with a star has a value, and the button is on. The chosen product shows as a tag in its field. Opens on: the last value that the form needs.

##### Transitions

- `form-with-help-empty` to `form-with-help-field-focus`. Trigger: a click on a text field. Moves: the frame of the field gets dark (border-color). 100 ms, cubic-bezier(0.4, 0, 0.2, 1). measured. The same value plays when the focus leaves the field.
- `form-with-help-field-focus` to `form-with-help-description-focus`. Trigger: a click in the description. Moves: the frame of the description gets dark (border-color). 75 ms, cubic-bezier(0.4, 0, 0.2, 1). measured.
- `form-with-help-empty` to `form-with-help-select-open`. Trigger: a click on a field with a list. Moves: the list goes from clear to solid (opacity, filter). 100 ms, ease-out. measured duration and easing. The start value of the filter is not known, and the sketch starts at a blur of 2 px. A row under the pointer gets its wash (background-color). 100 ms, ease. measured.
- `form-with-help-select-open` to `form-with-help-empty`. Trigger: Escape, a click on a value, or a click out of the list. Moves: the list goes from solid to clear (opacity, filter). 100 ms, ease-out. measured. The list stays in the page for 110 ms (display). measured.
- `form-with-help-articles-loading` to `form-with-help-empty`. Trigger: the articles arrive. Moves: nothing. The links take the place of the grey lines at once. The source shows the grey lines for about 270 ms. This is a load time. estimated from frames of a 1920 by 1080 video at 30 frames in a second.

The capture script read each measured value from the live form at 1280 by 900 px. It pressed and pointed only, and typed nothing. The source has one more value that the sketch does not play: the list changes the property `overlay` in 100 ms when it closes. The list of the sketch is not in the top layer, so this property does nothing there.

##### Hard cases

- A field with no value at "Submit": not known. The capture sent no form, so it shows no error text.
- After "Submit": not known, for the same reason. The button of the sketch shows a short message.
- A search with no match: the capture typed nothing. The sketch shows one line, "No value matches the search."
- A field that is not needed: its label says so in brackets, and it has no star.
- A long list of values: the search field stays above the values.
- Narrow screen: the box of articles moves below the form. The video is 1920 px wide, so this is the choice of the agent. The narrow form of `communication/support-widget` shows the same fields in one column.

##### Notes

- The form fills the name and the e-mail from the account. The e-mail is off, so a ticket always belongs to the account that sent it.
- A star after the label marks each field that the form needs. The label of a field that is not needed says what to do when the customer is not sure.
- The articles stand beside the form, not before it. A customer can read an answer and send no ticket.
- The page of the video and the live form show the same controls with small differences. The field with a list has the placeholder "Search" in the video, and a chevron on the live form. The sketch draws the live form, because the record shows its open list. The live form has a language switch at the top right. The sketch leaves it out.
- Drawn by the agent, because the capture typed nothing and chose no value: the state `form-with-help-ready`, the value as a tag in its field, and the line for a search with no match. The source shows a pale "Submit" on the empty form, and the agent reads this as off.
- The description of the source has a row of tools inside its frame: 6 format tools, emoji and attach. The owner decided that the pattern needs no format tools and keeps only attach. So the sketch draws the text area of the kit and one button "Attach" below it. The button shows a short message.
- The button "Attach" takes a file or an image. In the source it is a paperclip with no words, at the left below the text. The words are the choice of the agent.
- Left out, because only the source has it: the foot line with the logo of the vendor.
- Local components: `sketch-combobox` with `sketch-combobox-list`, `sketch-skeleton`, `sketch-link`. Glyphs: `paperclip`, `document`.

#### `groups` — Create recipient form

Best for: a money product where a person adds a party to pay, and the product needs the legal name and the legal address of that party before the first payment.

Row opens: no rows.

Related: `pickers/record-picker` has the button that opens this form. The variation steps asks for the method and the bank details after this form. `data/record-table` lists the recipients. The template `data/form-single-column` is a general form.

##### States

- `form-groups-form`: a full page with a close button and no navigation. The form has 2 named groups. The profile group has a choice between a person and a business, the legal name, an optional e-mail with its use below it, an optional short name with its use below it, and a switch that asks the recipient for tax documents, with an information button beside it. The address group has the country, the street, an optional second line, the city, the state and the postal code. The foot stays at the bottom with Go back and Create recipient. Opens on: Create recipient in the recipient picker or in the list of recipients.
- `form-groups-errors`: each required field with no answer has a thick border and one sentence below it. A line above the foot gives the count of fields that need an answer. The source shows no error state, so the sketch draws this state. Opens on: Create recipient with empty fields.

##### Transitions

- `form-groups-form` to `form-groups-errors`. Trigger: Create recipient. Moves: nothing. The sentences show at once. estimated. The capture has no record for this change.

##### Hard Cases

- A recipient in another country: the country field changes the address fields below it. The state field shows only for a country that has states.
- A recipient with a trade name: the legal name goes to the bank. The short name is only for the person's own lists, and the line below the field says so.
- No e-mail: the recipient gets no receipt. The line below the field says what the e-mail is for.
- A name that already exists: the source does not show it. A product names the recipient that has the same name and offers to open it.
- Narrow screen: at 390 px the 2 choices of the profile stay side by side, and the foot stays at the bottom.

##### Notes

- The form asks only who the recipient is and where they are. It has no bank fields. The payment steps ask for the bank details with the method.
- Each optional field has the word optional in its label and one line that says what it is for.
- The choice between a person and a business is the first question, because it decides the meaning of the legal name.
- The foot stays in view, so the person can save from any place in a long form.
- Drawn by the agent, because the capture did not open it: the text behind the information button.
- Left out, because only the source has them: the product mark with the company name and the assistant button.

#### `short` — Transfer form

Best for: a money product where a person moves an amount between 2 of their own accounts, and needs no recipient, method or purpose.

Row opens: no rows.

Related: The variation steps pays another party in steps. `pickers/rule-start-dialog` makes the rule behind the last row of this form. `data/record-table` has the button that opens this form. `pickers/option-row-cards` is the row card below the form. The template `data/form-single-column` is a general form.

##### States

- `form-short-form`: a full page with a close button and no navigation. One card has a heading, an amount field, an account field for the start, an account field for the end, a switch for more details, and the buttons Back and Next. The amount field has the currency sign inside its frame, before the digits. Next has a chevron after its word. Below the card, one row card leads to a transfer rule: a glyph in a round wash, the words and a chevron. Opens on: Transfer in the menu of the top bar, or Transfer funds on the accounts page.
- `form-short-errors`: each empty field has a thick border and one sentence below it, after a warning mark. Each sentence moves the parts below it down by one line. The source does the same. The focus is in the first field with an error. Opens on: Next with empty fields.
- `form-short-more-details`: the switch is on, and 2 optional fields show below it: the date and a note. The buttons and the row card move down by the height of the 2 fields. The source has the switch, but the capture did not turn it on. The sketch draws this state, and the 2 fields are the choice of the agent. Opens on: the switch.

##### Transitions

- `form-short-form` to `form-short-errors`. Trigger: Next. Moves: the sentences show at once, and the parts below each sentence move down. measured. The recorder read no transition on the form.
- `form-short-form` to `form-short-more-details`. Trigger: the switch. Moves: the fields show at once, and the parts below them move down. estimated.

##### Hard Cases

- The same account in both fields: the source does not show it. The sketch removes the chosen start account from the list of the end account.
- An amount above the balance of the start account: the source does not show it. Each row of the account list shows the balance, so the person sees the limit before the error.
- One account only: a transfer needs 2 accounts. A product offers to open or to link a second account.
- A wrong amount format: the sentence below the field says which format the field needs.
- Narrow screen: at 390 px the card takes the width of the screen.

##### Notes

- A transfer between own accounts is one short form, not the steps of a payment. The person gives 3 answers.
- The optional facts stay behind a switch, so the common transfer shows 3 fields.
- The row below the card offers the rule at the moment when a person does the same transfer by hand.
- Each error sits below its own field and says what to do.
- New components in this sketch: `sketch-input-group` with `sketch-addon`, `sketch-row-card` and `sketch-disc`. New glyph: `repeat`.
- Left out, because only the source has them: the product mark with the company name and the assistant button.

### `steps` — Send payment steps
File: sketch-steps.html

Scenario: a person makes a record with many facts, gives one kind of fact in each step, and checks them in a review. This sentence is for the owner to confirm.

Best for: a payment to another party, where a person must set the method, the amount, the date and the notes, and check each fact before the money leaves.

Row opens: no rows.

Related: `pickers/record-picker` is the screen before these steps. The sub-variation short of the variation form moves money between the person's own accounts on one screen. The template `onboarding/steps` is a general setup in steps. The template `data/checkout-one-page` is a purchase on one page.

#### States

- `steps-recipient`: a full page with a close button and no navigation. A list at the left names the steps, and the current step has a mark. The middle column has the recipient with its e-mail, last payment and address, a payment method field with the time and the fee below it, and the bank details of the recipient with a quiet Edit button. The address has a pin glyph in a round wash. The foot has Go back and Next, and Next has a chevron after its word. Opens on: a choice in the recipient picker.
- `steps-method-open`: a list below the payment method field. Each row has a method at the left and its time at the right. The method of the last payment has a Recent badge. Opens on: a click on the field.
- `steps-more-actions`: a menu with 2 rows: edit the recipient, and pay a different recipient. Opens on: the button with 3 dots in the recipient box.
- `steps-amount`: an amount field with the currency sign inside its frame, the account that pays with its balance, the date field with no icon, a line with the arrival time, and a switch that repeats the payment. From this step on, Back has a chevron before its word. Opens on: Next.
- `steps-from-open`: a list of the other accounts below the account field. Each row has the name and the balance. Opens on: a click on the account field.
- `steps-date-open`: a calendar with a date field, the month and 2 arrows. Days with no bank service are off. Opens on: a click on the date field.
- `steps-purpose`: one field asks who or what the payment is for. A text field asks for a description, with a counter of the used and the allowed characters and one sentence of help below it. One check box adds more information. The step list has this step only for a method that needs it. Opens on: Next.
- `steps-purpose-open`: a list of 6 purposes below the field. Opens on: a click on the field.
- `steps-details`: a memo for the recipient with a counter, a field with one chip for each address that gets the receipt, a check box, a line, a closed group for bill details with a document glyph in a round wash, an internal note, and a drop zone for attachments. Each field is optional. Opens on: Next.
- `steps-review`: a box with the name of the recipient and the amount in large digits. Below it, 4 groups of facts: the recipient and its bank, the account and the date, the memo, and the receipt. One sentence of consent sits above the foot. The last button names the action. Opens on: Next.

#### Transitions

- Any step to `steps-recipient`, and each other change of step. Trigger: Next, Back or a done step in the list. Moves: the content of the step moves to its place (transform). 500 ms, cubic-bezier(0.32, 0.72, 0, 1). measured duration and easing. The start place is estimated: 12 px below.
- `steps-recipient` to `steps-method-open`, `steps-amount` to `steps-from-open`, `steps-purpose` to `steps-purpose-open`. Trigger: a click on the field. Moves: the chevron turns 180 degrees (transform). 200 ms, cubic-bezier(0.35, 0, 0.25, 1). measured. The list shows at once.
- In `steps-amount` and in `steps-date-open`. Trigger: focus in the amount field or the date field. Moves: the focus ring shows (outline-color). 80 ms, linear. measured.
- `steps-details` to `steps-review`. Trigger: Next. Moves: 3 dots move in a wave while the step loads (animation sp_wave). 1500 ms for one cycle, cubic-bezier(0.05, 0.2, 0.35, 1), delays of 0, 100 and 200 ms. measured. The source also shows the dots when other steps load.
- `steps-recipient` to `steps-more-actions`. Trigger: a click on the button. Moves: nothing. The menu shows at once. measured.

#### Hard cases

- A method that needs more facts: the step list gets one more step, such as the purpose of a wire. The other steps keep their order.
- A method change after the bank details exist: the bank details box asks for the facts that the new method needs.
- An amount above the balance: the source does not show it. A product puts one sentence below the amount field and stops Next.
- A date in the future: the calendar turns off the days with no bank service. The last button says that the payment is scheduled.
- A long memo: the counter below the field shows the used and the allowed characters.
- A person who goes back: each done step in the list is a link, and the typed values stay.
- Narrow screen: at 390 px the step list is one row above the content, and the foot stays at the bottom of the screen.

#### Notes

- Each step asks for one kind of fact. The list at the left shows how many steps are left before the person starts.
- The method list shows the time of each method beside its name, so the person sees the cost of a choice in time.
- The review shows the full account numbers, not the short form. It is the last place to find a wrong digit.
- The last button names the action, such as Send wire. Each step before it says Next.
- The optional facts come late, in one step, so a simple payment needs 3 answers.
- New components in this sketch: `sketch-input-group` with `sketch-addon`, `sketch-counter`, `sketch-disc` and `sketch-button quiet`. New glyphs: `pin`, `document` and `document-up`.
- The capture did not open the list of the receipt field. Its chevron shows only a message in the sketch.
- Left out, because only the source has them: the product mark with the company name, the round upload button at the right edge, and the assistant button.

### `live-preview` — Form with a live preview
File: sketch-live-preview.html

Scenario: a person makes a record that a customer gets, such as a document, and sees the result beside the form. This sentence is for the owner to confirm.

The variation has 2 sub-variations. Each is a present record of this library.

- `steps`: an invoice in 2 steps, with 3 preview tabs in step 2. States: `live-preview-steps-start`, `live-preview-steps-option-picked`, `live-preview-steps-editor`, `live-preview-steps-customer-menu`, `live-preview-steps-price-typed`, `live-preview-steps-preview-payer-page`, `live-preview-steps-preview-email`.
- `one-form`: one form in 4 named groups, with its result beside it. States: `live-preview-one-form-form`, `live-preview-one-form-choices-changed`, `live-preview-one-form-custom-expiry`.

#### `steps` — Create an invoice

Best for: a product that lets a business ask its customers for money, where a person writes an invoice and must see the document, the page that the payer opens and the e-mail before anything is sent.

Row opens: no rows.

Related: `account/live-preview-signup` shows a live preview beside a sign-up form. The sub-variation one-form uses the same split window with a preview for a card. `onboarding/feature-tour` is the page that starts this flow. `data/form-add-rows` is the list of the lines of the invoice. `data/filterable-list` collects the bills that a business gets, in its variation stage-tabs, and this flow makes the invoice that a business sends.

##### States

- `live-preview-steps-start`: the flow takes the full window, split in 2 halves. The left half is one narrow column: the question as the title, a customer field with the label "Name", and "Compare options" with 3 choice cards. Each card has a radio mark, a title and one sentence. The first card is on. The card of the recurring series has a badge at its right, because it needs a paid plan. Below the cards, a dashed box drafts the invoice from a file. Back and Next are at the foot of the left half, above a line, at the right edge of the column. The right half is a quiet ground with the close button at its top right and the invoice document, with grey bars for each fact that the form does not have yet. Opens on: Create an invoice.
- `live-preview-steps-option-picked`: the second card is on. It has the dark border and the fill, and the first card is quiet again. The badge keeps its place. Opens on: a click on a card.
- `live-preview-steps-editor`: the title is "Invoice setup". The form has the customer, the currency, one line with a handle, the item, the quantity, the unit price with the currency sign inside the field, and a remove button. Below the line are a soft "Add line item" button, "Add sales tax" as a text button, the total under a rule, a memo, an attachment link and the account that gets the money. The preview has 3 tabs above it: Invoice, Payer page and E-mail. Next is off. Opens on: Next in `live-preview-steps-start`.
- `live-preview-steps-customer-menu`: the customer field has a ring and a fill, and its arrow points up. A menu under it lists the customers, and "Add new customer" is the last item. Opens on: a click on the customer field.
- `live-preview-steps-price-typed`: the form has 2 lines, and the first line has a price. The total under the lines and the preview show the amount. The second line is still grey bars in the preview. Opens on: Add line item, then a price in the first line.
- `live-preview-steps-preview-payer-page`: the preview shows the page that the payer opens, inside the frame of a browser window: who sent the invoice, a box with the amount, the due date and a small picture of the invoice, a download button, and the payment methods as a list of 3 rows with a glyph each. Opens on: the Payer page tab.
- `live-preview-steps-preview-email`: the preview shows the e-mail. The send day is above the letter, with a calendar glyph. The letter has the subject, the preview text, the receiver and the sender, then a headline, one sentence with the amount and the due date, a box with the amount, and a Pay invoice button. Opens on: the E-mail tab.

##### Transitions

- `live-preview-steps-start` to `live-preview-steps-option-picked`. Trigger: click on a choice. Moves: the choice changes its fill, its border and its text ink. 100 ms, cubic-bezier(0.35, 0, 0.5, 1). Measured.
- `live-preview-steps-start` to `live-preview-steps-option-picked`. Trigger: the same click. Moves: the grey bars of the preview pulse while the preview loads. 1000 ms for each pulse, ease. Measured.
- `live-preview-steps-editor` to `live-preview-steps-customer-menu`. Trigger: click on the customer field. Moves: the arrow of the field turns. 200 ms, cubic-bezier(0.35, 0, 0.25, 1). Measured.
- `live-preview-steps-editor` to `live-preview-steps-customer-menu`. Trigger: the same click. Moves: the field changes its fill and its ring. 80 ms, linear. Measured.
- `live-preview-steps-editor` to `live-preview-steps-price-typed`, `live-preview-steps-preview-payer-page` and `live-preview-steps-preview-email`. The capture read no transition. The preview changes at once.

##### Hard cases

- Fact that the form does not have yet: the preview shows a grey bar in its place. It does not show an empty space or a sample value.
- No customer yet: the menu has only "Add new customer". The capture shows this case.
- Next that is off: the button is pale, and the source gives no reason. The sketch gives none.
- Long item name: the name breaks in the preview, and the amounts keep their columns.
- Narrow screen: the preview goes under the form, and each line of the invoice takes 2 rows. The source has no phone layout.
- One line only: the remove button and the handle of the line are off.
- Order of the lines: a drag of the handle moves a line, and the up and down arrow keys do the same on the handle.

##### Notes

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

#### `one-form` — Create a card

Best for: a product that gives payment cards to the people of a business, where an admin makes a card for a person and sets its type and its spend limit before the card exists.

Row opens: no rows.

Related: `account/live-preview-signup` shows a live preview beside a sign-up form. The sub-variation steps uses the same split window for an invoice. `data/list-with-pane` is a list of records with a pane, and this form returns to a list of that kind.

##### States

- `live-preview-one-form-form`: the flow takes the full window in 2 halves. The left half has the mark and the name of the company, the title, and 4 named groups: basics, type, spend controls and expiration. The name of each group stands in its own column on the left. Create card stays at the foot of the left half. The right half is a quiet ground with a close button at the top right. It shows a plain block in the place of the card face above a box with 4 facts, the label on the left and the value on the right. Opens on: Create card in the card list.
- `live-preview-one-form-choices-changed`: the fields have other answers, and the preview shows them: the type with the usage, the nickname and the limit with its period. The source has this state, but the capture did not change a field. The sketch draws it. Opens on: each change of a field.
- `live-preview-one-form-custom-expiry`: the check box is on, a date field shows below it, and the preview shows the date. The source shows only the check box. The sketch draws this state. Opens on: the check box "Set a custom card expiration date".

##### Transitions

- The capture read no transition in this form. Each change shows at once.

##### Hard Cases

- Long nickname: the preview shows it on 2 lines. The face of the card shows only the name of the person and the company.
- Two usages at the same time: the sketch lets a person check both. Decide in the product if one excludes the other.
- Narrow screen: the preview goes below the form, the close button stays at the top right, and the action stays at the foot of the window.
- Limit of zero or no limit: the sketch does not draw it. Refuse an empty limit with a sentence below the field.
- Date field: its space is kept while the field is hidden, so the preview on a narrow screen does not move.

##### Notes

- The preview shows the result of each choice at once. The admin sees the card before it exists, so a wrong type or limit shows before Create card.
- Each pair of types is 2 choice cards with a radio mark, side by side. The full card is the target, and the chosen card has a thick border.
- Each optional usage is a choice card with a check mark, at full width, with a help button after its name. The help button opens a small box and does not change the check mark.
- The limit field has the currency sign inside the field, before the value. The name of the field follows the limit type, and the preview uses the same words.
- The expiration has a good default. One check box opens the date field only for the person who needs it.
- The groups have names in their own column, so a long form scans as 4 short ones.
- An earlier sketch of this pattern had one sentence below each type, one check box in place of the 2 usage cards, the currency sign outside the field, and an error state for an empty cardholder. No capture shows these parts, and the cardholder field of the source always has a value. They are removed.
- Drawn by the agent, with the reason: the words of the 2 help boxes, because the capture did not open them. The usage in the Type fact of the preview, so that each check box has a result that shows. The options of the 3 lists below their first value, because the capture did not open the lists. The names, the amounts and the dates are samples.
- The preview shows a plain block in the place of the card face, because the library shows no payment details.

## Notes

- The 3 variations were 3 patterns of an earlier category for tasks. The owner made them one pattern, because each is a way to make a new record.
- The states, the words and the motion of each variation did not change in the merge. Only the name of each state has the name of its variation before it.
- `sketch-input-group` with `sketch-addon` is the field with a currency sign in the variations form and steps. It holds a kit input. The variation live-preview has a local frame of the same look that holds a plain input.
- In the sub-variation one-form of live-preview, the earlier sketch had the 2 halves side by side at each width. The merge gave back its 2 width steps: the names of the groups stand in their own column from 600 px, and the 2 halves stand side by side from 1000 px. Below 1000 px the preview goes below the form, as the hard case says.
