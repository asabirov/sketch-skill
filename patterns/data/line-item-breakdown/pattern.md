# Line Item Breakdown

Captured: 2026-12-17, from owner pictures
Best for: an operator checks how adjustments change the net amount of one record.
Row opens: no rows. The designer chose in-place controls.
Layer: region
Patterns: none

## States

- `expanded`: Amount, open adjustments and net total. Based on the picture. Opens on: the `expanded` hash.
- `collapsed`: The adjustment group hides its component lines. Drawn. The source shows no such state. Opens on: the `collapsed` hash or its control.
- `negative-line`: A negative adjustment reduces the net total to 87.00 EUR. Drawn. The source shows no such state. Opens on: the `negative-line` hash or its control.
- `refund-line`: A refund reduces the net total to 77.00 EUR. Drawn. The source shows no such state. Opens on: the `refund-line` hash or its control.
- `conversion-line`: A rate converts 97.00 EUR into a net total of 106.70 USD. Drawn. The source shows no such state. Opens on: the `conversion-line` hash or its control.

## Transitions

- State changes fade the destination in. Duration: 160 ms. Delay: 0 ms. Easing: ease-out. All values are estimated.
- Folding component lines updates in place. Duration: 0 ms, estimated.
- Reduced motion removes the fade.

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

## Owner layout revision

- The adjustment control is a kit link button with a kit chevron before its text.
- Rows are 16 px apart. Component lines are 8 px apart. The total keeps its separating line.
