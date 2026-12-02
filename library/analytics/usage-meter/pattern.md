# Usage meter

Captured: 2026-12-02, recorded by an agent from the records of `analytics/usage-overview` and `data/list-with-pane`. The agent read no new page.
Best for: a meter of a used amount against a limit, with a box of details that opens.
Row opens: no rows.
Related: `analytics/usage-overview` and `data/list-with-pane` hold this meter.

## States

- `meter`: a small label and the used amount in large numbers. Below them is one bar with 2 parts: a solid part for the posted amount and a hatched part for the pending amount. The rest of the bar is open. Below the bar, the control "Show details" with an arrow stands at the left, and a short text at the right gives the available amount and the limit. Opens on: the page loads.
- `details`: the arrow points down, and the control says "Hide details". A box below the control has 4 lines: the limit above a thin line, then the posted amount, the pending amount and the available amount. Each of the 3 amounts has the mark of its part of the bar: solid, hatched or open. The short text is gone. The box lies over the part below it, so no part moves. Opens on: a click on "Show details".

## Transitions

- `meter` to `details`, and back. Trigger: a click on "Show details" or "Hide details", or Enter or Space on it. Moves: the arrow turns by 90 degrees (transform). 350 ms, ease. measured, in the record of `data/list-with-pane`.
- `meter` to `details`. Moves: the box opens (max-height and opacity). 350 ms, ease-out. measured, in the record of `data/list-with-pane`.
- `meter` to `details`. Moves: the short text moves up (transform, 350 ms, ease) and goes (opacity, 350 ms, ease-out). measured, in the record of `data/list-with-pane`.
- `details` to `meter`. Moves: the box goes at once. 0 ms, none. estimated. The source records give no value for the close.

## Hard cases

- Limit reached: the bar is full. Say "Limit reached" beside the meter in words, because a full bar alone does not say it.
- Nothing in use: the bar is open from end to end, and the short text gives the full limit.
- No pending amount: the bar has one solid part, and the box has no line for the pending amount.
- Amount above the limit: not seen. The bar stays full, and the words give the amount above the limit.
- A small part: a part below 2% of the limit keeps a width of 2%, so a person can see it.
- No colour: the 3 marks differ in their fill, not in their colour. So the meter reads in one ink and in print.
- Narrow screen: below 480 px the short text stands below the control, on its own line.
- Keyboard: the control is one stop. Enter and Space open and close the box. A screen reader gets the bar as a meter with the amounts in words.
- Reduced motion: the arrow, the box and the short text change at once.

## Notes

- The box lies over the part below it. A page with a table below the meter does not jump when the box opens.
- The short text gives the answer that most people need, so the box stays closed for them.
- The same mark stands in the bar and in the box. So the box is also the legend of the bar.
- The slot contract of this part is the states `meter` and `details`.
- Kit controls in the place of the source's own: the bar is the kit meter, and the control is a native disclosure. The box has a pale ground.
- The label, the amounts and the limit are sample content.
