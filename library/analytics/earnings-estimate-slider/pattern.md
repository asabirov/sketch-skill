# Earnings estimate slider

Captured: 2026-12-01, recorded by an agent
Best for: a page that offers a savings or an investment product, where a person wants to see what their own balance earns, and what a higher balance earns.
Row opens: no rows.
Related: `onboarding/feature-intro-benefits` is the intro card above this part. `analytics/balance-card` shows one balance with its change. `analytics/summary-card` shows one total. The template `settings/sliders` is a general page of sliders. The template `pricing/plans` compares fixed plans.

## States

- `estimate`: the title of the page with a question and a link at the right end, then the intro card, then 2 cards side by side. The first card has a title, one slider with no visible label and no end marks, and 3 facts below it: the balance, the highest yield, and the estimated earnings. The handle of the slider is a wide filled pill with a grip of 6 dots, and it starts at the left end. The earnings fact has a small info button after its label and an arrow mark before its amount. The second card lists the 3 things that hold the money. Each has a name, one line about the time to get the money back, and an outlined badge that is a link to an outer page. A closed line below the 2 cards opens the basis of the estimate. Opens on: the page of the product.
- `moved`: the handle is at a higher balance. The 3 facts show the new balance, a higher yield and the new earnings. The source has the slider, but the capture did not move it, so the agent drew this state. Opens on: a drag of the handle, or an arrow key.

## Transitions

- `estimate` to `moved`. Trigger: a drag of the handle or an arrow key. Moves: nothing. The 3 facts change with each step of the handle. The column of the values has a fixed width, so a longer amount moves no label. estimated. The capture has no record for this change.

## Hard cases

- A balance above the end of the slider: the handle stays at the end, and the facts use the real balance.
- A yield that rises in steps: the yield fact changes when the handle passes a step. The basis line names each step.
- An estimate is not a promise: the word "estimated" is in the label, and the basis is one click away.
- Keyboard: an arrow key moves the handle one step. Page Up and Page Down move it 10 steps.
- Screen reader: the slider gives its value as an amount of money with the earnings, not as a bare number.
- Narrow screen: at 390 px each card takes the width of the screen, the second card goes below the first, and each fact keeps its label and its value on one line.

## Notes

- The handle starts at the left end. The first numbers are about the person, so the sketch makes the left end the balance of the person. The capture does not show what the left end of the source is.
- One control changes 3 facts. The person learns the rule of the product by play, without a table of rates.
- The earnings have an arrow mark that points up and to the right. They have the same weight as the other 2 facts.
- The info button after "Estimated earnings" shows one line in a tooltip. The capture did not open it, so the agent wrote the line.
- Local components: `sketch-range` is the slider with the wide handle and the grip. `sketch-tooltip` is the filled one-line label above the info button. The glyph `arrow-up-right` is the mark of the earnings.
- Drawn by the agent: the state `moved`, the rule of the yield, the 2 paragraphs of the basis and the narrow layout. The capture has one picture, at laptop width, with the basis closed.
- Left out: the names of the source's funds. The sketch has its own names.
