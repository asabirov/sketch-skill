# 215: Width and spacing of a short data table

Issue: [#215](https://github.com/asabirov/sketch-skill/issues/215). Author: [cto] claude-opus-5-5. Version 3, with the owner's notes. Not built.

## Three answers

1. **Why is this necessary?** At 1280 px, the `metric-detail` table is 1560 px wide in a 1200 px box. 3 of 12 columns are hidden.
2. **How often?** In each render. 22 of 26 template states have the table. 1 report in the 4 days since #210 merged.
3. **Is there a simpler option?** Yes. One scroll box for the chart and the table aligns them with CSS only.

## Root cause

The template names `chart-data-table`, but its own `.data-table` has `min-width: 1560px` and `padding: 16px`. The owner chose width A and a 2 px header gap.

## Proposals

File: `templates/analytics/metric-detail/sketch.html`, except proposal 5.

1. **No legend.** Delete the `sketch-key` list in the 22 states.
2. **Separation line.** The table has no fill. A 1 px `--sketch-muted` line is at its top, 24 px below the date labels.
3. **Period above column.** Move the chart into the `data-scroll` box, above the table. One width `--w` sets both, and the chart starts after the `--name: 140px` first column. With `table-layout: fixed`, the 12 columns are equal. Remove the early `chart-wrap` `</div>` in `grouped` and `grouped-plan`.
4. **Width.** Delete `min-width: 1560px`. Cell padding: kit `10px 12px`. `--w` is the larger of the box and 12 columns of `--min: 62px`.
5. **Header gap.** File: `patterns/analytics/chart-data-table/sketch.html` after line 83, and `pattern.md`. The year line gets a 2 px top margin, in the header and the date axis.
6. **Icon actions.** Export, Copy link and Open in report tool become kit `sketch-icon-button`s with the kit icons `download`, `link` and `external`. Each keeps its name as `aria-label` and in a kit `sketch-tooltip`. The Export menu opens under its icon.
7. **Less space above the value.** Delete the "Updated 12 Dec, 09:00" line in the 25 states. The time moves to the end of the info message.

Limit: at 390 px, the value axis scrolls away with the chart. Out of scope: the apli.tech Card padding and second date range.

Redesign compared: kit `.sketch-data` rules could replace the table rules of the template and the pattern. Only 1 of 39 templates draws a visible chart table, so wait.

## Acceptance criteria

In each of the 22 template states with a table:

1. No legend shows.
2. The table has no fill and a 1 px line at its top.
3. At 1280 px and 390 px, each chart period centre is within 1 px of its column centre.
4. At 1280 px, all 12 columns show with no sideways scroll.
5. At 390 px, each column is 62 px. The chart and the table scroll together, and the first column stays.

In each template state with a header:

6. The 3 actions are icons, each with its name as accessible name and tooltip.
7. No "Updated" line shows.
8. The filter chips start 49 px higher at 1280 px, and 109 px higher at 390 px.

9. In each pattern state, the year line starts 2 px below the date line.
10. `python3 -m pytest tests -q` passes, with Playwright installed for the browser tests.

## Evidence

Playwright 1.63.0 headless shell, `metric` state, zoom 2. "Before" is commit `c9b47f9`. Others: reverted trials on it. In the trial, criteria 1-8 passed in all 26 states at both widths.

| Case | Picture |
| --- | --- |
| Before, 1280 px | ![Before at 1280 px](215-before-1280.png) |
| After, 1280 px | ![After at 1280 px](215-after-1280.png) |
| Before, 390 px | ![Before at 390 px](215-before-390.png) |
| After, 390 px | ![After at 390 px](215-after-390.png) |
| Note 1, Export on hover | ![Icon actions](215-note1-icons.png) |
| Note 2 | ![Top of the page](215-note2-space.png) |
| Note 3 | ![Separation line](215-note3-line.png) |
| Header gap 2 px, zoom 3 | ![Header gap 2 px](215-head-gap-2px.png) |
