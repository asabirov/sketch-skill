# Usage meter

Captured: 2026-12-02, recorded by an agent from the records of `analytics/usage-overview` and `data/list-with-pane`. The agent read no new page.
Best for: a meter of a used amount against a limit, with a box of details that opens.
Platforms: all
Row opens: no rows.
Patterns: none
Related: `analytics/usage-overview` holds this meter.

## States

- `meter`: a small label and the used amount in large numbers. Below them is one bar with 2 parts: a solid part for the posted amount and a hatched part for the pending amount. The rest of the bar is open. Below the bar, one full-width square block says "Show details" with an arrow at its start, and the short text at its end gives the available amount and the limit. Opens on: the page loads.
- `details`: the arrow points down, and the block says "Hide details". The short text is gone. A box opens in place below the block, with 4 lines: the limit above a thin line, then the posted amount, the pending amount and the available amount. Each of the 3 amounts has the mark of its part of the bar: solid, hatched or open. The box pushes the part below it down. Opens on: a click on the block.

## Transitions

- `meter` to `details`, and back. Trigger: a click on the block, or Enter or Space on it. Moves: the arrow turns by 90 degrees (transform). 350 ms, ease. measured, in an earlier record of `data/list-with-pane`.
- `meter` to `details`. Moves: the box opens in place (grid-template-rows). 350 ms, ease-out. measured, in an earlier record of `data/list-with-pane`.
- `meter` to `details`. Moves: the short text moves up (transform, 350 ms, ease) and goes (opacity, 350 ms, ease-out). measured, in an earlier record of `data/list-with-pane`.
- `details` to `meter`. Moves: the box goes at once. 0 ms, none. estimated. The source records give no value for the close.

## Hard cases

- Limit reached: the bar is full. Say "Limit reached" beside the meter in words, because a full bar alone does not say it.
- Nothing in use: the bar is open from end to end, and the short text gives the full limit.
- No pending amount: the bar has one solid part, and the box has no line for the pending amount.
- Amount above the limit: not seen. The bar stays full, and the words give the amount above the limit.
- A small part: a part below 2% of the limit keeps a width of 2%, so a person can see it.
- No colour: the 3 marks differ in their fill, not in their colour. So the meter reads in one ink and in print.
- Narrow screen: the short text is cut with an ellipsis, and the block keeps one line.
- Keyboard: the block is one stop. Enter and Space open and close the box. A screen reader gets the bar as a meter with the amounts in words.
- Reduced motion: the arrow, the box and the short text change at once.

## Variations

### `category-breakdown` — Used amount split by category
File: sketch-category-breakdown.html

Scenario: a person checks which kind of content fills the storage of a plan, and how near the plan is to its limit.

Captured: 2026-12-31

#### States

- `category-breakdown`: a card with the title "Storage" and a badge at the top right with the free amount, such as "2.6 GB free". Below them, the used amount in large numbers with "GB of 15 GB used". One thin bar shows 3 categories in 3 soft tones of the ink, with a small gap between the parts, and the free part is the ground of the bar. A key of 4 cells below the bar gives the name and the amount of each category and of the free part. The cells have no frames. The foot has Add files, which is the one filled button, then Reset, and a switch of the limit with 15 GB and 50 GB. Reset and the switch have a pale ground and no outline. The chosen part of the switch has the ground of the page and no line. The key starts on the same left edge as the title, the bar and Add files, and the switch ends on the right edge. Opens on: the address of the page.
- `category-breakdown-near-limit`: the used amount is 14.8 GB. The badge has a thin frame and a warning mark, with a gap between the mark and the words, and says "Almost full". Opens on: Add files, when the used amount is 95% of the limit or more.
- `category-breakdown-over-limit`: the used amount is 16.4 GB. The badge is full ink, with a warning mark and a gap between the mark and the words, and says "1.4 GB over". Its words have a medium weight. The bar scales to the used amount, and a thin ink line marks the limit. The last cell of the key says "Over limit" with a warning mark and the amount above the limit. Opens on: Add files, when the used amount is more than the limit.
- `category-breakdown-selected`: the large number is the amount of one category, with "GB in Photos, 50% of plan". The other parts of the bar are thin, and the text of the other categories of the key is lighter but still easy to read. The chosen category has a line under it. The line is as wide as the text area of the cell, so it never goes past the left or the right edge of the card. Opens on: a press on a category of the key. A second press goes back to the total.
- `category-breakdown-larger-limit`: the switch is on 50 GB. The same 16.4 GB is now a third of the bar, and the badge says "33.6 GB free". Opens on: 50 GB in the switch.
- `category-breakdown-empty`: the used amount is 0.0, the bar is empty and draws no part and no gap, each category has 0.0 GB and takes no press, and the free part is the full limit. One line below the foot says "No files yet. Add files to see the split." Opens on: an account with no files.
- `category-breakdown-error`: the badge says "Not loaded" with a warning mark. A pale block in the place of the number, the bar and the key says "Storage could not load", says that the limit stays and that nothing was changed, and has Try again. Add files and Reset are off. Opens on: a load that fails.
- `category-breakdown-narrow`: the card in a column of 390 px. The key has 2 columns and 2 rows, and the switch of the limit ends on the right edge, on the row of the 2 buttons, or on a row below them when it does not fit. Opens on: a column of 500 px or less.
- `category-breakdown-focus`: the focus outline is on one control, the first category of the key, Documents. It is the first Tab stop. No other control shows an outline. The outline is an ink line around the cell. Opens on: the Tab key. The next Tab stops are the other categories, Add files, Reset and the switch of the limit.

#### Transitions

- `category-breakdown` to `category-breakdown-near-limit`, and to `category-breakdown-over-limit`. Trigger: Add files. Moves: each part of the bar changes its width. 300 ms, ease-out. estimated. The large number counts to its new value in 400 ms and slows at the end. The page script draws the count. estimated.
- `category-breakdown-over-limit` to `category-breakdown-selected`, and back. Trigger: a press on a category. Moves: the other parts of the bar and the marks of the other categories thin (opacity), and the text of the other categories gets lighter (colour). 150 ms, ease. estimated. The large number counts to the amount of the category in 400 ms. estimated.
- `category-breakdown-over-limit` to `category-breakdown-larger-limit`. Trigger: 50 GB in the switch. Moves: each part of the bar changes its width. 300 ms, ease-out. estimated.
- `category-breakdown-error` to `category-breakdown`. Trigger: Try again. Moves: a block of 3 bars pulses (opacity) over 1000 ms, ease-in-out, while the values load. The sketch loads for 1200 ms. estimated.
- Reset: the bar and the number go back to the first amounts, with the same 300 ms and 400 ms. estimated.

#### Hard Cases

- Above the limit: the bar never grows past its box. It scales to the used amount, and the limit line shows where the limit is. The badge and the key give the amount above the limit in words.
- No colour: the categories differ in the tone of one ink, and the key names each tone. The lightest tone is darker than the ground of the bar, so the part is still visible. Use at most 3 categories in one bar. For more, group the smallest into one part named "Other".
- A category with no amount: its cell stays in the key with 0.0 GB, and it takes no press.
- A small part: a part below 2% of the bar keeps a width of 2%, so a person can see it. The sketch has no such part.
- Narrow column: the key goes to 2 columns. A long category name wraps in its cell.
- Keyboard: each category is a button with a pressed state. The switch of the limit is one group of 2 choices. A screen reader gets the bar as one image, with the amounts in words.
- Reduced motion: the bar and the number change at once.

#### Notes

- The key is always on the screen, so this variation has no box that opens. Use the base states when the details are for a few people only.
- The badge says the one fact that needs an action: how much is free, that the plan is almost full, or how much is over. It has a gap of 6 px between its mark and its words, and only the over state is filled.
- The sketch uses 3 soft tones of one ink and a name for each tone.
- The bar is 10 px high. A bar of full ink is heavy next to the words, so no part of the bar is full ink.
- Reset is a kit soft button with no icon and no outline, and the switch of the limit is the kit soft switch. Add files, Reset and the switch of the limit stand for the events that change the amounts in a product. A product page can have none of them.
- The names of the categories, the amounts and the 2 limits are sample content.

## Notes

- The box opens in place, so the part below the meter moves down.
- The short text gives the answer that most people need, so the box stays closed for them.
- The same mark stands in the bar and in the box. So the box is also the legend of the bar.
- The slot contract of this part is the states `meter` and `details`.
- Kit controls in the place of the source's own: the bar is the kit meter, and the control is one full-width square block that opens the box in place. The box has a pale ground.
- The label, the amounts and the limit are sample content.
