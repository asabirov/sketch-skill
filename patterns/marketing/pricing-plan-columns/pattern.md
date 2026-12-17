# Pricing plan columns

Captured: 2026-12-01, recorded by an agent
Best for: a visitor of a public pricing page compares 3 plans side by side and changes the billing period.
Platforms: web
Row opens: no rows. A column holds one plan, and it holds no records.
Patterns: none
Related: `marketing/pricing-feature-matrix` lists each feature of the 3 plans below this card. `marketing/paired-service-offer` is the same card with 2 columns and no switch. `marketing/question-accordion` follows on the page.

One card holds 3 plans as 3 columns. A switch in the head of the card changes the prices between annual and monthly billing.

## States

- `annual-on`: the title of the page and 2 lines of lead in the middle. One card follows. Its head has a small label in capitals at the start and a switch at the end. The switch is on. The card has 3 columns with a rule between them. A column holds the name of the plan, its price, 2 or 3 muted lines and a button at the full width of the column. Only the plan in the middle has the main button. Below the button, the first column has a list of 8 links with icons, and the other columns have a list with checks. Each paid column also has a list of 2 add-ons. The foot of the card is one link at the full width with an arrow. Opens on: page load, or the switch when it is off.
- `annual-off`: the switch is off. The 2 paid plans show a higher price. All other parts are the same. Opens on: the switch when it is on.

## Transitions

- Annual to monthly, and back. Trigger: click on the switch. Moves: each digit of a price that changes comes in from below. transform: 500 ms, cubic-bezier(0.8, 0, 0.5, 1). opacity: 400 ms, cubic-bezier(0.8, 0, 0.6, 0.75). Each digit starts 66 ms after the digit before it. measured.
- The thumb of the switch moves over 150 ms in the source. measured. The sketch uses the switch of the kit, with the duration of the kit.
- In the source, the frame of a price changes its width over 600 ms when the count of digits changes. measured. The 2 prices of a plan in the sketch have the same count of digits, so the sketch does not draw this.
- The price of the free plan does not change, and it does not move.

## Hard cases

- No layout shift: the 2 prices of a plan have the same width in the sketch, and the numbers have one width for each digit. When the count of digits changes, the words after the price move. The source moves them over 600 ms.
- Info note: one line of a list has a small info icon. The pointer or the keyboard focus on the icon shows a short note above it. The capture shows the icon. It does not show the open note, so the agent drew the note.
- Narrow screen: the 3 columns stack inside the card, and the switch goes below the label when the head is too narrow. The agent drew this, because the capture has no phone picture of this section.
- Different text length: on a wide screen the muted text of each plan keeps the height of 3 lines, so that the 3 buttons are on one line.
- Keyboard: the switch is a checkbox with the role of a switch. The focus stays on it after the change.
- Reduced motion: the new price shows at once.
- The links of the first column go to the groups of `marketing/pricing-feature-matrix`. In the sketch each link shows a toast.
- Slow network and errors: the section loads with the page. The source shows no loading state and no error state.

## Notes

- Keep the head of each column in the same order: name, price, text, button.
- Give the main button to one plan only. In the source it is the plan in the middle.
- Show the saving in the label of the switch, such as "(15% off)".
- The source shows a strip with a legal notice over the card. It belongs to the source, and the sketch leaves it out.
- The sketch has 2 parts that the kit lacks: `sketch-button soft` with `pill`, and `sketch-info-button` with `sketch-tooltip`.
- The words, the names and the numbers are sample content. The pictures of the source are not in the sketch.
