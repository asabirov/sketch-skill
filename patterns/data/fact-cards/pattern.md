# Fact cards

Captured: 2026-11-20, recorded by an agent
Best for: a team product where a member scans many records by their main numbers, and then opens one record.
Platforms: all
Row opens: on the record's own page. Each card of the source is a link to the page of its record. That page has its own pattern, `data/record-summary`.
Patterns: data/record-summary
Related: `data/kanban` is one column of small cards for each group, with the same head. `data/leaderboard` has the same head above ranked rows. `navigation/bottom-sheet` has the motion and the drag of a sheet.

## States

- `cards`: at 1024 px and up, the title, a search field, a metric switch and the filters Stage, Lead and Users in a week are a side column at the left. A sort select and one button are above the cards, at their right edge. Below 1024 px, the head is one row: the title, the search field, a Filters button, the sort select and the button. The Filters button names the chosen metric, such as "Filters, MRR". Each card shows a small picture, the name, the stage, 2 lines of words, the avatar and the name of the lead, and 3 numbers. The metric switch has the options MRR, Revenue and Users, and MRR is the first choice. The first number of a card is the chosen metric, and the card with the largest number is first. Opens on: the page load, a choice of MRR in the switch, or the "Clear" button of the filters while MRR is the metric.
- `filtered`: the same screen with only the cards that match. A "Clear" button shows after the filters while a filter has a value. Below 1024 px, the Filters button shows the count of the filters that have a value before the metric, such as "Filters (2), MRR". Opens on: a value in a filter, or words in the search field.
- `metric-changed`: the same screen with a different metric. The first number of each card is the chosen metric with its name, the second number is the growth of that metric, and the card with the largest number is first. The first option of the sort select names this order, and the member can choose a different order there. A filter keeps the chosen metric, and the "Clear" button does not change it. Below 1024 px, the switch is the first part of the sheet of `filters-open`, and the Filters button names the new metric. Opens on: a choice of Revenue or Users in the metric switch. The source shows no such state: the capture recorded no metric switch. The owner asked for the switch, so it is the designer's drawing.
- `no-match`: the head stays. A box takes the place of the cards. It has one line that says that no record matches, one hint, and one button that clears the filters or the search. Opens on: a filter or words that no record matches.
- `filters-open`: below 1024 px, a sheet at the bottom of the screen has the metric switch, the filters, a Close button, and one button that names the count of the cards that match. The screen behind the sheet is dimmed, and it takes no input. The cards behind the sheet change with each filter and with the metric. At 1024 px and up, the metric switch and the filters are in the side column, and this state shows the cards with no sheet. Opens on: a press on the Filters button. The source has a "Filters" button on a narrow screen. This record does not have the look of its open panel, so the sheet is the designer's drawing.
- `product-page`: a link back to the cards, and one plain box. The box names the record and the pattern `data/record-summary`, which draws the page. Opens on: a click on a card.

## Transitions

The agent read the value from the style of a card with `orca eval`. The agent also put the pointer on a card, and the border changed.

- `cards` to `cards`. Trigger: the pointer goes over a card. Moves: the border of the card goes from grey to ink. 150 ms, cubic-bezier(0.4, 0, 0.2, 1). measured.
- `cards` to `filtered`, and `filtered` to `no-match`. Trigger: set a filter, or type in the search field. Moves: the cards change at once. 0 ms, none. estimated. The capture read no transition for a change of the cards.
- `cards` to `metric-changed`, and back. Trigger: choose a metric in the switch. Moves: the numbers and the order of the cards change at once. 0 ms, none. estimated. The source has no such state.
- `cards`, `filtered`, `metric-changed` or `no-match` to `filters-open`, and back. Trigger: press the Filters button. The Close button, the last button of the sheet, a press outside the sheet, or Escape closes the sheet. Moves: the sketch shows and hides the sheet at once. 0 ms, none. estimated. `navigation/bottom-sheet` records the motion of a sheet.
- `cards`, `filtered` or `metric-changed` to `product-page`. Trigger: click a card. Moves: the sketch shows the plain box at once. 0 ms, none. estimated. The source loads a new page.

## Hard cases

- 1280 px screen: the side column is 232 px wide, and the cards are 811 px wide in 3 columns. The search field, the metric switch and the filters stay in view while the cards scroll. The metric switch has the width of the side column, and each of its 3 options is 74 px wide and 44 px high.
- 1024 px screen: the side column stays, and the cards are 728 px wide in 2 columns. The grid has as many columns as fit, and each column is 240 px wide or more.
- 768 px screen: the head is one row with a height of 44 px, and the cards are in 2 columns. In the sheet, the metric switch is the first row, and the 3 filters are the next row. The sheet is 317 px high.
- 390 px screen: the title and the search field are the first row. The Filters button is the second row, and the sort select and the button are the third row. The cards are in 1 column. In the sheet, the metric switch is the first row, the stage and the lead are the next row, and the users are the third row. The sheet is 404 px high.
- Head below 1024 px: the closed head does not show the metric switch. The Filters button names the chosen metric after the count, such as "Filters (2), Revenue". The owner asked for the name there, so the member sees what the numbers mean before the sheet opens. With that longest text, the search field is 128 px wide at 768 px.
- Keyboard on the metric switch: the switch is one Tab stop. The arrow keys choose the next option, and the focus stays on the switch.
- Keyboard in the sheet: the focus goes to the chosen option of the metric switch. Tab stays in the sheet. Escape closes the sheet, and the focus goes back to the Filters button.
- Long name: the source cuts a name on one line. The sketch cuts a name after 2 lines.
- Long name of a lead: the sketch cuts it with an ellipsis on one line, and the avatar keeps its size.
- No picture of a lead: the sketch shows 2 letters of the name in a round avatar.
- No picture: the source shows the first letter of the name in a box. The sketch shows the same empty box for each record.
- No number: not seen. In the sketch, a product with no users has no MRR and no revenue. Its card shows the number "$0" or "0" and the growth "None", and it is last in the order of each metric.
- Many records: the capture did not scroll to the end of `/acquire`. The sketch has 16 cards.
- No match: the source shows a box with one line, one hint and one button that clears the filters. The sketch keeps the 3 parts.
- Slow network and failed load of the cards: not seen.

## Notes

  - the large head with its lines, the sponsor cards at the 2 sides, and the logos;
  - the "FOR SALE" mark, the view count and the like count of a card, and its category chip;
  - the line with the count of results, and the icon of the empty box.
- The source has its filters in a panel at the left of the cards. The sketch first had the filters in one row above the cards. Then the owner asked for a side column on a large screen, and for a head that takes less of the first screen on a tablet. So the filters are a side column at 1024 px and up, and one button with a sheet below 1024 px.
- The owner asked for a metric switch with MRR first. The switch is a row of 3 options, so the member sees each metric without a click. It is with the filters: in the side column at 1024 px and up, and in the sheet below 1024 px. In a trial with the switch beside the Filters button, the search field was 49 px wide at 820 px and 26 px wide at 768 px. So the sheet has the switch, and the first screen keeps its cards.
- The metric is not a filter. The "Clear" button and the count on the Filters button leave it out.
- With a side column in a page of 811 px, the cards had only 2 columns, and a table was 559 px wide. So the page is 264 px wider at 1024 px and up, and the cards keep their 811 px.
- The sheet of the filters has no motion and no drag. `navigation/bottom-sheet` records these parts of a sheet.
- The avatar and the name of the lead on a card are the owner's choice. The capture did not record a person on a card of the source. The owner asked for a smaller lead. So the avatar is 24 px, and the name is in smaller and quieter text than the name of the product.
- The head of this pattern is also the head of `data/leaderboard`, because the owner asked for the same head above the cards and above a table. Only the control that sets the order differs. It is the sort select here. Its options are the order of the chosen metric, "Newest first" and "Name".
- `/acquire` asks for an account before it applies a filter. `/search` has the same panel and the same cards, and it applies a filter with no account. So `filtered` and `no-match` come from `/search`.
- The panel of the source has 12 filters. The sketch has 3 filters for the use case: the stage, the users in a week and the lead. The MRR and the revenue of the sketch are in dollars.
- The card of this pattern is one part. A pattern that shows such cards draws a plain box for each card, and it names this pattern. The `data/fact-cards#wide-grid` variation and `data/record-summary` do so.
- Keep these parts when the look changes: each filter is in view on a large screen, the head is one row on a tablet, the whole card is one link, each card has the same numbers at the same place, and the focus goes back to the card after the page of the record.
- The sketch keeps no brand, colour, logo, text or picture of the source. The products, the leads and the numbers are sample content.
- The frames and the pictures of the source are not committed.

## Variations

### `wide-grid` — Wide grid
File: sketch-wide-grid.html

Best for: a team product where a member chooses one group of records, and then scans all records of that group.

Row opens: on the record's own page. Each card of the source is a link to the page of its record. That page has its own pattern, `data/record-summary`.

Related: `data/kanban` shows the records of each group in one column. `data/fact-cards#card-strips` has one row of small cards for each group.

#### States

- `wide-grid-cards`: the title is at the left of the top row. A metric switch, a search field and one button are at the right. The metric switch has the options MRR, Revenue and Users, and MRR is the first choice. The cards take the full column. The first 9 cards show, and a "Load more" button shows the others. A group of links below the cards leads to each stage. Each card is a plain box with the name of its record and the number of the chosen metric, because the card has its own pattern, `data/fact-cards`. The box with the largest number is first. Opens on: the page load, the path of a group while MRR is the metric, or a choice of MRR in the switch. The source shows no such screen with all records.
- `wide-grid-filtered`: the page of one group. A path above the title leads back to all records, and the name of the group is the title. The links below the cards lead to the other groups. Opens on: a link of a group, or words in the search field.
- `wide-grid-metric-changed`: the same grid with a different metric. Each box names that metric and its number, and the box with the largest number is first. A group, a search and the path back keep the chosen metric. Opens on: a choice of Revenue or Users in the metric switch. The source shows no such state. The owner asked for the switch, so it is the designer's drawing.
- `wide-grid-no-match`: the path and the title stay. A box takes the place of the cards. It has one line that says that the group has no record, one hint, and one button that shows all records. Opens on: a group with no record, or words that no record matches. The source shows no such state.
- `wide-grid-product-page`: a link back to the cards, and one plain box. The box names the record and the pattern `data/record-summary`, which draws the page. Opens on: a click on a card.

#### Transitions

`transitions.json` has no value. The capture read no transition for a change of the cards. The value of a card is in the pattern `data/fact-cards`.

- `wide-grid-cards` to `wide-grid-metric-changed`, and back. Trigger: choose a metric in the switch. Moves: the boxes change at once. 0 ms, none. estimated. The source has no such state.
- `wide-grid-cards` or `wide-grid-metric-changed` to `wide-grid-filtered`, and to `wide-grid-no-match`. Trigger: click a link of a group, or type in the search field. Moves: the cards change at once. 0 ms, none. estimated. The source loads a new page for a group.
- `wide-grid-cards` to `wide-grid-cards`. Trigger: click "Load more". Moves: the other cards show at once. 0 ms, none. estimated. The capture did not read this change.
- `wide-grid-cards`, `wide-grid-filtered` or `wide-grid-metric-changed` to `wide-grid-product-page`. Trigger: click a card. Moves: the sketch shows the plain box at once. 0 ms, none. estimated. The source loads a new page.

#### Hard cases

- 1280 px screen: the column is 811 px wide, and the cards are in 3 columns. The head is one row: the title, the metric switch, the search field and the button. The metric switch is 216 px wide.
- 768 px screen: the cards are in 2 columns. The sketch changes to 3 columns at 1000 px, and to 2 columns at 600 px. The head is one row from 732 px. Below 1024 px, the search field is 204 px wide. Below 732 px, the search field and the button go to a second row.
- 390 px screen: the head has 3 rows: the title, the metric switch, and the search field with the button. The cards start 56 px lower than with no switch. The cards are in 1 column, and the links of the groups go to a second line.
- Long title: the title goes to a second line beside the metric switch.
- Keyboard on the switch: the arrow keys change the metric, and the focus stays on the chosen option.
- Many records: the source shows 30 cards, and then a "Load more" button. The sketch shows 9 of its 16 cards, and the button shows the other 7. The focus then goes to the first new card.
- Empty group: not seen. Each category of the source has records. The sketch draws `wide-grid-no-match` for a stage with no product.
- Search: the search field of the source opens a list of results below the field. In the sketch, the words filter the cards, and the title names the words.
- Slow network and failed load: not seen.

#### Notes

- This variation holds only the parts that a page of one group needs: the path, the title, the grid, the "Load more" button and the links to the other groups. The sketch leaves out the large head, the sponsor cards at the 2 sides and the logos of the source.
- A card is a part of the pattern `data/fact-cards`. So this sketch draws one plain box for each card, with a caption that names that pattern. A box shows the number of the chosen metric, so the effect of the switch is in view. Put the card of that pattern in each box.
- The source is the page of one group, so it is `wide-grid-filtered` in the sketch. `wide-grid-cards` is the same grid with all products. This screen, the search and `wide-grid-no-match` are the designer's choice.
- The owner asked for the same metric switch as in the head of `data/fact-cards`. This page has no filters and no Filters button, so the switch is in the head, in view at each width. The metric is not a filter.
- The source has its title and its search field in the middle of the page. The owner asked for a page in balance. So the title is at the left edge of the cards and the search field is at the right edge. This page has no filters, because the group is the only filter.
- Keep these parts when the look changes: the group is the only filter, the path leads back to all records, and the links to the other groups are below the cards.
- The sketch keeps no brand, colour, logo, text or picture of the source. The products, the leads and the numbers are sample content.
- The frames and the pictures of the source are not committed.

### `card-strips` — Card strips
File: sketch-card-strips.html

Best for: a team product where a member wants a look at each group of records before a choice.

Row opens: on the record's own page. Each small card of the source is a link to the page of its record. That page has its own pattern, `data/record-summary`.

Related: `data/leaderboard` is the table of the source. `data/kanban` is one column of small cards for each group.

#### States

- `card-strips-cards`: a title is at the top. Below it is one row of small cards for each group. A row has the name of the group at the left, and a "View all" link at the right. Each small card is 220 px wide, with a small picture, the name and 3 numbers. A row scrolls sideways, and the page does not. Opens on: the page load.
- `card-strips-group`: a link back to the rows, and one plain box. The box names the group and the pattern `data/fact-cards`, which draws the cards of one group. Opens on: a click on a "View all" link.
- `card-strips-product-page`: a link back to the rows, and one plain box. The box names the record and the pattern `data/record-summary`, which draws the page. Opens on: a click on a small card.

#### Transitions

The agent did not read a value on a small card of the first page. The agent read the value of the border on a card of `/acquire` with `orca eval`.

- `card-strips-cards` to `card-strips-cards`. Trigger: the pointer goes over a small card. Moves: the border of the card goes from grey to ink. 150 ms, cubic-bezier(0.4, 0, 0.2, 1). estimated.
- `card-strips-cards` to `card-strips-group`, and `card-strips-cards` to `card-strips-product-page`. Trigger: click a "View all" link, or click a small card. Moves: the sketch shows the plain box at once. 0 ms, none. estimated. The source loads a new page.

#### Hard cases

- 1280 px screen: the column is 811 px wide, and 3 small cards are in view in each row.
- 768 px screen: 3 small cards are in view in each row.
- 390 px screen: one small card is in view, and a part of the second card shows that the row scrolls.
- Group with few records: the row has no scroll. Its cards stay at the left.
- Group with no record: not seen. In the sketch, such a group has no row.
- Long name: the sketch cuts a name with an ellipsis on one line.
- Keyboard: each small card is a link. In the sketch, the focus on a card scrolls its row, so the card is in view. The capture did not read the focus of the source.
- Slow network and failed load: not seen.

#### Notes

- This variation holds only the parts that rows of small cards need. The sketch leaves out the large head, the sponsor cards at the 2 sides, the logos and the table of the source. The table has its own pattern, `data/leaderboard`.
- A small card is the part of this variation. It has no 2 lines of words, so it is not the card of `data/fact-cards`.
- Each "View all" link of the source leads to `/acquire`, which `data/fact-cards` draws. So `card-strips-group` shows only a plain box with the name of that pattern.
- This variation has no search field. A search gives a list of cards, and `data/fact-cards` draws that list.
- Keep these parts when the look changes: one row for each group, the link to the full group at the end of the head of the row, and the focus goes back to the small card after the page of the record.
- The sketch keeps no brand, colour, logo, text or picture of the source. The products, the leads and the numbers are sample content.
- The frames and the pictures of the source are not committed.
