# Checkout on one page

Captured: 2026-12-31, from a picture and a recording of the owner
Best for: a person buys a plan with seats and add-ons and pays by card on one page. The person sees the total from the first line to the button "Pay", and each change of the order changes the total in place.
Platforms: all
Row opens: no rows. The summary bar at the top opens the lines of the order in place.
Patterns: none
Related: `marketing/pricing-plan-columns` compares the plans before this page. `settings/plans-and-billing` shows the plan, payment card, usage and invoices of an account, and pays a failed invoice, after this page. `data/new-item` is a form that makes one record.

## States

The source shows the state `default`. The agent drew each other state.

- `default`: one column, 810 px wide at most. A soft bar at the top shows "Show summary", an arrow down and the total. Below it are 3 wallet buttons in one row and the grey line "Or pay with card" between 2 thin lines. The group "Plan" has the choice "Monthly" or "Yearly" with the badge "−20%" at the right of its heading, 3 plan cards in one row with a name and a price for each seat, and the row "Seats" with a minus button, the number and a plus button. The chosen plan has a thick frame and a light fill. The group "Add-ons" has 3 rows, each with a name, a price and a check box at the right. A chosen add-on has a light fill. The group "Billing details" has the fields "Email", "Name on card", "Country", "Address", and "City" next to "Postal code". The group "Card" has the field "Card number", and "Expiry" next to "CVC". The filled button "Pay" with the total is as wide as the column. Opens on: the choice of a plan, such as in `marketing/pricing-plan-columns`.
- `empty`: no plan is chosen. The bar shows "$0.00", each field is empty, and the seats show 1 with the minus button off. "Choose a plan to pay." is directly above the button "Pay", and the button is off. The source does not show this state. Opens on: the page with no plan.
- `error`: the card was declined. The bold line "Error: The card was declined. Check the card number, or use another card. Nothing was charged." is directly above the button "Pay". The field "Card number" has a thick frame. Each value stays. The source does not show this state. Opens on: "Pay" with a card that the bank declines.
- `loading`: the button reads "Processing…" with a spinner and is off. "Do not close this page." is directly above it. Each field keeps its value and takes no change, and each other control is off. The source does not show this state. Opens on: "Pay" with a valid card.
- `slow-network`: the same as `loading`, but the line above the button is "Still processing. Do not pay again: your card is charged once." with the link "Check status". The source does not show this state. Opens on: a payment that takes longer than usual.
- `long-text`: a long name, a long email and a long address stay in their fields. A long add-on name goes to 2 lines, and its price and its check box stay at the right. The source does not show this state. Opens on: long values.
- `narrow`: the plan cards are in one column, and "City", "Postal code", "Expiry" and "CVC" each take a full line. The 3 wallet buttons stay in one row. In a wide window, the sketch draws this state in a frame with the width of a phone. The source does not show this state. Opens on: a screen that is narrower than 520 px.
- `focus`: the outline that the Tab key gives to a control, drawn on each control at one time. The source does not show this state. Opens on: the Tab key.
- `success`: the form goes. The page shows "Payment confirmed", the line "A receipt goes to mara@example.com.", the facts "Plan", "Add-ons" and "Total", and the button "Back to [Product]". The source does not show this state. Opens on: a payment that the bank accepts.

## Transitions

Each value is estimated. The agent read the values from the recording, which has 10 frames each second.

- In `default`, the total changes. Trigger: a different plan, period, number of seats or add-on. Moves: each amount that changed fades in (animation `cop_fresh`, opacity). 200 ms, ease-out. estimated. The plan card, the add-on row and the number of seats change at once.
- `default`, the summary opens. Trigger: a press on the summary bar. Moves: the lines of the order show below the bar at once, and the arrow points up. 0 ms, none. estimated.
- `default` to `loading` to `success`. Trigger: "Pay" with a valid card. Moves: each screen replaces the screen before it at once. 0 ms, none. estimated. In the sketch, the payment takes 1500 ms.
- `default` to `error`. Trigger: "Pay" with each other card. Moves: the error line shows at once. 0 ms, none. estimated.
- With reduced motion, a new amount shows at once.

## Hard cases

- A second press on "Pay": the button is off while the payment runs, and the page says that the card is charged once.
- A slow payment: the page says not to pay again, and it gives the link "Check status".
- A declined card: each value stays, the error line is directly above the button, and it says that nothing was charged.
- No plan: the button is off, and the line directly above it says why.
- One seat: the minus button is off.
- A long add-on name: the name goes to more lines, and the price and the check box keep their place.
- Narrow screen: one column, and no field is narrower than the screen allows.
- Keyboard: each control takes the Tab key. The arrow keys move in the plan cards and in the billing period. After a change, the focus stays on the control that had it.
- A screen reader gets the plan cards and the billing period as 2 groups of radio buttons, the number of seats as a live value, and the error as an alert.

## Notes

- The page answers one question at each moment: what the person pays now. The total is in the summary bar and in the button "Pay".
- Wallets come first, because a wallet needs no field.
- The plan, the seats and the add-ons are on the same page as the card, so a person changes the order without a step back.
- The source is a demo and has the line "Simulated payment. No card is charged." and the link "Use test card". The sketch leaves both out, because a product has neither. A toast says that the payment is simulated.
- The amounts: a yearly order has 12 months with 20% off, a monthly order has 1 month, and the tax is 19%.
- Sample words replace the names that only the source has: "Wallet A", "Wallet B" and "Wallet C" for 3 wallet products.
- The wallet buttons and "Back to [Product]" show a toast in the sketch. In the sketch, a card number of 16 digits pays, unless it starts with 4000. Each other card is declined, and so is an empty card. The states `error`, `loading` and `success` open with the card number 4242 4242 4242 4242.
- Local components: the summary bar is a local button on a soft surface. A plan card is a local label with a hidden radio button. An add-on row is a local label with the kit check box and a local tick. The billing period is `sketch-segmented light`. The seats use `sketch-icon-button quiet`. The facts of `success` are `sketch-facts`. The spinner is a local ring with the kit class `sketch-spin`.
- Parts of the source that the sketch leaves out: the marks of the wallet products and the colours.

## Variations

### `summary-sidebar` — Summary sidebar
File: sketch-summary-sidebar.html

Best for: the same order on a wide page, where the lines of the order stay in view while the person fills in the form.

Row opens: no rows.

Related: `data/checkout-one-page` in its base states has the summary in a bar at the top.

#### States

The source documents this layout and does not show it. The agent drew each state.

- `summary-sidebar-default`: 2 columns from a page width of 760 px. The left column is the form: the wallets, the plan, the add-ons, the billing details and the card. The right column, 320 px wide at most, has the heading "Order summary", one line for the plan, one line for each chosen add-on, the line "Tax, 19%", and the bold line "Total" above a thin line. Below them is the button "Pay" with the total. The right column stays in view while the form scrolls. No summary bar is at the top. Opens on: the choice of a plan, on a wide page.
- `summary-sidebar-empty`: the summary has the line "No plan chosen" and the total "$0.00". "Choose a plan to pay." is directly above the button, and the button is off. Opens on: the page with no plan.
- `summary-sidebar-error`: the error line is in the right column, directly above the button "Pay". The field "Card number" has a thick frame. Opens on: "Pay" with a card that the bank declines.
- `summary-sidebar-loading`: the button reads "Processing…" and is off, with "Do not close this page." directly above it. Opens on: "Pay" with a valid card.
- `summary-sidebar-slow-network`: the line above the button is "Still processing. Do not pay again: your card is charged once." with the link "Check status". Opens on: a payment that takes longer than usual.
- `summary-sidebar-long-text`: a long add-on name goes to more lines in its row and in the summary, and each amount stays at the right. Opens on: long values.
- `summary-sidebar-narrow`: one column. The summary is the bar at the top, as in the base state `narrow`, and the button "Pay" is at the end of the form. Opens on: a page that is narrower than 760 px.
- `summary-sidebar-focus`: the outline that the Tab key gives to a control, drawn on each control at one time. Opens on: the Tab key.
- `summary-sidebar-success`: the same result page as the base state `success`. Opens on: a payment that the bank accepts.

#### Transitions

- In `summary-sidebar-default`, the total changes. Trigger: a different plan, period, number of seats or add-on. Moves: the total in the summary and in the button fades in (animation `cop_fresh`, opacity). 200 ms, ease-out. estimated. The lines of the summary change at once.
- Each other change is the same as in the base states.

#### Hard Cases

- A long form: the right column stays in view, so the total and "Pay" are always on the screen.
- A page that is narrower than 760 px: the summary goes to the bar at the top, and "Pay" goes to the end of the form.
- A message for the payment is in the right column, directly above the button that it is about.
