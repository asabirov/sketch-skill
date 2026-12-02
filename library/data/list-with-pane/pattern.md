# Card detail pane

Captured: 2026-12-01, recorded by an agent
Best for: a product that gives payment cards to the people of a business, where a cardholder or an admin checks one card: its spend against its limit, its number, and the controls to freeze it or change the limit.
Row opens: no rows
Related: `data/list-with-pane` is the list that opens this pane. `tasks/form-with-live-preview` makes a card. The template `detail/properties-panel` is a general pane of facts for a record. `settings/fact-rows` changes a fact in its row, and this pane changes the limit in a dialog.

## States

- `pane`: the head has 2 sides. The name of the card and its holder are on the left. The amount and the words "Spent today" are on the right. Below them are a meter, the Show details control with the short limit text, the face of the card with a masked number, 3 text buttons in one row, the facts with the label on the left and the value on the right, and the billing address with a copy button. Opens on: a click on a card in the list.
- `details-shown`: a box with the spend facts of the meter: the limit, the posted amount, the pending amount and the amount that is available. The control says "Hide details", and the short limit text is gone. Opens on: Show details.
- `number-shown`: the face shows the full number, the expiry date and the security code in the place of the dots. The source has a control with the words "Click to reveal". The capture did not use it, because it shows a real card number. The sketch draws this state. Opens on: a click on the number line of the face.
- `more-menu`: a menu with 5 actions, each with a glyph: Edit nickname, Restrict to merchant, Restrict merchant types, Edit limit and Reset PIN. Opens on: More.
- `limit-edit`: a small dialog with the title "Edit card limits", a limit type, a spend limit with a currency sign before the value, a check box for a temporary change, Cancel and Save limit. The pane fades behind the dialog. Save limit is disabled until a value changes. Opens on: the pencil beside the limit, or Edit limit in the More menu.
- `frozen`: a Frozen badge on the face, a dashed face, and Unfreeze in place of Freeze. The source shows a frozen card only in the list. The sketch draws this state. Opens on: Freeze.

## Transitions

- Show details: the arrow turns in 350 ms, ease. The spend facts open with max-height and opacity in 350 ms, ease-out. The short limit text moves in 350 ms, ease, and its opacity changes in 350 ms, ease-out. Measured.
- Limit dialog: the parts of the pane behind the dialog change opacity in 350 ms, ease. The focus line of the limit field changes in 80 ms, linear. Measured.
- The source also makes the head of the pane taller in 450 ms, ease-out, and this pushes the face down. The sketch does not do it, so `transitions.json` leaves that entry out.
- The capture read no transition for the More menu. The move of the pane into the page belongs to `data/list-with-pane`.

## Hard cases

- No spend today: the amount is zero, the meter is empty, and the full limit shows as available.
- Limit reached: the sketch does not draw it. Keep the amount and say "Limit reached" beside the meter in words.
- Frozen card: the number stays available to read, and each control keeps its place.
- Long card name: the name takes a second line, and the amount stays at the top right.
- Narrow screen: the pane takes the full width, and the 3 actions stay in one row.
- New limit with more digits: only the value and its pencil change their place.

## Notes

- The pane answers 3 questions in order: how much did this card spend, what is its number, and what can I change.
- The head uses both sides. The words are on the left, and each number is on the right, so the eye finds the amount at the same place for each card.
- No state moves another part. The owner asked for this. In the source, the spend facts push the face down. In the sketch, the box lies over the top of the face, and the parts below keep their place.
- The limit changes in a dialog, as in the source. The pane does not get a field, so its rows do not change their height.
- The number is masked until a person asks for it. The number, the date and the code show in the same place and have the same width as the dots.
- Freeze is one click and can be undone, so it needs no dialog.
- The 3 actions are text buttons without a border and without a fill, each with a glyph or an arrow. The pane has one loud part, and that is the amount.
- An earlier sketch of this pattern had a line of text beside the disabled Save limit button. It came from a rule for sketches that asks for the reason of a disabled control. No capture shows the line, and it is removed. The dialog has only Cancel and Save limit, as in the source.
- Drawn by the agent, with the reason: the solid, hatched and empty marks of the meter replace the 3 colours of the source, because a sketch has one ink. The second limit type "Monthly" is a sample, because the capture did not open the list. The amounts, the names and the address are samples.
- Left out, because only the source has them: the mark of the card network, the art of the card, a mailing state for a physical card, and the part of the More menu below its line, which the capture cuts.

## Variations

### `pane-pushes` — Card list

Best for: a product that gives payment cards to the people of a business, where an admin scans each person's cards and the spend of each card, and opens one card without leaving the others.

Row opens: in a pane

Related: `data/list-with-pane` is the pane that a row opens, and this sketch draws it as a plain box. `onboarding/feature-banner` is the banner above the tabs. The state `ghost-rows` of `data/empty-state` is the form of the empty second tab. `tasks/form-with-live-preview` is the form behind Create card. `data/filter-bar` is the menu that Add filter opens. `settings/members-list` lists people, and its row opens the page of the person.

#### States

- `pane-pushes-list`: the title with a soft Create card button on the right. Below it are a banner about a new feature, 2 tabs, a soft Add filter button with the words "No filters applied" after a thin line, and the table. Each row is one card: a small picture of the card, the last 4 digits, a state word such as Frozen, the spend of the month, the type and the account that pays. The name of the cardholder shows one time for all cards of that person, with a "You" badge for the person who reads. Opens on: the Cards item of the main menu.
- `pane-pushes-card-open`: the full row has a fill, from the name of the cardholder to the end of the table. The number keeps its weight. A small arrow stands between the table and the pane, on the line of the row. The table is narrower and shows only the cardholder and the card. The pane of the card stands beside the table. Opens on: a click on a row.
- `pane-pushes-subscriptions-empty`: the second tab is chosen. It has the same filter line, the head of its table, pale rows without data, and 2 lines of words in the centre of the rows. Opens on: the Subscriptions tab.
- `pane-pushes-banner-closed`: the banner is gone, and the tabs stand below the title. The capture did not click the close button. The sketch draws this state. Opens on: the close button of the banner.

#### Transitions

- `pane-pushes-list` to `pane-pushes-card-open`. Trigger: click on a row. Moves: the pane goes from clear to solid and moves into place. 350 ms, ease. Measured.
- `pane-pushes-list` to `pane-pushes-card-open`. Trigger: the same click. Moves: the table changes its width, and the 3 last columns close with `max-width`, `opacity` and `padding`. 350 ms, ease. Measured. The cardholder, the card, the rows and each part above the table keep their place.
- `pane-pushes-card-open` to `pane-pushes-list`. Trigger: click on the open row, the close button, or Escape. Moves: the same parts, back. 350 ms, ease. Estimated, the recorder did not run on the close.
- `pane-pushes-card-open` to `pane-pushes-card-open`. Trigger: click on another row. Moves: nothing. The fill and the arrow change row at once, and the pane shows the other card. The pane does not close between the two.
- The capture read no transition for the change of tab.

#### Hard Cases

- One person with many cards: the name shows on the first row only. The rows of one person have no line between their name cells.
- Frozen card: the row keeps its place and shows the word Frozen beside the number. The small picture of the card has a dashed line.
- Narrow screen: the source has no phone layout. On a phone, the sketch repeats the name on each card. Below 800 px, the open card takes the place of the table and has a close button, because the table and the pane do not fit side by side. Below 900 px, the table has no Account column, and below 700 px it has no Type column.
- Long account name: the source cuts it and keeps the last 4 digits of the account.
- Filter with no result: the source keeps the table header and shows one line of text. The sketch does not draw it.
- Banner closed: only the parts below the banner move up. The close is a decision of the person, so this move is correct.

#### Notes

- The list stays in view while a card is open. A person can go from card to card with one click each, and compare the cards.
- The columns that close are the columns that the pane shows again. No fact is lost when the pane opens.
- Keep the grouping by person. The question on this screen is "who has which card".
- The address of the page changes to the open card, so a person can share a link to one card.
- The page has one loud button, and it is in the banner. Create card in the title and Add filter are soft buttons with a pale fill and no border.
- The chosen tab has ink and a line. It keeps the weight of the other tab, so no tab moves on a change.
- The sketch draws the filter as one button. The filter menu, with a list of fields on the left and the choices on the right, is `data/filter-bar`.
- A click moves only the parts that the capture shows: the pane, the width of the table and the 3 columns that close. An earlier sketch moved more. The cardholder and the card moved to the side, because the table divided its width again. The number became bold. The number had its own fill inside the fill of the row. The fill started at the card and not at the cardholder. The arrow moved with the end of the table. No capture shows these changes, and they are removed.
- The first column has one width, and the second column takes the free room. This keeps the cardholder and the card in place at each width of the table.
- An earlier sketch of this pattern had a state for an account with no card: a heading, one sentence and a button. No capture shows it, and it is removed. The source shows an empty list as pale rows with words in the centre, as the second tab does.
- Drawn by the agent, with the reason: the state `pane-pushes-banner-closed`, because the capture did not close the banner. The close button on the plain pane box, because a phone needs a way back. The names, the numbers and the amounts are samples.
- Left out, because only the source has them: the art of the card in the banner and in each row, and the masked account number format.

### `pane-floats` — Transaction detail pane

Best for: a list of payments where a person checks one payment after the other, adds a note or a receipt, and keeps the place in the list.

Row opens: in a pane. The pane floats over the right side of the list.

Related: `data/table-cell-edit` is the full table with the category edit in the row. `data/list-with-pane` opens a pane beside a table that gets narrower. `communication/channel-thread-panel` opens a pane beside a list of messages. `data/catalog` shows one record beside a short list.

#### States

- `pane-floats-list`: the list of payments, with no pane. Opens on: the address of the page.
- `pane-floats-detail-open`: a pane floats over the right side of the list. Its head has the method and a close button. Its body has the amount, the path from the account to the other party with the time, a line, the category with a link to the page of the categories, the notes, the attachments, the text from the bank and the reference. Its foot has a comment field with a hint, and 3 icon buttons: copy the link, flag and more. The open row keeps a wash. Opens on: a click on a row.
- `pane-floats-detail-second`: the pane shows a second payment. The wash moves to its row. The pane stays open. Opens on: a click on another row while the pane is open.

#### Transitions

- `pane-floats-list` to `pane-floats-detail-open`. Trigger: a click on a row. Moves: the pane fades in and moves to its place (opacity, transform). 150 ms, cubic-bezier(0.16, 1, 0.3, 1). measured duration and easing. The start place is estimated: 16 px to the right. A helper animation of 400 ms, steps(1, start), runs with it. The recorder does not say what it changes, so the sketch does not play it.
- `pane-floats-detail-open` to `pane-floats-detail-second`. Trigger: a click on another row. Moves: nothing. The content changes at once. estimated.
- In `pane-floats-detail-second`, while the page scrolls. Trigger: scroll. Moves: the pane moves up to stay near the top edge of the screen (top). 150 ms, cubic-bezier(0.16, 1, 0.3, 1). measured.

#### Hard Cases

- Money in: the path starts at the other party and ends at the account.
- No category, no note, no receipt: each field shows empty and ready for input. The pane keeps the same order for each payment.
- Long text from the bank: it wraps in the pane.
- A pane taller than the screen: the body of the pane scrolls on its own. The head and the foot stay.
- Narrow screen: at 390 px the pane takes the width of the screen and covers the list. The close button returns to the list.
- Share: the address changes to the id of the open payment, so a link opens the same pane.

#### Notes

- The pane floats over the list and does not push it. The columns of the list do not move when the pane opens.
- A click on the next row changes the pane and does not close it. A person steps through many payments with one click for each.
- The amount is the largest text of the pane. The path below it says who paid whom.
- The pane is the new component `sketch-drawer`, with `sketch-drawer-head`, `sketch-drawer-body` and `sketch-drawer-foot`. Use it for each record that opens over the side of a list. New glyph: `flag`.
- The category is the select of the sketch kit. The source uses the same field as the category cell of `data/table-cell-edit`.
- Left out, because only the source has them: the card of related payments and the budget field.
