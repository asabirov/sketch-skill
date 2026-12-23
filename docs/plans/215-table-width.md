# 215: Width and spacing of a short data table

Issue: [#215](https://github.com/asabirov/sketch-skill/issues/215). Author: [cto] claude-opus-5-5. Version 2. Not built.

## Three answers

1. **Why is this necessary?** At 1280 px, the `metric-detail` table is 1560 px wide in a 1200 px box. 3 of 12 columns are hidden, and no period is above its column.
2. **How often?** In each render. 22 of 26 template states have the table. 1 report in the 4 days since #210 merged.
3. **Is there a simpler option?** Yes. One scroll box for the chart and the table aligns them with CSS only.

## Root cause

A template value. The template names `chart-data-table`, but does not use its column rule. Its own `.data-table` has `min-width: 1560px` and `padding: 16px`.

## Proposals

File: `templates/analytics/metric-detail/sketch.html`, except proposal 5.

1. **No legend.** Delete the `sketch-key` list in the 22 states.
2. **Separation.** Put 32 px of space above the table. The table and its fixed first column get the kit `sketch-ground` fill.
3. **Period above column.** Move the chart and the date labels into the `data-scroll` box, above the table. One width `--w` sets both. The chart starts after the `--name: 140px` first column. With `table-layout: fixed`, the 12 columns are equal, at least `--min: 62px`. In `grouped` and `grouped-plan`, `chart-wrap` closes too early now. Remove that `</div>`.
4. **Width.** Delete `min-width: 1560px`. Cell padding: kit `10px 12px`.
   - A (recommended): `--w` is the larger of the box and the columns at their minimum. At 1280 px: 1201 px, 88 px columns.
   - B: `--w` is the columns at their minimum. At 1280 px: 884 px, 62 px columns, empty room at the right.
5. **Header gap.** File: `patterns/analytics/chart-data-table/sketch.html` after line 83, and `pattern.md`. The year line gets a top margin, in the header and the date axis. It has none now.
   - A (recommended): 2 px, header 50 px high.
   - B: 4 px, header 52 px high.

Limit: at 390 px, the value axis scrolls away with the chart. Out of scope: the apli.tech Card padding and second date range.

## Redesign compared

About 8 kit `.sketch-data` rules could replace the template table rules and about 9 pattern rules. Only 1 of 39 templates draws a visible chart table, so wait.

## Acceptance criteria

In each of the 22 template states with a table:

1. No legend shows.
2. The table has a fill, with 32 px of space above it.
3. At 1280 px and 390 px, each chart period centre is within 1 px of its column centre.
4. At 1280 px, all 12 columns show with no sideways scroll.
5. At 390 px, each column is 62 px. The chart and the table scroll together, the first column stays, and the page does not scroll.

6. In each pattern state, the year line starts 2 px below the date line, in the header and in the date axis.
7. `python3 -m pytest tests -q` passes, with Playwright installed for the browser tests.

## Evidence

Playwright 1.63.0 headless shell, `metric` state. "Before" is commit `1b51ae7`. Others: reverted trials on it. In the trial, criteria 1, 3 and 4 passed in all 22 states.

| Case | Picture |
| --- | --- |
| Before, 1280 px | ![Before at 1280 px](215-before-1280.png) |
| After 1-4A, 1280 px | ![After at 1280 px](215-after-1280.png) |
| Before, 390 px | ![Before at 390 px](215-before-390.png) |
| After 1-4A, 390 px | ![After at 390 px](215-after-390.png) |
| Width A, 1280 px | ![Width option A](215-width-a-1280.png) |
| Width B, 1280 px | ![Width option B](215-width-b-1280.png) |
| Header gap 2 px, zoom 3 | ![Header gap 2 px](215-head-gap-2px.png) |
| Header gap 4 px, zoom 3 | ![Header gap 4 px](215-head-gap-4px.png) |
