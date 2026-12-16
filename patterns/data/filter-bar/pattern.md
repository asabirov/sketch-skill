# Transaction filters

Captured: 2026-12-01, recorded by an agent
Best for: a long list of payments, where a person narrows the list by date, by words or by amount, and sometimes by a less common field.
Row opens: no rows.
Patterns: none
Related: `analytics/report-controls` sets one range and one direction for a whole report. `analytics/range-brush` sets a range on a chart. `data/table-view-menus` saves a set of filters as a view. `data/table-cell-edit` is the list that these filters change.

## States

- `bar`: a Filters button with a glyph of 3 lines, then one button for each of the 3 most used filters: Date, Keyword and Amount. Each of the 3 has a chevron. Opens on: the address of the page.
- `filters-open`: a popover with 2 columns. The left column lists each kind of filter with a glyph. The chosen kind has a wash and a chevron. The right column edits the chosen kind. The first kind takes a sentence in plain words: a tag at the right, a text field, the word Suggested, and 3 sample sentences as links. Opens on: a click on Filters.
- `date-open`: a popover with a select of set ranges, a From field, a dash and a To field, and a grid of months. The grid has 2 years side by side, and each year has 3 columns of months with no gaps. The months of the range are one band of wash, and the last month is darker. An arrow beside the first year shows the earlier years. Opens on: a click on Date.
- `date-range-set`: the band goes from one month to another month, the 2 end months are darker, the fields name the 2 months, and the select says Custom. The source shows only the range of all time. The sketch draws this state. Opens on: a click on a start month, then a click on an end month.
- `keyword-open`: a popover with a search field that has a search glyph inside, and the recent search words as check boxes. A word that is a recipient has a tag. Opens on: a click on Keyword.
- `amount-open`: a popover with the direction as 3 radio buttons in a column (any, in or out) and 3 number fields: a specific amount, at least and no more than. Each field has its sign and the currency sign inside, before the number. Opens on: a click on Amount.
- `amount-set`: the Amount button names its value and has a clear button. The source shows no set filter, so this state is drawn. Opens on: a value in the Amount popover.

## Transitions

- `bar` to `date-open`, to `keyword-open` and to `amount-open`. Trigger: a click on the button. Moves: the chevron of the button turns 180° (transform). 200 ms, cubic-bezier(0.35, 0, 0.25, 1). measured. The popover shows at once. measured.
- `bar` to `keyword-open`. Trigger: the same click. Moves: the focus ring of the search field shows (outline-color). 80 ms, linear. measured.
- `bar` to `filters-open`. Trigger: a click on Filters. Moves: nothing. The popover shows at once. measured.
- `date-open` to `date-range-set`. Trigger: 2 clicks on months. Moves: nothing. The band changes at once. estimated.
- `amount-open` to `amount-set`. Trigger: a typed amount. Moves: nothing. The button and the list change at once. estimated.

## Hard cases

- Many kinds of filter: the 3 most used kinds have their own buttons. Each other kind is one row in the Filters popover.
- A range of one month: the first click sets the start and the end to the same month. The next click sets the end.
- An end before the start: the sketch swaps the 2 months. The source capture does not show this case.
- A month after today: the cell is off.
- A recent word that is also a recipient: the row has a tag, so a person knows that it matches a name and not a memo.
- An amount range: a person fills At least and No more than together. A specific amount turns the other 2 fields off.
- A set filter: the button names the value. The source shows no set filter. The sketch adds a clear button to the set Amount button. Amount is the last button, so its new width moves no other button.
- Narrow screen: at 390 px the buttons wrap, the 2 columns of the Filters popover become 1 column, and the list of kinds scrolls.

## Notes

- The most used filters are one click away. The full list of kinds is behind one button, so the bar stays short.
- Each popover edits one question. The list below changes with each choice, with no Apply button.
- The date range is a band and not a set of separate buttons. A person sees one range, with a start and an end.
- The dash between From and To says that the 2 fields are one range.
- The sign inside each amount field (=, ≥, ≤) says what the number means before a person reads the label.
- The amount filter asks for the direction first, because "more than 500" means a different thing for money in and money out.
- New components in this sketch: `sketch-range-grid`, `sketch-range-fields` and `sketch-input-group` with `sketch-addon`. New glyphs: `filter-lines`, `sparkle`, `at-least`, `coin`, `tag`, `store`, `bank`, `wallet`, `card`, `status` and `paperclip`.
- Drawn by the agent, because the capture opened only the first kind of the Filters popover: the check boxes of each other kind.
- The sketch has a Later years arrow after a click on the Earlier years arrow. The source capture shows only the Earlier years arrow.
