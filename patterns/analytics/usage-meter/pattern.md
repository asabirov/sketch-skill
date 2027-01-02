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

- `category-breakdown`: a card with the title "Storage" and no badge at rest. Below the title, the used amount, "12.4", in large numbers with "GB used". One thin bar shows 3 categories in 3 soft tones of the ink, with a small gap between the parts, and the free part is the ground of the bar. A key of 4 cells below the bar gives the name and the amount of each category and of the free part. Each category is a button with a swatch and no frame. The foot has Add files at the left, which is the one filled button, and the visible label "Plan" with a select of 15 GB and 50 GB at the right. There is no Reset. The select has a pale fill and no border or outline at rest, and its value stands on the centre line of its box. No control has an outline at rest. The key starts on the same left edge as the title, the bar and Add files, and the select ends on the right edge. Opens on: the address of the page.
- `category-breakdown-near-limit`: the used amount is 14.8 GB, which is 95% of the limit or more. A filled pill with the words "Almost full" and no icon stands at the top right, with no amount and no outline. Opens on: Add files, when the used amount is 95% of the limit or more.
- `category-breakdown-over-limit`: the used amount is 16.4 GB, above the limit. There is no badge. The header says "GB used". The bar scales to the used amount, and a thin ink line marks the limit. The last cell of the key says "Over by" with a short line in the place of the swatch and the amount above the limit. Opens on: Add files, when the used amount is more than the limit.
- `category-breakdown-selected`: the large number is the amount of one category, with "GB in Photos, 50% of plan". The other parts of the bar are thin, and the text of the other categories of the key is lighter but still easy to read. The chosen category has a pale ground and no underline. Opens on: a press on a category of the key. A second press goes back to the total.
- `category-breakdown-larger-limit`: the select is on 50 GB. The same 16.4 GB is now a third of the bar, and there is no badge. Opens on: 50 GB in the select.
- `category-breakdown-empty`: the used amount is 0.0 with "GB used", the bar is empty and draws no part and no gap, there is no key row, and no category shows. One line of body text above the action row says "No files yet". Opens on: an account with no files.
- `category-breakdown-error`: there is no badge. A pale block in the place of the number, the bar and the key says only "Could not load" above a soft Try again button, centred across and down the block. Add files is off and the Plan select is off, with its value in the muted text colour. Opens on: a load that fails.
- `category-breakdown-loading`: there is no badge. A pulsing block in the place of the number, the bar and the key gives the status "Loading storage". Add files is off and the Plan select is off, with its value in the muted text colour. Opens on: the first load and a new period.
- `category-breakdown-long-values`: 5 categories with long names and large amounts, such as "Documents and archives" with 612.4 GB, at a 50 GB limit. The used amount is 1,024.5 GB with thousands separators, and there is no badge. The header says "GB used". The names wrap, the key keeps its columns and the foot wraps without sideways scroll on every screen. Opens on: a plan with many categories and large amounts.
- `category-breakdown-narrow`: the card in a column of 390 px. The key has 2 columns and 2 rows, with 4 cells, and the Plan label with its select ends on the right edge of its row, or wraps below Add files when it does not fit. Opens on: a column of 500 px or less.
- `category-breakdown-focus`: the focus outline is on one control, the first category of the key, Documents. It is the first Tab stop. No other control shows an outline. The outline is an ink line around the cell. Opens on: the Tab key. The next Tab stops are the other categories, Add files and the Plan select.

#### Transitions

- `category-breakdown` to `category-breakdown-near-limit`, and to `category-breakdown-over-limit`. Trigger: Add files. Moves: each part of the bar changes its width. 300 ms, ease-out. estimated. The large number counts to its new value in 400 ms and slows at the end. The page script draws the count. estimated. Over the limit, the header says "GB used" and the badge does not show.
- `category-breakdown-over-limit` to `category-breakdown-selected`, and back. Trigger: a press on a category. Moves: the other parts of the bar and the marks of the other categories thin (opacity), and the text of the other categories gets lighter (colour). 150 ms, ease. estimated. The large number counts to the amount of the category in 400 ms. estimated.
- `category-breakdown-over-limit` to `category-breakdown-larger-limit`. Trigger: 50 GB in the select. Moves: each part of the bar changes its width. 300 ms, ease-out. estimated.
- `category-breakdown-error` to `category-breakdown-loading`. Trigger: Try again. Moves: a block of 3 skeleton bars pulses (opacity) over 1000 ms, ease-in-out, while the values load. The sketch loads for 1200 ms, then shows the meter and puts the focus on Add files. estimated.
- `category-breakdown-loading` to `category-breakdown`. Trigger: the load ends. Moves: the meter appears at once. estimated.
- A press on Add files at the last step: nothing changes. The note says "All sample files added" and Add files is off. There is no Reset.
- A change of the Plan select: the bar changes its width at once, or with the 300 ms ease-out of the near and over states. estimated.

#### Hard Cases

- Above the limit: the bar never grows past its box. It scales to the used amount, and the limit line shows where the limit is. The key gives the amount above the limit in words, and there is no badge.
- No colour: the categories differ in the tone of one ink, and the key names each tone. The lightest tone is darker than the ground of the bar, so the part is still visible. Use at most 3 categories in one bar. For more, group the smallest into one part named "Other".
- A category with no amount: its cell stays in the key with 0.0 GB, and it takes no press.
- A small part: a part with an amount keeps a width of at least 3 px, so a person can see it. When the parts almost fill the bar, the other parts make room for that 3 px. The sketch has no such part in the base state.
- Narrow column: the key goes to 2 columns. A long category name wraps in its cell.
- Keyboard: each category is a button with a pressed state. The Plan select is one control with 2 choices, 15 GB and 50 GB. A screen reader gets the bar as one image, with the amounts in words.
- Reduced motion: the bar and the number change at once.

#### Notes

- The key is on the screen in each state except the empty state, so this variation has no box that opens. Use the base states when the details are for a few people only.
- The badge shows at rest only when the plan is almost full, and it names that state with no amount. The pill is filled and has no outline. Over the limit there is no badge, because the Over by key cell gives the amount.
- The sketch uses 3 soft tones of one ink and a name for each tone.
- The bar is 10 px high. A bar of full ink is heavy next to the words, so no part of the bar is full ink.
- The limit control is a kit select with a pale fill and no border, and its visible label is "Plan". Add files and the Plan select stand for the events that change the amounts in a product. A product page can have none of them.
- The names of the categories, the amounts and the 2 limits are sample content. Amounts of 1,000 GB or more use a thousands separator, as in 1,024.5.

## Notes

- The box opens in place, so the part below the meter moves down.
- The short text gives the answer that most people need, so the box stays closed for them.
- The same mark stands in the bar and in the box. So the box is also the legend of the bar.
- The slot contract of this part is the states `meter` and `details`.
- Kit controls in the place of the source's own: the bar is the kit meter, and the control is one full-width square block that opens the box in place. The box has a pale ground.
- The label, the amounts and the limit are sample content.
