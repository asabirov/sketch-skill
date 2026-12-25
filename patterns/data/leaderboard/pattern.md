# Leaderboard

Captured: 2026-11-20, recorded by an agent
Best for: a team product where a member compares many records by their rank in one number, and then opens one record.
Platforms: all
Row opens: on the record's own page. Each row of the source is a link to the page of its record. That page has its own pattern, `data/record-summary`.
Patterns: data/record-summary
Related: `data/fact-cards` has the same head above cards. `data/kanban` has the same head above columns of small cards.

## States

- `table`: The head is the head of `data/fact-cards`: the title, a search field, the metric switch, the filters Stage, Lead and Users in a week, and one button. The metric switch and the filters are a side column at 1024 px and up, and a Filters button opens them in a sheet below 1024 px. That button names the chosen metric, such as "Filters, MRR". The metric switch has the options MRR, Revenue and Users, and MRR is the first choice. The switch is the one control for the number and the order: the last column shows the chosen metric, and the row with the largest number is first. No box is around the table. Each row shows the rank, the avatar and the name of the record, 2 values and the number of the chosen metric. The value that names a person has the avatar of that person. A filter keeps this state, and the rank counts from 1 in the rows that match. Opens on: the page load, or a choice of MRR in the switch.
- `metric-changed`: the same table with a different metric. The head of the last column names that metric, and the row with the largest number is first. Opens on: a choice of Revenue or Users in the metric switch. The source shows this change after a choice in the option list of its select button. The owner asked for the metric switch as the one control, so the sketch has the switch and no select button.
- `no-match`: the head stays. One line, one hint and one button that clears the search or the filters take the place of the table. Opens on: words in the search field or a filter that no record matches. The source shows no such state.
- `filters-open`: the sheet of `data/fact-cards` with the metric switch and the filters, over the table that the member has. It shows below 1024 px. At 1024 px and up, the metric switch and the filters are in the side column, and this state shows the table with no sheet. Opens on: a press on the Filters button. The source shows no such state.
- `product-page`: a link back to the table, and one plain box. The box names the record and the pattern `data/record-summary`, which draws the page. Opens on: a click on a row.

## Transitions

The agent read the value of the table with `orca eval` and `document.getAnimations()`, after a choice of a number in the select button of the source. In the sketch, a choice in the metric switch plays that value. The agent read the value of a row from the style of the row. The option list of the source plays an animation of 150 ms. The sketch has no option list, so `transitions.json` does not have that value.

- `table` to `metric-changed`. Trigger: choose Revenue or Users in the metric switch. Moves: the table plays the animation `opacity`, from clear to solid. 250 ms, ease-in-out. measured.
- `metric-changed` to `table`. Trigger: choose MRR in the metric switch. Moves: the table plays the same animation. 250 ms, ease-in-out. measured.
- `table` to `table`. Trigger: the pointer goes over a row. Moves: the background of the row changes. 150 ms, cubic-bezier(0.4, 0, 0.2, 1). measured.
- `table` or `metric-changed` to `no-match`. Trigger: type in the search field, or set a filter. Moves: the sketch shows the line at once. 0 ms, none. estimated. The source has no such state.
- `table`, `metric-changed` or `no-match` to `filters-open`, and back. Trigger: press the Filters button, and then close the sheet. Moves: the sketch shows and hides the sheet at once. 0 ms, none. estimated. The source has no such state.
- `table` or `metric-changed` to `product-page`. Trigger: click a row. Moves: the sketch shows the plain box at once. 0 ms, none. estimated. The source loads a new page.

## Hard cases

- 1280 px screen: the side column is 232 px wide, and the table is 811 px wide. The head row of the table is 40 px high, and each row is 53 px high with a line below it.
- 1024 px screen: the side column stays, and the table is 728 px wide.
- 768 px screen: the table of the source is 758 px wide in a box of 671 px, so it scrolls sideways. The table of the sketch is 736 px wide, and it fits. The head is one row with the Filters button.
- 390 px screen: the table of the source keeps a width of 676 px, and it scrolls sideways in its box. The first 2 columns get narrower. The sketch does the same with a table of 676 px below the head, and the keyboard can scroll the table. The title and the search field are the first row of the head, and the Filters button and the button of the head are the second row. The number column is out of view until the member scrolls the table, and the Filters button names the metric.
- Many records: the source showed 100 rows on one page. An earlier capture showed 25 rows and a button for more rows. The sketch has 16 rows and no such button.
- Long name: not seen. The sketch cuts a long name with an ellipsis on one line, and the avatar keeps its size.
- No picture: a row of the source shows the logo of the company, or the first letter of its name in a box. The sketch shows 2 letters of the name in each avatar.
- No number: not seen. In the sketch, a product with no users has no MRR and no revenue. Its cell says "$0" or "0", and its row is last.
- Search: the search field of the source opens a list of results below the field. With no result, the list has one line and a link to the search page. In the sketch, the words filter the rows.
- Keyboard: in the sketch, the arrow keys change the metric in the switch, and the focus stays on the chosen option. The capture did not read the focus of the source.
- Slow network and failed load: not seen.

## Notes

  - the large head with its lines, the sponsor cards at the 2 sides, and the logos;
  - the second line of a row, and the 2 select buttons. One chooses the number, and one chooses a period.
- A row of the source has 2 small pictures: the logo of the company before its name, and the photo of the founder before the name of the founder. So a row has a square avatar for the product and a round avatar for the lead.
- The source has the columns Startup, Founder, MRR and MoM Growth. A choice in its select button changes the head of a number column and the order of the rows. The sketch shows the columns of the use case: Product, Stage, Lead and the number of the chosen metric.
- The second select button of the source is on only for one of its numbers. A product that needs a period can add a select button for it in the head.
- The source has no filter for its table. The owner asked for the head of the cards screen above the table. So the search field, the metric switch, the 3 filters, the sheet and `no-match` come from `data/fact-cards`, with no change.
- The source has a select button with an option list for the number. The owner asked for a metric switch in the head of the cards and the tables, and then for the switch as the one control here. So the sketch has no select button, and this pattern does not have the states of the option list and of a second number. A product with more numbers than one row of options can hold needs a select button.
- The source has its table in a box with a title, and the select button is in that box. The owner asked for no box around the table. So the sketch has no box and no second title.
- Keep these parts when the look changes: the rank is the first column, one control names the number that gives the rank, and the whole row is one link.
- The sketch keeps no brand, colour, logo, text or picture of the source. The products, the leads and the numbers are sample content.
- The frames and the pictures of the source are not committed.

## Variations

### `sort-heads` — Sort heads
File: sketch-sort-heads.html

Best for: a team product where a member compares 2 or more numbers of many records at the same time, and then opens one record.

Row opens: on the record's own page. A row of the source opens the cards of a category. In the sketch, a row opens the page of a product, which has its own pattern, `data/record-summary`. This is the designer's choice.

Related: `data/fact-cards` has the same head above cards. `data/leaderboard#ranked-groups` ranks groups of records.

#### States

- `sort-heads-table`: The head is the head of `data/fact-cards`: the title, a search field, the metric switch, the filters Stage, Lead and Users in a week, and one button. The metric switch and the filters are a side column at 1024 px and up, and a Filters button opens them in a sheet below 1024 px. That button names the chosen metric, such as "Filters, MRR". The metric switch has the options MRR, Revenue and Users, and MRR is the first choice. A title is above the table, and no box is around them. Each row shows the rank, the avatar and the name of the record, one value, and one column for each number of the chosen metric: the metric, its new amount in a week and its growth in a week. The head of a number column is a button. A mark in the head shows the direction of the order, and the numbers of that column are bold. A filter keeps this state. Opens on: the page load, or a choice of MRR in the switch while the first number gives the order.
- `sort-heads-sorted`: the same table in the order of a different number, or in the reverse order. The first click on a head puts the largest number first, and a second click turns the order round. The rank counts from 1 in each order. A choice in the metric switch keeps this state, the column and the direction. Opens on: a click on the head of a number column.
- `sort-heads-metric-changed`: the same table with the 3 numbers of a different metric. The heads of the number columns name that metric, and the row with the largest first number is first. Opens on: a choice of Revenue or Users in the metric switch, while the first number gives the order. The source shows no such state. Its Average and Median switch is not in the sketch. The owner asked for the metric switch, so it is the designer's drawing.
- `sort-heads-no-match`: the head and the title stay. One line, one hint and one button that clears the search or the filters take the place of the table. Opens on: words in the search field or a filter that no record matches. The source shows no such state.
- `sort-heads-filters-open`: the sheet of `data/fact-cards` with the metric switch and the filters, over the table that the member has. It shows below 1024 px. At 1024 px and up, the metric switch and the filters are in the side column, and this state shows the table with no sheet. Opens on: a press on the Filters button. The source shows no such state.
- `sort-heads-product-page`: a link back to the table, and one plain box. The box names the record and the pattern `data/record-summary`, which draws the page. Opens on: a click on a row.

#### Transitions

The agent read `document.getAnimations()` with `orca eval` after a click on a head, and it returned nothing. So `transitions.json` has no value.

- `sort-heads-table` to `sort-heads-sorted`, and back. Trigger: click the head of a number column. Moves: the rows change at once. 0 ms, none. measured.
- `sort-heads-table` to `sort-heads-metric-changed`, and back. Trigger: choose a metric in the switch. Moves: the rows change at once. 0 ms, none. estimated. The source has no such state.
- `sort-heads-table`, `sort-heads-sorted` or `sort-heads-metric-changed` to `sort-heads-no-match`. Trigger: type in the search field, or set a filter. Moves: the sketch shows the line at once. 0 ms, none. estimated. The source has no such state.
- `sort-heads-table`, `sort-heads-sorted`, `sort-heads-metric-changed` or `sort-heads-no-match` to `sort-heads-filters-open`, and back. Trigger: press the Filters button, and then close the sheet. Moves: the sketch shows and hides the sheet at once. 0 ms, none. estimated. The source has no such state.
- `sort-heads-table`, `sort-heads-sorted` or `sort-heads-metric-changed` to `sort-heads-product-page`. Trigger: click a row. Moves: the sketch shows the plain box at once. 0 ms, none. estimated. The source loads a new page.

#### Hard cases

- 1280 px screen: the side column is 232 px wide, and the table is 811 px wide. The head row of the table is 45 px high, and each row is 49 px high.
- 1024 px screen: the side column stays, and the table is 728 px wide.
- 768 px screen: the table is 736 px wide, and it fits. The head is one row with the Filters button.
- 390 px screen: the table of the source is 562 px wide, and it scrolls sideways in its box. A click on a head scrolls the table to that head. The table of the sketch is 672 px wide. It scrolls sideways below its title, and the keyboard can scroll it. The title and the search field are the first row of the head, and the Filters button and the button of the head are the second row.
- Many records: the source has 10 rows. The sketch has 16 rows.
- Long name: not seen. The sketch cuts a long name with an ellipsis on one line, and the avatar keeps its size.
- No picture: a row of the source shows an icon in a box before the name. The sketch shows 2 letters of the name in a square avatar.
- No number: not seen. In the sketch, a product with no users has no MRR, no revenue and no growth. An amount cell of its row says "$0" or "0", and the order uses it as the number 0. So its row is last when the largest amount is first, and first in the reverse order. Its growth cell says "None". In the order of the growth, its row is last in the 2 directions.
- Slow network and failed load: not seen.

#### Notes

- The pattern holds only the parts that a table with sort heads needs. The sketch leaves out the medals of the first 3 rows and the Average and Median switch of the source.
- The rows of the source have no column for a person. So a row has only the avatar of its record. The Lead filter of the head keeps the rows of one lead.
- The source has no filter for its table. The owner asked for the head of the cards screen above the table. So the search field, the metric switch, the 3 filters, the sheet and `sort-heads-no-match` come from `data/fact-cards`, with no change. The owner asked for the metric switch. It chooses the metric of the 3 number columns. A column head sets the order, so the head has no control for the order.
- The source has its table in a box with a title. The owner asked for no box around the table. The title stays above the table, because it names the week for the short column heads.
- The sketch plays no value on a row. The capture did not read a row of this source.
- Keep these parts when the look changes: the rank is the first column, the head of a number column is the sort control, a mark shows the direction, and the whole row is one link.
- The sketch keeps no brand, colour, logo, text or picture of the source. The products, the leads and the numbers are sample content.
- The frames and the pictures of the source are not committed.

### `ranked-groups` — Ranked groups
File: sketch-ranked-groups.html

Best for: a team product where a member compares groups of records by one number first, and then wants the best records of each group.

Row opens: on the record's own page. Each record of the source is a link to the page of that record. That page has its own pattern, `data/record-summary`.

Related: `data/fact-cards` has the same head above cards. `data/leaderboard#sort-heads` has one column for each number. `data/fact-cards#wide-grid` draws the page of one group.

#### States

- `ranked-groups-groups`: The head is the head of `data/fact-cards`: the title, a search field, the metric switch, the filters Stage, Lead and Users in a week, and one button. The metric switch and the filters are a side column at 1024 px and up, and a Filters button opens them in a sheet below 1024 px. That button names the chosen metric, such as "Filters, MRR". The metric switch has the options MRR, Revenue and Users, and MRR is the first choice. A heading names the chosen metric. Each group is one box, and the boxes are in the order of their number. The head of a box shows the rank, the name and the number of the group. Below the head are its 5 best records, each with its avatar at the left and its number at the right. Opens on: the page load, or a choice of MRR in the switch.
- `ranked-groups-metric-changed`: the same boxes with a different metric. The heading names that metric. The number of a group is the sum of that metric of its products, and the boxes and their records are in the order of that number. Opens on: a choice of Revenue or Users in the metric switch. The source shows no such state: it has one fixed number. The owner asked for the switch, so it is the designer's drawing.
- `ranked-groups-no-match`: the head and the heading stay. One line, one hint and one button that clears the search or the filters take the place of the boxes. Opens on: words in the search field or a filter that no record matches. The source shows no such state.
- `ranked-groups-filters-open`: the sheet of `data/fact-cards` with the metric switch and the filters, over the groups that the member has. It shows below 1024 px. At 1024 px and up, the metric switch and the filters are in the side column, and this state shows the groups with no sheet. Opens on: a press on the Filters button. The source shows no such state.
- `ranked-groups-product-page`: a link back to the groups, and one plain box. The box names the record and the pattern `data/record-summary`, which draws the page. Opens on: a click on a record.

#### Transitions

`transitions.json` has no value. The source has no control that changes the boxes, and the capture did not read a record of this source.

- `ranked-groups-groups` to `ranked-groups-metric-changed`, and back. Trigger: choose a metric in the switch. Moves: the numbers and the order change at once. 0 ms, none. estimated. The source has no such state.
- `ranked-groups-groups` or `ranked-groups-metric-changed` to `ranked-groups-no-match`. Trigger: type in the search field, or set a filter. Moves: the sketch shows the line at once. 0 ms, none. estimated. The source has no such state.
- `ranked-groups-groups`, `ranked-groups-metric-changed` or `ranked-groups-no-match` to `ranked-groups-filters-open`, and back. Trigger: press the Filters button, and then close the sheet. Moves: the sketch shows and hides the sheet at once. 0 ms, none. estimated. The source has no such state.
- `ranked-groups-groups` or `ranked-groups-metric-changed` to `ranked-groups-product-page`. Trigger: click a record. Moves: the sketch shows the plain box at once. 0 ms, none. estimated. The source loads a new page.

#### Hard cases

- 1280 px and 1024 px screen: the side column is 232 px wide, and each box is 576 px wide. The space between 2 boxes is 12 px.
- 768 px screen: the column is 576 px wide, and the head and each box have this width. The head is one row with the Filters button.
- 390 px screen: the head and each box are 358 px wide. The title and the search field are the first row of the head, and the Filters button and the button of the head are the second row.
- Long name: not seen. The sketch cuts a long name with an ellipsis on one line, and the avatar keeps its size.
- Many groups: the source has 112 boxes. The sketch has 4 boxes, one for each stage that has products.
- Group with fewer than 5 records: the box shows the records that it has.
- No picture: a record of the source shows the logo of the company. The sketch shows 2 letters of the name in a square avatar.
- Search and filters: in the sketch, a search or a filter keeps the rank and the number of each group, and it hides a group with no match. The source has no search on this page.
- Slow network and failed load: not seen.

#### Notes

- The pattern holds only the parts that ranked groups need. The sketch leaves out the flags, the count of records and the share of each record of the source.
- The source has one fixed number, and no control chooses it. The owner asked for a metric switch in the head of the cards and the tables, so the switch chooses the number here. In the sketch, the number of a stage is the sum of the chosen metric of its products.
- In the source, the name of a group opens the cards of that group. In the sketch, the name is not a link. The pattern `data/fact-cards#wide-grid` draws the page of one group.
- The source has no filter. The owner asked for the head of the cards screen above ranked rows. So the search field, the metric switch, the 3 filters, the sheet and `ranked-groups-no-match` come from `data/fact-cards`, with no change. The source has one fixed order, so the head has no control for the order.
- The owner asked for no box around a table. Each group keeps its box, because the box is the group: it holds the rank, the name and the number of the group with its records. No box is around all groups.
- The sketch plays no value on a record. The capture did not read a record of this source.
- Keep these parts when the look changes: the rank and the number of a group are in the head of its box, the best records are below the head, and each record is one link.
- The sketch keeps no brand, colour, logo, text or picture of the source. The products, the leads and the numbers are sample content.
- The frames and the pictures of the source are not committed.
