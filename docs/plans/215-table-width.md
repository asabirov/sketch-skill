# 215: Width and spacing of a short data table

1. **Why is this necessary?** The 1560 px table exceeds its box at 1280 px. Chart periods and table columns do not align.
2. **How often?** 22 of 26 states use this table. One report during 19–23 December 2026. Runtime counts are unknown.
3. **Is there a simpler option?** Yes. One scroll box and one width align both without scroll synchronization code.

Issue: [#215](https://github.com/asabirov/sketch-skill/issues/215). Version 4. [cto] gpt-6-astra. Design only.

## Proposed result

In `templates/analytics/metric-detail/sketch.html`:

1. **Toolbar.** Remove Copy link and Open in report tool. Move Export from the title row to the filter toolbar's right end. Use the kit `download` icon in a 44 px `sketch-icon-button`. Keep “Export” as its accessible name and tooltip. At 390 px, it aligns with the final toolbar row.
2. **Space.** Delete “Updated 12 Dec, 09:00” from all 25 headers.
3. **Separation.** Use no `sketch-ground` fill. Put a 1 px `--sketch-muted` line above the table, 24 px below the chart date labels. Keep the sticky first column on `--sketch-page`.
4. **Alignment.** Remove the separate legend, retaining row keys. Move the chart and dates into `data-scroll`. Remove the early closing `chart-wrap` tag in `grouped` and `grouped-plan`.
5. **Width.** Replace `min-width: 1560px` with a shared width that fills the box. Use `table-layout: fixed` and `10px 12px` cell padding. Keep a 140 px first column and twelve period columns of at least 62 px.

In `patterns/analytics/chart-data-table/sketch.html` and `pattern.md`, specify the approved 2 px year gap in headers and chart dates.

**Redesign:** shared kit rules could replace both sets of column rules. Keep this local until both need identical behavior.

## Spacing options

The main design keeps A. B and C are separate options awaiting the owner's choice.

- **A:** no further cuts. Desktop padding remains 32 px and section gaps remain 28 px.
- **B:** padding becomes 24 px. The chart moves up 8 px.
- **C:** section gaps become 24 px. The chart moves up 12 px.

## Acceptance criteria

1. All 25 toolbars have one Export action at their right end, aligned with the final controls. The title row has no export actions.
2. Copy link, Open in report tool, and the Updated line are absent.
3. Export keeps its accessible name, hover tooltip, keyboard focus tooltip, and menu below the icon.
4. All 22 table states have row keys, no separate legend, no gray fill, and the separation line.
5. At 1280 px, all 12 columns show without sideways scrolling.
6. At 390 px, 62 px columns scroll with the chart. The first column stays, and the page does not scroll sideways.
7. At both widths, each chart period center stays within 1 px of its column center, including after scrolling.
8. Pattern headers and chart dates have a 2 px year gap.
9. Implementation passes `python3 -m pytest tests -q` with Playwright available.

## Evidence and limits

Playwright 1.65.0 Chrome headless shell, 2× pixels. Before: version 3 at `cffd6d9`. After: temporary version 4 trials.
All 26 states checked at both widths. Maximum alignment error: 0.102 px. Sketch files remain unchanged.

- Before, 1280 px: ![Before](215-before-1280.png)
- After, 1280 px: ![After](215-after-1280.png)
- Before, 390 px: ![Before](215-before-390.png)
- After, 390 px: ![After](215-after-390.png)
- A: ![Current spacing](215-space-a-1280.png)
- B: ![Smaller padding](215-space-b-1280.png)
- C: ![Smaller gaps](215-space-c-1280.png)
- Year gap, retained, 3×: ![2 px gap](215-head-gap-2px.png)

At 390 px, the value axis scrolls away. App Card padding and the second date range remain outside scope. Existing comparison controls remain below 44 px.

Back-end lesson: keep one source for each shared value.
