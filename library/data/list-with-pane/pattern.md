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

- `pane-pushes`: the states of the variation `pane-pushes`.
- `pane-floats`: the states of the variation `pane-floats`.
