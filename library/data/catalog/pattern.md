# Catalog views

Captured: 2026-11-20, recorded by an agent
Best for: a product with one set of records that people scan by picture, compare by field and follow by status. The variation with-sets is a large public catalog of offers or items, with ready sets above the table of all items.
Row opens: in a pane. The source opens the record in a dialog over the list and keeps the address. No allowed value names a dialog, and `in a pane` is the nearest.
Related: these patterns are near the variation with-sets. `data/table-pager` is the foot of a long table with a pager. The foot of the table of with-sets is this pager: the count in bold, then First page, Previous page, Next page and Last page. The range of the rows stays above the table. `analytics/report-controls` is a bar of filters for a report. `settings/add-ons` is a catalog of add-ons that a person adds to their account. Each row of with-sets is an item with one fact, and the person takes it on its own page. `data/ranked-groups` lists records in ranked groups.

## States

- `card-view`: a toolbar with one tab for each view, an All views button after the tabs, and Filter and Sort as icon buttons at the right. The tab of the current view has a mark. Under the toolbar, one card for each record, with a picture, the name and labelled fields. A line gives the count of records. Opens on: a card view in the list of views. The source opens on a table view. The sketch opens on this state.
- `table-view`: the same toolbar and the same records, with one row for each record and one column for each field. Opens on: a table view in the list of views.
- `board-view`: the same toolbar and the same records, with one column for each status. Each column shows its name, then its count on a pale ground, and one small card for each record. Opens on: a board view in the list of views.
- `view-list`: the list of views, open under the All views button. Each view has a mark for its kind, and the current view has a check. Opens on: a click on the All views button. The source list also has a search field and group names. The sketch leaves them out.
- `filter-open`: the filter, open under the Filter button, with one condition on the Status field. Opens on: a click on Filter. The source shows one row for each condition, with a field, a rule, a value and a remove button. The sketch draws one condition as a choice of values.
- `filtered`: the card view with only the records that match. The Filter button has a mark, and a chip under the tabs names the condition and removes it. Opens on: a view that has a filter, or a value in the filter.
- `sort-open`: the sort, open under the Sort button, with the field and the direction. Opens on: a click on Sort.
- `record-open`: one record in a dialog over the list, with all its fields, Previous and Next buttons and a close button. Opens on: a click on a card or on the name in a row.
- `no-match`: the toolbar with the filter mark and the chip, no records, and a count line that reads none. Opens on: a search term or a filter value that no record has. The source shows no message and no action that removes the term.

## Transitions

- `view-list` to `card-view`. Trigger: click a card view in the list of views, or its tab. Moves: a placeholder for the view name pulses in the toolbar while the view loads. 1200 ms, ease-in-out. measured.
- `view-list` to `table-view`. Trigger: click a table view in the list of views, or its tab. Moves: a placeholder for the view name pulses in the toolbar while the view loads. 1200 ms, ease-in-out. measured.
- `view-list` to `board-view`. Trigger: click a board view in the list of views, or its tab. Moves: a placeholder for the view name pulses in the toolbar while the view loads. 1200 ms, ease-in-out. measured.
- `view-list` to `filtered`. Trigger: click a view that has a filter in the list of views. Moves: a placeholder for the view name pulses in the toolbar while the view loads. 1200 ms, ease-in-out. measured.
- `filter-open` to `filtered`. Trigger: choose a value in the filter. Moves: the same pulse of the view name. 1200 ms, ease-in-out. estimated. The capture changed no condition, so the sketch uses the value of a view change.
- `card-view`, `table-view`, `board-view` or `filtered` to `view-list`. Trigger: click the All views button. Moves: the list of views shows at once. 0 ms, none. measured.
- `card-view` or `filtered` to `filter-open`. Trigger: click Filter. Moves: the filter shows at once. 0 ms, none. measured.
- `table-view` to `sort-open`. Trigger: click Sort. Moves: the sort shows at once. 0 ms, none. measured.
- `card-view` to `record-open`. Trigger: click a card. Moves: the dialog shows at once over the list. 0 ms, none. measured.
- `record-open` to `card-view`. Trigger: press Escape or click the close button. Moves: the dialog goes at once. 0 ms, none. measured.
- Entry to `no-match`. Trigger: type a search term that no record has. Moves: the records go at once. 0 ms, none. measured. The sketch opens this state from a filter value that no record has.

## Hard cases

- No match: the source shows an empty area, and the count line at the bottom reads none. It shows no message and no action that removes the search term or the filter.
- Slow network: the placeholder for the view name pulses until the view arrives. One pulse is 1200 ms. The capture did not read the number of pulses.
- Many views: the list of views has a search field at its top, and group names between the views.
- Applied filter or sort: the button shows the count, such as 2 filters, and takes a mark. The view keeps the filter and the sort when the person leaves it.
- Wide board: the columns keep their width, and the board scrolls sideways in its own area. The page does not scroll sideways.
- 390 px screen: the toolbar shows only the tab of the current view, and the All views button lists the other views. The table of the source scrolls sideways. In the sketch, each row of the table stacks.
- Long name: not seen. Let the name wrap in a card and in a row.
- Empty board column: not seen. Keep the column and its count.

## Variations

- `view-tabs`: each view is a tab in a row over the records, so one click changes the view. Filter and Sort are icon buttons at the right. A More button opens the list of all views. A filter shows as a chip under the tabs. Use it when the product has few views, and people change the view often. File: sketch.html.
- `display-panel`: one Display button at the right opens a panel with the choice of view and the sort. `view-list` and `sort-open` show this panel. Filter stays a button at the left. Use it when people set the view one time and seldom change it. File: sketch-display-panel.html.
- `side-list`: the views are a list beside the records, and the toolbar has only Filter and Sort. Below 1000 px, a Views button shows the list, and `view-list` shows it open. Use it when each view is a place that people name and go back to. File: sketch-side-list.html.
- `with-sets`: a public catalog with ready sets of items above the table of all items. It has its own states, and the text below describes them.

### `with-sets` — Catalog with ready sets
File: sketch-with-sets.html

Scenario: a person looks in a large public catalog for one item, or takes a ready set of items for a common need. This sentence is for the owner to confirm.

Use it for a large catalog of offers or items, such as partner offers, courses, templates or goods. Row opens: on the record's own page. Each row of the source ends with an arrow. The capture did not press a row. This variation has no views, no sort and no dialog of a record. The 3 variations above change only the toolbar of the states without the prefix `with-sets-`.

#### States

- `with-sets-catalog`: a large heading and one line about the catalog. Then a rule and the part "Sets" with a lighter "View all sets" link at the right that opens the page with all the sets and 6 cards in 3 columns. Each card has a pale picture with the icon of the set at the top and the marks of 3 of its items at the bottom, then the name of the set, one line about what it holds, and a "View set" link. The link covers the whole card, so a click on the picture, on a logo or on the name opens the set page. Then the part "Browse all items". Its first line has a lighter "Add filters" button with a filter icon, a thin rule and the words "No filters applied" at the left, and a search field with a search icon at its end at the right. Its second line has a small field for the items on a page at the left and the range of the rows at the right. The table has the mark and the name of the item with one fact below the name, the category as a pale badge, and an arrow. The name opens the page of the item. The fact is the one thing that a person compares, such as the value of an offer, a size or a length. Some names have a small star after them. Below the table is the pager of `data/table-pager`: the count of the items in bold, such as "48 items", and 4 quiet buttons: First page, Previous page, Next page and Last page. On the first page, First page and Previous page are off. A pager button changes the page and the range above the table. The sample keeps the same 10 rows. Opens on: the link of the product.
- `with-sets-filter-open`: a menu below "Add filters" lists the categories. Drawn by the agent, because the capture did not press the button. Opens on: "Add filters".
- `with-sets-filtered`: a chip with the category and a close mark is in the place of "No filters applied", and the table has only the items of that category. The range and the count of the pager change. When all the matches fit on one page, the pager shows the count only and no buttons. Drawn by the agent, because the capture did not use the filter. Opens on: a category of the menu.
- `with-sets-no-results`: one line in the place of the table says that no item matches, with a link that clears the search and the filter. The pager is gone. Drawn by the agent, because the source pictures show no such state. Opens on: a search that matches nothing.
- `with-sets-set-page`: the page of one set. A back link "Catalog" is at the top. The head has the icon of the set, its name as the title, and its line. Then a rule and the part "Items" with the count of the items at the right, and a table with the same rows as the catalog: the mark, the name, the fact, the category and an arrow. The name opens the page of the item, and the back link of the item returns to the set page. Then a rule and the part "More sets" with 3 other sets as cards. The page has no filter, no search and no pager, because a set holds a few items. Drawn by the agent, because the capture did not open a set. Opens on: "View set" on a card.
- `with-sets-all-sets`: the page with all the sets. A back link "Catalog" is at the top. The head has the title "All sets" and one line. Then a rule and the part "Sets" with the count of the sets at the right and one card for each set, in 3 columns. A card is the same as on the catalog page, and it opens the page of its set. The back link of that set page says "All sets". Drawn by the agent, because the capture did not press the button. Opens on: "View all sets", on the catalog page or on the page of an item.
- `with-sets-item-page`: the page of one item, as the source draws the page of one offer. A back link is at the top; it says "Catalog", or the name of the set when the person came from a set page. The head has the mark of the item, its name as the title with a "New" badge when the item is new, its fact, and its category as a pale badge. Then a rule and the part "Details" in one column, with 5 parts that each have a heading: "How to redeem" with 3 numbered steps and the "Add" button, "About" the item with a short text, "What do you get with this item?" with a list, "Rules" with a list of the conditions, and "Disclosures" with one small line and a link to the terms. Then a rule and the part "Explore all sets" with a "View all sets" link and 3 cards of sets. The source has no picture and no side column on this page. Opens on: the name of an item in the catalog table, or in the table of a set page.

#### Transitions

- `with-sets-catalog` to `with-sets-filter-open`, and back. Trigger: a click on "Add filters", a click outside, or Escape. Moves: the menu shows and goes at once. 0 ms, none. estimated.
- `with-sets-filter-open` to `with-sets-filtered`, and `with-sets-filtered` to `with-sets-catalog`. Trigger: a category of the menu, or the close mark of the chip. Moves: the rows change at once. 0 ms, none. estimated. The capture did not use the filter.
- `with-sets-catalog` to `with-sets-set-page`, and back. Trigger: "View set" on a card, and the back link "Catalog". Moves: the page content. 0 ms, none. estimated. The page of the set starts at its top, and the focus goes to the name of the set.
- `with-sets-set-page` to `with-sets-set-page` of another set. Trigger: "View set" on a card of "More sets". Moves: the head, the items and the 3 cards change at once. 0 ms, none. estimated.
- `with-sets-catalog` or `with-sets-item-page` to `with-sets-all-sets`, and back. Trigger: "View all sets", and the back link "Catalog". Moves: the page content. 0 ms, none. estimated. The page starts at its top, and the focus goes to its title.
- `with-sets-all-sets` to `with-sets-set-page`, and back. Trigger: a card, and the back link "All sets". Moves: the page content. 0 ms, none. estimated.
- `with-sets-catalog` to `with-sets-catalog` on another page. Trigger: a button of the pager. Moves: the range and the buttons change at once. 0 ms, none. estimated. The same rows stay in the sample.
- `with-sets-catalog` or `with-sets-set-page` to `with-sets-item-page`, and back. Trigger: the name of an item, and the back link. Moves: the page content. 0 ms, none. estimated. The page of the item starts at its top, and the focus goes to the name of the item.

#### Hard Cases

- Hundreds of items: the source has pages of 50 rows. The sketch has pages of 10 rows. The range, such as "1 to 10 of 48", is above the table. The pager below it shows the total, such as "48 items".
- A new item: a small star after the name says that the item is new. The source has 2 kinds of small marks, and the capture does not say what each mark means. The sketch draws one kind.
- Long fact: the line below the name stays one line, such as "20% off until 30 June". The conditions are on the page of the item.
- A person who is not signed in: the catalog is public. The page of an item asks for the sign-in before the person takes the item.
- Narrow screen: the cards of the sets are one column, and the category goes below the value of its row.
- A set with many items: the page of a set gets the pager of the catalog table from 11 items. The sample sets have 3 to 5 items.
- An item in 2 sets: each set page shows the item with the same row. The row opens the same page of the item.
- A set with no items: the catalog hides the set. Its page is not reachable.

#### Notes

- The one fact of an item is directly below its name. A person scans the facts, and does not open 10 rows to compare.
- The sets come before the full table. A new person takes a set for their need and does not need to know each item. A set is a choice of the product, such as the first items, the most opened items or the new items.
- The filter and the search are in the same line as the range. The person sees at once how many items stay.
- Each control works in place in each state: the menu of the filter, the chip, the search, and the link that clears them. Each "View set" link opens the page of its own set.
- The owner asked for the page of a set. The page has the same row as the catalog table, so a person learns one row and reads it in 2 places. "More sets" at the end lets a person compare sets with no step back to the catalog.
- The owner asked for the page of an item, and found the first drawing too thin in round `rev_f0aa489babfa`. The name of each item opens it, and the back link returns to the catalog or to the set page that the person came from. The page now has the parts of the page of one offer of the source. They are the steps, the text, what the item gives, the rules and the disclosures. The words are general sample words. The source page has the same parts and no picture.
- The owner asked that the logos of a set open its page, and that "View all sets" open a page. The link "View set" covers the card, so one link serves the picture, the logos and the name, and a keyboard user has one stop for each card. The page with all the sets is a list of the same cards.
- The owner asked for the pager of `data/table-pager` at the foot of the table, in place of the page field of the source.
- What moves: a filter or a search changes the rows, so the pager below the table goes up. The chip takes the place of the words "No filters applied", and no other part of that line moves.
- Local components: `sketch-button soft` is the lighter button of "View all sets" and of "Add filters". `sketch-badge soft` is the pale badge of a category. `sketch-input-group` with a `sketch-addon` is the search field with its icon. The glyph `star-four` is the mark of a new item and the icon of the set of new items.
- The source is a catalog of partner offers, with sets for kinds of business. The sketch has general words, general sets and sample items of many kinds, so the pattern fits each catalog. The layout and the controls are those of the source.
- Parts of the source that the sketch leaves out: the thin lines in the picture of a set, the names and the marks of the partners, the navigation of the public site, the block that sells the source's own product, and its foot.

## Notes

- Keep one set of records behind all views. A view changes only the layout, the filter and the sort.
- The owner removed the layout of the source, which had one button with the name of the current view, then Filter and Sort. The 3 layouts that stay show the choice of views more plainly. `view-tabs` is the first layout, and the text of the states describes it.
- Show the kind of the current view and its name in the toolbar. The person must see which view is open before they change it.
- Keep the filter and the sort with each view. Mark the Filter button when a filter is set, because a filter hides records.
- Show the count of records in each view, and the count of each column in the board.
- Open a record over the list, as the source does. The person keeps their place in the list, and Previous and Next go through the records in the order of the view.
- The source shows a loading placeholder in the toolbar for a view change and no motion for a menu, the filter, the sort or the dialog. Keep this difference when the look changes.
- The source has a search button at the right of the toolbar, and buttons to group records and to hide fields. The sketch leaves them out.
- The sketch draws its own marks for the card, table and board views and for Sort. The sketch kit has no icon for them.
- Local component: `sketch-count` is the count of a column on a pale ground. So the count does not read as a part of the name. `data/kanban` has the same count.
- For no match, a product needs a message and one action that removes the filter. The source gives neither, and the sketch copies the source.
