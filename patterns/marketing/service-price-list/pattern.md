# Service price list

Captured: 2026-12-01, recorded by an agent
Best for: a visitor of a public product page reads the price and the delivery time of each single service.
Platforms: web
Row opens: no rows. A row holds one service and its price, and it opens nothing.
Patterns: none
Related: `marketing/service-price-list` is a list with one word at the end of each row. `marketing/pricing-plan-columns` compares plans. `data/table-pager` is a table of records in an app.

One row for each service, with a rule below it. The source has 2 forms of the list, and the sketch draws each form as one state. No control changes one form to the other.

## States

- `default`: the first form. One muted statement of 3 lines in the middle. 6 rows follow. A row has the name of the service with its delivery time below it at the start, and the price at the end. Opens on: scroll to the section.
- `check-rows`: the second form, from other pages of the source. A title in the middle and a small soft button to the pricing page. 7 rows follow, with a rule above the first row. A row has the name of the service at the start and a check in a circle at the end. Opens on: scroll to the section on those pages.

## Transitions

- The list has no transition. `transitions.json` is empty.

## Hard cases

- Narrow screen: the name wraps, and the price stays on one line at the end of the row. The agent drew this, because the capture has no phone picture of this section.
- No delivery time: the source shows "N/A" in the second line of such a row. The row keeps its height.
- Check with no words: in the second form, the check needs a name for a screen reader, such as "Included".
- Long list: the source shows at most 9 rows. For more rows, use groups with a title.
- Slow network and errors: the section loads with the page. The source shows no loading state and no error state.

## Notes

- Keep the price at the end of the row and on one line, so that the eye reads down one column.
- Use the first form when the prices differ. Use the second form when each service is free or included.
- The sketch has one part that the kit lacks: `sketch-button soft` with `pill` and a small size. It adds the glyph `check-circle`.
- The words, the names and the numbers are sample content. The pictures of the source are not in the sketch.

## Variations

### `included-word` — Product comparison table
File: sketch-included-word.html

Best for: a visitor of a public product page reads all that one plan includes, row by row, before the visitor pays.

Row opens: no rows. A row holds one feature and one word, and it opens nothing.

Related: `marketing/service-price-list` has a price or a check at the end of each row. `marketing/pricing-feature-matrix` compares the same rows across 3 plans. `marketing/pricing-plan-columns` shows the plans side by side.

#### States

- `included-word-default`: a title of 3 lines and one line of lead in the middle. 10 rows follow. A rule is above each row and below the last row. A row has the feature at the start in muted ink, and the bold word "Included" at the end. Opens on: scroll to the section.

#### Transitions

- The table has no transition. `transitions.json` is empty.

#### Hard Cases

- One value column: the source shows one column of values, and each value is "Included". The earlier sketch showed 3 products side by side. The source shows no such table, so this sketch does not draw it.
- Narrow screen: the feature wraps, and the word stays on one line at the end of the row. The agent drew this, because the capture has no phone picture of this section.
- Note marks: a feature that needs a legal note has a small note mark in the source. The note is at the end of the page.
- Different values: when a row has a different value, such as a number, keep it bold and at the end of the row.
- Slow network and errors: the section loads with the page. The source shows no loading state and no error state.

#### Notes

- Keep the feature muted and the value bold. The eye reads down the column of values.
- Put the price in the title, so that the visitor reads the cost before the list.
- For 2 or more plans, use `marketing/pricing-feature-matrix`.
- The words, the names and the numbers are sample content. The pictures of the source are not in the sketch.
