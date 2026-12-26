# Table pager

Captured: 2026-11-26, recorded by an agent
Best for: a money product where a person reads a long list of records, such as transactions or an audit log, pages forward and back, and must know how many records the list has and where it ends.
Platforms: all
Row opens: in a pane. This is the designer's choice. The sketch draws no pane, because this pattern is only the pager. The rows are not links.
Patterns: none
Related: `data/leaderboard#sort-heads` draws the head of a table. This pattern draws its foot. `analytics/breakdown-table` is a short report table that needs no pager.

The pager shows the total and 4 quiet buttons under the table: First page, Previous page, Next page and Last page. First page and Last page have a double chevron. Each page has its own address. The sketch draws only the pager, below a short table.

## States

- `first-page`: the title "Transactions" and the first rows of page 1, newest first. The pager shows "1,176 transactions", with the total in bold. First page and Previous page are disabled. Next page and Last page are enabled. Opens on: page load, First page from each page, or Previous page from page 2.
- `middle-page`: the first rows of page 2. The pager shows "1,176 transactions". The 4 buttons are enabled. Opens on: Next page from page 1, or Previous page from page 3. This state holds pages 2 to 11.
- `last-page`: the first rows of page 12. This page holds the last 76 records. The pager shows "1,176 transactions". First page and Previous page are enabled. Next page and Last page are disabled. Opens on: Last page from each page, or Next page from page 11.
- `one-page`: the first rows of a list of 38 records. The pager shows "38 transactions" and no buttons. Opens on: a list with 1 to 100 records.
- `empty`: the title, a rule, "No transactions yet", and a muted hint. No rows or pager show. Opens on: a list with no records.
- `loading-next`: the title and table head stay. 5 skeleton rows pulse. The pager keeps "1,176 transactions", and the 4 buttons are disabled. Opens on: each page button. The new rows replace the skeleton rows after loading.

## Transitions

- Any page change: click First page, Previous page, Next page or Last page. The rows change to skeleton rows at once.
- Scroll: if the top of the table is above the view, the page scrolls to the top of the table at once. If the person sees the top of the table, the page does not scroll. So the screen does not jump.
- Loading: the skeleton bars pulse their opacity in 1000 ms, ease. With reduced motion, the bars stay still. The sketch waits 600 ms before it shows the new rows.
- Loading ends: the new rows replace the skeleton rows at once. The button colour and hover fill change in 100 ms, cubic-bezier(0.4, 0, 0.2, 1).
- A page to `last-page`: Next page and Last page become disabled.
- A page to `first-page`: First page and Previous page become disabled. The 4 buttons keep their places.

The values above are sketch values. [sketch.html](sketch.html) defines them in `skeleton_pulse`, the pager button transition, `load_ms` and `scroll_to_table`.

## Hard cases

- Phone: the count and buttons share one row. The buttons stay at the right edge, with 44 px touch targets. Each record shows the date above the payee, with the amount on the right. The account has its own muted line below the payee. Long payees wrap without moving the amount. The `max-width: 599px` block in [sketch.html](sketch.html) defines these rules.
- Total: the count stays the same on each page, including loading. The 4 buttons keep their places without extra space before them.
- Slow network: the skeleton rows stay until the new rows arrive. The 4 buttons are disabled during loading, so a second click cannot skip a page.
- Keyboard: focus stays on the pressed button if it remains enabled. On the last page, focus moves to Previous page. On page 1, focus moves to Next page. This is also true after Last page and First page. The `go` and `focus_button` functions in [sketch.html](sketch.html) set this behaviour.
- Shared page: the address keeps the state id and page number. A reload opens the same page. The `address_of` and `page_from_address` functions in [sketch.html](sketch.html) set this behaviour.
- Error in a load: the sketch has no error state.

## Notes

- Keep the total in bold and the chevrons without frames. The order is First page, Previous page, Next page, Last page.
- The owner asked for the First page and Last page buttons and for no scroll when the top of the table is in view. The double chevron is a glyph of this sketch, because the kit has no such icon.
- The pager is under the table on the left. It is not sticky.
- The pattern has no page size control, visible page number, or jump field.
- A page holds at most 100 records. The sketch draws the first 5 rows of each page and no top bar, because this pattern is only the pager. Below 600 px, [sketch.css](../../../assets/sketch.css) hides the table head.
- The payees, accounts, dates, and amounts are sample content.
