# Line Item Breakdown

Captured: 2026-12-17, from owner pictures
Best for: an operator checks how adjustments change the net amount of one record.
Platforms: web
Row opens: no rows. The designer chose in-place controls.
Layer: region
Patterns: none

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

## Owner layout revision

- The adjustment control is a kit link button with a kit chevron before its text.
- Rows are 16 px apart. The total keeps its separating line.

## Restored details

- A component line with a zero amount stays in the group. Screening shows 0.00 EUR with no sign. The amount of the group stays −3.00 EUR.
- The total has the name Estimated net total and an info button. Its tooltip gives the reason: the total can change until the record closes. The tooltip opens below the total, so it covers no line.
- The name and the amount of the Amount row have the same weight.
- Each info button is the kit info button with a kit tooltip. The earlier button was 44 px high in the line, so its name sat about 5 px below its amount. The name and the amount are now on one line. The owner fix round gives the glyph.
- The tooltip of a component line gives a fact about the line. The earlier button showed only a sample message.

## Owner fix round

- Each info button shows the earlier glyph: the kit info glyph at 20 px in the ink. The restored glyph was 16 px and muted.
- The button stays the kit info button, so the name and the amount stay on one line. Its target is 44 px.
- The pointer or the focus puts a wash behind the glyph.
- The glyph follows its name after 6 px, on the centre line of the name.
- The Adjustments row and its component lines form one group. The rows of the group have no gap, so each row is 44 px from the next. Other rows stay 16 px apart.
- Each component name starts on the left edge of the word Adjustments.
- The 20 px ink glyph is a local rule of this record and a candidate for a kit modifier of the info button.

## Owner fix round 2

- The gaps between rows come from one scale: 0 px, 16 px and 32 px. Each row is 44 px high.
- The rows of the Adjustments group have a gap of 0 px.
- Rows that are not in one group have a gap of 16 px.
- The heading is 32 px above the first row.
- The last row is 32 px above the total row. The separating line is in the middle of this gap, 16 px from each row. The text of the last row ends 30 px above the line, and the text of the total starts 30 px below it. The earlier text of the total started 22 px below the line.
- The Adjustments control has the same form in each state: a 14 px chevron, a 10 px gap, then the word. The word starts 24 px from the left edge of the block.
- Each component name starts on this same edge, 24 px from the left edge of the block. In four states, the earlier word started 8 px left of the component names.
