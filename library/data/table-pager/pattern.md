# Table pager

Captured: 2026-11-26, recorded by an agent
Best for: a money product where a person reads a long list of records, such as transactions or an audit log, pages forward and back, and must know how many records the list has and where it ends.
Row opens: in a pane. This is the designer's choice. The sketch draws no pane, because this pattern is only the pager. The rows are not links.
Related: `data/sort-heads` draws the head of a table. This pattern draws its foot. `analytics/breakdown-table` is a short report table that needs no pager.

The pager shows the total and two quiet chevron buttons under the table. Each page has its own address. The sketch draws only the pager, below a short table.

## States

- `first-page`: the title "Transactions" and the first rows of page 1, newest first. The pager shows "1,176 transactions", with the total in bold. Previous page is disabled. Next page is enabled. Opens on: page load, or Previous page from page 2.
- `middle-page`: the first rows of page 2. The pager shows "1,176 transactions". Previous page and Next page are enabled. Opens on: Next page from page 1, or Previous page from page 3. This state holds pages 2 to 11.
- `last-page`: the first rows of page 12. This page holds the last 76 records. The pager shows "1,176 transactions". Previous page is enabled. Next page is disabled. Opens on: Next page from page 11.
- `one-page`: the first rows of a list of 38 records. The pager shows "38 transactions" and no buttons. Opens on: a list with 1 to 100 records.
- `empty`: the title, a rule, "No transactions yet", and a muted hint. No rows or pager show. Opens on: a list with no records.
- `loading-next`: the title and table head stay. 5 skeleton rows pulse. The pager keeps "1,176 transactions", and both buttons are disabled. Opens on: either page button. The page scrolls to the top of the table. The new rows replace the skeleton rows after loading.

## Transitions

- Any page change: click Previous page or Next page. The rows change to skeleton rows at once. The page scrolls to the top of the table at once.
- Loading: the skeleton bars pulse their opacity in 1000 ms, ease. With reduced motion, the bars stay still. The sketch waits 600 ms before it shows the new rows.
- Loading ends: the new rows replace the skeleton rows at once. The button colour and hover fill change in 100 ms, cubic-bezier(0.4, 0, 0.2, 1).
- Page 11 to `last-page`: Next page becomes disabled.
- Page 2 to `first-page`: Previous page becomes disabled. Both buttons keep their places.

The values above are sketch values. [sketch.html](sketch.html) defines them in `skeleton_pulse`, the pager button transition, and `load_ms`.

## Hard cases

- Phone: the count and buttons share one row. The buttons stay at the right edge, with 44 px touch targets. Each record shows the date above the payee, with the amount on the right. The account has its own muted line below the payee. Long payees wrap without moving the amount. The `max-width: 599px` block in [sketch.html](sketch.html) defines these rules.
- Total: the count stays the same on each page, including loading. Both buttons keep their places without extra space before them.
- Slow network: the skeleton rows stay until the new rows arrive. Both buttons are disabled during loading, so a second click cannot skip a page.
- Keyboard: focus stays on the pressed button if it remains enabled. On the last page, focus moves to Previous page. On page 1, focus moves to Next page. The `go` and `focus_button` functions in [sketch.html](sketch.html) set this behaviour.
- Shared page: the address keeps the state id and page number. A reload opens the same page. The `address_of` and `page_from_address` functions in [sketch.html](sketch.html) set this behaviour.
- Error in a load: the sketch has no error state.

## Notes

- Keep the total in bold and the chevrons without frames.
- The pager is under the table on the left. It is not sticky.
- The pattern has no page size control, visible page number, Last page button, or jump field.
- A page holds at most 100 records. The sketch draws the first 5 rows of each page and no top bar, because this pattern is only the pager. Below 600 px, [sketch.css](../../../assets/sketch.css) hides the table head.
- The payees, accounts, dates, and amounts are sample content.
