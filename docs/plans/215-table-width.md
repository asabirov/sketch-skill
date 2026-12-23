# 215: Table width and app spacing

1. **Why is this necessary?** The 1560 px table exceeds its box at 1280 px. The owner needs an app example and spacing comparison.
2. **How often?** 22 of 26 template states contain the table. One report during 19–23 December 2026. Runtime counts are unknown.
3. **Is there a simpler option?** Yes. Share one chart/table width and use the kit's existing page spacing.

Issue: [#215](https://github.com/asabirov/sketch-skill/issues/215). Version 5. [cto] gpt-6-astra. Prototype only.

## Recommendation: system spacing

Use 32 px page padding from 600 px. Below 600 px, use 24 px vertical and 16 px horizontal padding. Keep 24 px section gaps.
Use `sketch-stack`'s 16 px gap for smaller groups, not as the page gap.
One container owns page padding.

The prototype starts with **System** selected.
**Current** shows version 4 spacing inside the same shell.
This spacing change awaits approval.

## Checked sources

| Source | Value | Meaning |
| --- | --- | --- |
| [Kit, line 11](../../assets/sketch.css#L11) | `--sketch-space: 8px` | Base spacing unit |
| [Kit, line 111](../../assets/sketch.css#L111) | `sketch-stack`: 16 px | Group gap |
| [Kit, line 286](../../assets/sketch.css#L286) | `sketch-main`: 24 px gap, 24/16 px padding | Phone page spacing |
| [Kit, line 531](../../assets/sketch.css#L531) | 32 px padding | Page spacing from 600 px |
| [Template, line 8](../../templates/analytics/metric-detail/sketch.html#L8) | 32 px padding, 28 px gap | Current desktop overrides |
| [Template, line 36](../../templates/analytics/metric-detail/sketch.html#L36) | 20 px padding, 24 px gap | Current phone overrides |

The template's 28 px gap and 20 px padding are off the 8 px grid.
Its 32 px and 24 px values are on that grid, but come from local declarations.
Smaller component gaps remain unchanged.

## Working example

Open [215-app-example.html](215-app-example.html) as a local file.
Its inline kit CSS and JavaScript need no server or network.
The kit shell has a top bar and desktop sidebar.
On phones, navigation follows the page and does not cover the table.

The spacing control changes both modes in place.
Export opens its menu and shows the template's sample export response.
It does not create a real report.
Navigation, filters, tooltips, and table scrolling remain clickable.

## Retained decisions

Keep only Export at the toolbar's right end.
Remove Copy link, Open in report tool, the Updated line, and the separate legend.
Keep row keys, the unfilled table, and its 1 px separation line.
Use a shared width, 140 px first column, period columns of at least 62 px, and 10/12 px cell padding.
Keep the approved 2 px year gap in the chart-data-table pattern.

## Acceptance and evidence

1. The standalone file stays below 1 MiB and works offline at 1280 px and 390 px.
2. Both spacing modes match the source values above and work with keyboard controls.
3. Export keeps its accessible name, hover/focus tooltip, and menu below the icon.
4. All 12 columns fit at 1280 px. At 390 px, chart and table scroll together while the first column stays.
5. Period centers stay within 1 px of column centers. The page never scrolls sideways.
6. Implementation passes `make check`.

Playwright headless-shell checks cover 26 states, both modes, and both widths.
The file is 295,260 bytes. Repository sketch files remain unchanged.

- System, 1280 px: ![System](215-after-1280.png)
- System, 390 px: ![System](215-after-390.png)
- Current, 1280 px: ![Current](215-current-1280.png)
- Current, 390 px: ![Current](215-current-390.png)
- Retained year gap: ![2 px](215-head-gap-2px.png)

The value axis scrolls away on phones. Existing comparison controls remain below 44 px. App Card padding and the second date range remain outside scope.

Back-end lesson: keep one source for each shared value.
