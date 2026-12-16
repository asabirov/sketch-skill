# Table view menus

Captured: 2026-12-01, recorded by an agent
Best for: a table of payments that a person reads in a few fixed ways, such as by month for the books or by recipient for a review.
Row opens: no rows.
Patterns: none
Related: `data/filter-bar` has the filter buttons of the same bar, and it sets the filters that a view saves. `data/table-cell-edit` is the table that these menus change. `data/catalog` has the views with Filter and Sort for a set of records. `data/sort-heads` sorts by a click on a column head. `data/catalog` is a panel for the display of a set of records.

## States

- `bar`: a Saved views button with a bookmark glyph and a chevron at the left end. After a short line, the filter buttons of `data/filter-bar` follow. At the right end: 3 icon buttons, Group, Sort and Display settings, and a quiet Export all button with a download glyph. Opens on: the address of the page.
- `views-open`: a menu with each saved view and, as its last row, Create view with a plus. Opens on: a click on Saved views.
- `sort-open`: a popover with one label, Sort by, and 2 selects side by side: the field to sort by, and the direction in words, such as New to old. A product notice hides a part of this popover in the source picture, so the hidden part is drawn. Opens on: a click on the Sort button.
- `group-open`: a popover with one select for the field that groups the rows. In the source picture the list of the select is open. It ends with the merchant type, the category, the ledger code and the direction. A product notice hides the label and the first rows of the list, so these are drawn: the label Group by, and the rows None, Month, Recipient and Method. Opens on: a click on the Group button.
- `grouped`: the rows sit below one head for each group. Each head has the name, the count and the sum. The source shows no grouped table, so this state is drawn. Opens on: a choice in the group select.

## Transitions

- `bar` to `views-open`. Trigger: a click on Saved views. Moves: the chevron of the button turns 180° (transform). 200 ms, cubic-bezier(0.35, 0, 0.25, 1). measured. The menu shows at once. measured.
- `bar` to `group-open`. Trigger: a click on the Group button. Moves: the list hides its scroll bar while it opens (animation tv_hide_scroll). 150 ms, ease. measured.
- `bar` to `sort-open`. Trigger: a click on the Sort button. Moves: nothing. The popover shows at once. measured.
- `group-open` to `grouped`. Trigger: a choice. Moves: nothing. The table changes at once. estimated.

## Hard cases

- No saved view yet: the menu shows only Create view.
- A changed view: the source does not show it. A product can mark the button and offer Save in the menu.
- The direction of a sort: the select names it in the words of the field, such as New to old for a date and High to low for an amount.
- A group with one row: the head still shows, so the sums stay complete.
- Narrow screen: at 390 px the filter buttons and the right end of the bar wrap below Saved views.

## Notes

- Group, Sort and Display settings are icon buttons with a name for screen readers, because a person uses them less often than the filters. Each has its own glyph: a table with a head for Group, 2 arrows for Sort, and sliders for Display settings.
- The sort direction is a word and not an arrow. A word needs no legend.
- Export all exports the rows that the filters and the view show. Its place is next to the controls that change those rows. It is a quiet button, so it has less weight than Saved views.
- The capture did not open Display settings. The button shows only a message in the sketch.
- The table in the sketch is a short stand-in for `data/table-cell-edit`, so that Sort and Group show a result.
- The selects are the select of the sketch kit. The kit draws the list of a select.
- New component in this sketch: `sketch-button quiet`. New glyphs: `bookmark`, `group` and `sort`.
