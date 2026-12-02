# Deals catalog

Captured: 2026-12-01, recorded by an agent
Best for: a product with a large catalog of offers or items, such as partner offers, courses, templates or goods. A person looks for one item by name or by category, or takes a ready set of items for a common need.
Row opens: on the record's own page. Each row of the source ends with an arrow. The capture did not press a row.
Related: `data/table-pager` is the foot of a long table with a pager. The foot of this table follows the source with a page field, the count of the pages, one arrow, and the range of the rows. `analytics/report-controls` is a bar of filters for a report. `settings/add-ons` is a catalog of add-ons that a person adds to their account. Each row of this catalog is an item with one fact, and the person takes it on its own page. `data/catalog` is one set of records that a person scans by picture and compares by field. `data/ranked-groups` lists records in ranked groups.

## States

- `catalog`: a large heading and one line about the catalog. Then a rule and the part "Sets" with a lighter "View all sets" button at the right and 6 cards in 3 columns. Each card has a pale picture with the icon of the set at the top and the marks of 3 of its items at the bottom, then the name of the set, one line about what it holds, and a "View set" link. Then the part "Browse all items". Its first line has a lighter "Add filters" button with a filter icon, a thin rule and the words "No filters applied" at the left, and a search field with a search icon at its end at the right. Its second line has a small field for the items on a page at the left and the range of the rows at the right. The table has the mark and the name of the item with one fact below the name, the category as a pale badge, and an arrow. The fact is the one thing that a person compares, such as the value of an offer, a size or a length. Some names have a small star after them. Below the table, the word "Page", a small field with the page, the count of the pages and one arrow are at the left, and the range is at the right. Opens on: the link of the product.
- `filter-open`: a menu below "Add filters" lists the categories. Drawn by the agent, because the capture did not press the button. Opens on: "Add filters".
- `filtered`: a chip with the category and a close mark is in the place of "No filters applied", and the table has only the items of that category. The range and the pager change. Drawn by the agent, because the capture did not use the filter. Opens on: a category of the menu.
- `no-results`: one line in the place of the table says that no item matches, with a link that clears the search and the filter. Drawn by the agent, because the source pictures show no such state. Opens on: a search that matches nothing.

## Transitions

- `catalog` to `filter-open`, and back. Trigger: a click on "Add filters", a click outside, or Escape. Moves: the menu shows and goes at once. 0 ms, none. estimated.
- `filter-open` to `filtered`, and `filtered` to `catalog`. Trigger: a category of the menu, or the close mark of the chip. Moves: the rows change at once. 0 ms, none. estimated. The capture did not use the filter.

## Hard cases

- Hundreds of items: the source has pages of 50 rows. The sketch has pages of 10 rows. The range, such as "1 to 10 of 48", is above the table and below it.
- A new item: a small star after the name says that the item is new. The source has 2 kinds of small marks, and the capture does not say what each mark means. The sketch draws one kind.
- Long fact: the line below the name stays one line, such as "20% off until 30 June". The conditions are on the page of the item.
- A person who is not signed in: the catalog is public. The page of an item asks for the sign-in before the person takes the item.
- Narrow screen: the cards of the sets are one column, and the category goes below the value of its row.

## Notes

- The one fact of an item is directly below its name. A person scans the facts, and does not open 10 rows to compare.
- The sets come before the full table. A new person takes a set for their need and does not need to know each item. A set is a choice of the product, such as the first items, the most opened items or the new items.
- The filter and the search are in the same line as the range. The person sees at once how many items stay.
- Each control works in place in each state: the menu of the filter, the chip, the search, and the link that clears them.
- What moves: a filter or a search changes the rows, so the pager below the table goes up. The chip takes the place of the words "No filters applied", and no other part of that line moves.
- Local components: `sketch-button soft` is the lighter button of "View all sets" and of "Add filters". `sketch-badge soft` is the pale badge of a category. `sketch-input-group` with a `sketch-addon` is the search field with its icon. The glyph `star-four` is the mark of a new item and the icon of the set of new items.
- The source is a catalog of partner offers, with sets for kinds of business. The sketch has general words, general sets and sample items of many kinds, so the pattern fits each catalog. The layout and the controls are those of the source.
- Parts of the source that the sketch leaves out: the thin lines in the picture of a set, the names and the marks of the partners, the navigation of the public site, the block that sells the source's own product, and its foot.
