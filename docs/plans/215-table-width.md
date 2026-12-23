# 215: Width and spacing of a short data table

Issue: [#215](https://github.com/asabirov/sketch-skill/issues/215). Author: [cto] claude-opus-5-5. Status: proposal, not built.

## Three answers

1. **Why is this necessary?** At 1280 px, the `metric-detail` table is 1560 px wide in a 1200 px box. 3 of 12 columns are hidden, and each 38 px value sits in a 104 px column.
2. **How often?** In each render. 22 of the 26 template states have this table. 1 report (#215) came in the 4 days after the template merged (#210, 2026-12-19).
3. **Is there a simpler option?** Yes. Proposal 1 changes 2 declarations. The kit redesign is not necessary now.

## Root cause

The width is a template value. `chart-data-table` already has the correct rule: a column is the larger of an equal share of the room and the width of the longest value. The template names that pattern, but it draws its own `.data-table` with `min-width: 1560px` and `padding: 16px`.

No other chart table has a fixed width or 16 px side padding.

## Proposals

1. **Template table width.** File: `templates/analytics/metric-detail/sketch.html:26-27`. Rule: delete `min-width: 1560px`, and change the cell padding to `10px 12px`, as the kit `.sketch-table td`. Why: an auto table with `nowrap` cells follows the pattern rule.
   - A (recommended): `width: 100%`. The table fills its box.
   - B: `width: max-content`. Empty room stays at the right.
2. **Explicit header gap.** File: `patterns/analytics/chart-data-table/sketch.html` after line 83, and `pattern.md`. Rule: `:is(.cdt_table th.cdt_cell, .cdt_chart .sketch-periods > li) > span + span { margin-top: 2px; }`. Why: the gap between the 2 lines is 0 px now.
   - A (recommended): 2 px. B: 4 px.
3. **Chart and table columns, separate decision.** The template breaks the pattern rule "each chart period is above its table column". At 1280 px, the first period is 170 px left of its column now, and 126 px after proposal 1. Decide if it gets its own issue.

The apli.tech Card padding and second date range are app choices, out of scope.

## Redesign compared

Move the chart table geometry into the kit `.sketch-data`. It removes 3 template rules and about 9 pattern rules, and adds about 8 kit rules. Only 1 of 39 templates draws a visible chart table, so wait for a second one.

## Acceptance criteria

1. At 1280 px, in each of the 22 states with a table, all 12 columns show with no sideways scroll.
2. At 820 px and 390 px, each data column is 62 px for a 38 px value. The table box scrolls sideways, and the page does not.
3. Each template cell has 12 px side padding.
4. At 390 px, the first column stays in place during the scroll.
5. In each pattern state, the year line starts 2 px below the date line, in the header and in the date axis.
6. `python3 -m pytest tests -q` passes, with Playwright installed for the browser tests.

## Evidence

Playwright 1.63.0 headless shell, `metric` state. "Before" is commit `ceaa887`. "After" is a reverted local trial of 1A and 2A on that commit.

| Measure | Before | After |
| --- | --- | --- |
| Table at 1280 px | 1560 px, scrolls | 1200 px, no scroll |
| Data column at 1280 px | 104 px | 78 px |
| Table at 390 px | 1560 px | 956 px |
| Header line gap | 0 px | 2 px |

| Before | After |
| --- | --- |
| ![Template before at 1280 px](215-template-before-1280.png) | ![Template after at 1280 px](215-template-after-1280.png) |
| ![Template before at 390 px](215-template-before-390.png) | ![Template after at 390 px](215-template-after-390.png) |
| ![Pattern header before](215-pattern-head-before.png) | ![Pattern header after](215-pattern-head-after.png) |
