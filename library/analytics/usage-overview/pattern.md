# Credit account

Captured: 2026-12-01, recorded by an agent
Best for: a product that gives a business a credit line for its cards, where an admin checks how much of the limit is in use, when the next repayment leaves, and what changed the balance each month.
Row opens: in a pane. The capture opened no row, so this value is the designer's choice.
Related: `onboarding/explainer-dialog` is the dialog behind How limits work. `data/list-with-pane` has the same meter with Show details. `analytics/balance-card` shows one balance with its change. `data/table-cell-edit` lists single payments, and this page lists one row for each day. `data/empty-state` is a full page for a product with no data. `data/list-with-pane` lists the cards that spend from this credit line.

## States

- `account`: the title has a bookmark button. 3 actions stand on the right: the text buttons How limits work and Request a limit increase, and the soft button Pay. A notice line with a link and a close button stands below the title. The top has 2 parts. The left part has the balance as a large amount, a meter, its legend with the available amount, Show details, and the next automatic repayment in a pale box. The right part is the spend chart. The account has no recent spend, so the chart has a heading, 2 lines and one button in its centre. Below them, each month is one group: the month, its totals as links, and a table with the date, the description, the amount, the balance after it and the cash back. Opens on: the credit item of the main menu.
- `details-shown`: a pale box with the limit, the balance, the pending amount and the available amount. The control says "Hide details". The source has this state, but the capture did not open it. The sketch draws it after the same box of `data/list-with-pane`, which a capture shows. Opens on: Show details.
- `limit-explained`: a dialog with 2 halves over the page. The left half has a title, 2 lines, 4 facts in 2 columns and one button. The right half is a picture, with a round close button at its top right. Opens on: How limits work.

## Transitions

- The capture read no transition on this page. The dialog and the details show at once.

## Hard cases

- Zero balance: the meter is empty, and Pay is off. The button is pale, and the source gives no reason. The sketch gives none.
- No spend yet: the chart keeps its lines and its dates, and shows the words "No recent spending" with a button that makes a card.
- 2 records on one day: the date shows on the first row only.
- Month with no activity: the source does not show the month.
- Many months: the 2 arrow buttons beside the first month go to the older month and back.
- Narrow screen: the 3 actions go below the title, the chart goes below the balance, and each record shows its description above its 3 amounts.
- Notice closed: the parts below it move up. The close is a decision of the person, so this move is correct.

## Notes

- The page puts the 3 facts of a credit line first: what is in use, what is left, and when the next repayment leaves.
- The actions in the title are light. 2 are text buttons with no border and no fill, Pay has a pale fill, and each has a glyph. The page has one loud button, and it is the next step in the empty chart.
- The spend of one day is one row. The table stays short, and the single payments are one click away.
- Each row has a glyph for its kind: spend, cash back or repayment. The eye finds the repayments without reading.
- Each row shows the balance after it. A person can find the day on which a balance changed without a calculation.
- The month header carries the totals of the month as links, so the group can be read without its rows.
- No state moves another part. The open details lie in the room below the control and cover only the repayment box.
- An earlier sketch of this pattern had a balance in use with an active Pay button, a plain box in place of the chart, bordered buttons in the title, a plain dialog, and links that changed the state of the sketch. The captures show the parts that are here now.
- An earlier sketch of this pattern had the words "Nothing to pay" beside the disabled Pay button. They came from a rule for sketches that asks for the reason of a disabled control. No capture shows the words, and they are removed.
- Drawn by the agent, with the reason: the state `details-shown`, because the capture did not open it. The solid and hatched marks of the legend replace the 2 colours of the source, because a sketch has one ink. The months, the amounts and the account name are samples.
- Left out, because only the source has them: the picture in the dialog and the colours of the row glyphs.
