# Line item breakdown

Captured: 2026-12-17, from owner pictures
Best for: an operator checks how adjustments change the net amount of one record.
Platforms: web
Row opens: no rows. The designer chose in-place controls.
Layer: region
Patterns: none
Related: `data/property-sidebar`, the properties of one record. `data/key-value-editor`, free pairs on one record.

## States

- `expanded`: Amount, open adjustments with one zero line, and the estimated net total with its info button. Based on the picture. Opens on: the `expanded` hash.
- `total-info`: The info button of the estimated net total shows its kit tooltip. Drawn from the info button in the picture. Opens on: the `total-info` hash. A click on this info button, Escape or a click outside the tooltip closes it. The pointer or the focus on an info button opens its tooltip in each state.
- `collapsed`: The adjustment group hides its component lines. Drawn. The source shows no such state. Opens on: the `collapsed` hash or its control.
- `negative-line`: A negative adjustment reduces the net total to 87.00 EUR. Drawn. The source shows no such state. Opens on: the `negative-line` hash or its control.
- `refund-line`: A refund reduces the net total to 77.00 EUR. Drawn. The source shows no such state. Opens on: the `refund-line` hash or its control.
- `conversion-line`: A rate converts 97.00 EUR into a net total of 106.70 USD. Drawn. The source shows no such state. Opens on: the `conversion-line` hash or its control.

## Transitions

- State changes fade the destination in with the kit motion `open`. Duration: 120 ms. Delay: 0 ms. Easing: cubic-bezier(0.23, 1, 0.32, 1). All values are estimated.
- The tooltip of an info button shows at once and closes at once. Duration: 0 ms, estimated.
- Folding component lines updates in place. Duration: 0 ms, estimated.
- Reduced motion ends the fade at once.

## Hard cases

- Narrow width: labels wrap, and controls retain their targets.
- Long values: text wraps inside the region.
- Keyboard: each control has a label and visible focus.
- No network: this sketch changes only local sample data.

## Notes

- Web record only.
- Started from `analytics/breakdown-table`. Only kit controls remain after the block extraction.
- Adjustment group and information buttons (optional).
- Negative line, refund line and conversion line (optional). Each has a separate state.
- Converted totals show the destination currency and the rate.
- Folding an extra state preserves its adjustment and net total. This in-place change takes 0 ms, estimated.

- The adjustment control is a kit link button with a kit chevron before its text. Rows are 16 px apart, and the total keeps its separating line.
- A component line with a zero amount stays in the group. The total is named Estimated net total and has an info button whose tooltip gives the reason: the total can change until the record closes.
- Each info button is the kit info button with the kit info glyph at 20 px in the ink, 6 px after its name, with a wash behind the glyph on hover or focus. This local rule is a candidate for a kit modifier of the info button.
- The Adjustments row and its component lines form one group with no gap between rows, so each row is 44 px from the next. Other rows stay 16 px apart. The heading is 32 px above the first row, and the last row is 32 px above the total row. Each component name starts 24 px from the left edge of the block.
