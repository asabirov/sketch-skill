# 215: Width and spacing of a short data table

1. **Why is this necessary?** The 1560 px table exceeds its box at 1280 px. Chart periods and table columns do not align.
2. **How often?** All 22 table states have this rule, among 26 states. One report during 19–23 December 2026. Runtime counts are unknown.
3. **Is there a simpler option?** Yes. One scroll box and one width align both without scroll synchronization code.

Issue: [#215](https://github.com/asabirov/sketch-skill/issues/215). Version 3. [cto] gpt-6-astra. Design only.

## Proposed result

The owner chose a table that fills its box and a 2 px header gap.

In `templates/analytics/metric-detail/sketch.html`:

1. **Icon actions.** Use kit `sketch-icon-button` controls for Export, Copy link, and Open in report tool. Use icons `download`, `link`, and `external`. Keep each name in `aria-label` and a kit tooltip.
2. **Vertical space.** Delete “Updated 12 Dec, 09:00” from all 25 headers.
3. **Separation.** Remove the proposed `sketch-ground` fill. Use a 1 px `--sketch-muted` line above the table, 24 px below the chart date labels. Keep the sticky first column on `--sketch-page`.
4. **Alignment.** Remove the repeated legend. Keep its series keys in the table rows. Move the chart and dates into `data-scroll`. Remove the early closing `chart-wrap` tag in `grouped` and `grouped-plan`.
5. **Width.** Remove `min-width: 1560px`. Use `table-layout: fixed` and `10px 12px` cell padding. One width fills the box for both elements. The first column measures 140 px. Twelve period columns measure at least 62 px.

In `patterns/analytics/chart-data-table/sketch.html` and `pattern.md`, specify a 2 px gap before the year in headers and chart dates.

**Options, not applied:** reduce desktop page padding from 32 px to 24 px. Or reduce section gaps from 28 px to 24 px. The owner decides separately.

**Redesign:** shared kit rules could replace both sets of column rules. Keep this local until both need identical behavior.

## Acceptance criteria

1. All 22 table states show row keys, no separate legend, no gray table fill, and the separation line.
2. At 1280 px, all 12 columns show without sideways scrolling.
3. At 390 px, columns measure 62 px. The chart and table scroll together, the first column stays, and the page does not scroll sideways.
4. At both widths, each chart period center is within 1 px of its column center, including after scrolling.
5. All 25 headers have three named icon actions and no Updated line. Tooltips show on hover and keyboard focus.
6. Export opens its menu below its icon. Copy link and Open in report tool retain their sketch responses.
7. Pattern headers and chart dates have a 2 px year gap.
8. Implementation passes `python3 -m pytest tests -q` with Playwright available.

## Evidence and limits

Playwright 1.65.0 Chrome headless shell, 2× pixels, year gap 3×. Before: `c9b47f9`. After: temporary trials. Sketch files remain unchanged.
All 26 states checked at both widths. Maximum alignment error: 0.102 px. Filters move up 49 px.

| View | Picture |
| --- | --- |
| Before, 1280 px | ![Before at 1280 px](215-before-1280.png) |
| After, 1280 px | ![After at 1280 px](215-after-1280.png) |
| Before, 390 px | ![Before at 390 px](215-before-390.png) |
| After, 390 px | ![After at 390 px](215-after-390.png) |
| Note 1, hover | ![Icon actions](215-note1-icons.png) |
| Note 2 | ![Timestamp removed](215-note2-space.png) |
| Note 3 | ![Table separation](215-note3-line.png) |
| Year gap | ![2 px gap](215-head-gap-2px.png) |

At 390 px, the value axis scrolls away. App Card padding and the second date range remain outside scope. Existing comparison controls remain below 44 px.

Back-end lesson: keep one source for each shared value.
