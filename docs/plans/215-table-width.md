# 215: Table width and proximity

1. **Why is this necessary?** The owner finds the chart and table too close. Their boundary needs more space and less visual weight.
2. **How often?** This review covers 22 table states in one prototype on 23 December 2026. Runtime counts are unknown.
3. **Is there a simpler option?** Yes. Use space to separate the sections and remove the extra line.

Issue: [#215](https://github.com/asabirov/sketch-skill/issues/215). Version 6. [cto] gpt-6-astra. Prototype only.

## Recommendation

Use **48 px without a line** between the chart's date labels and the table.
This is twice the 24 px group gap and three times the 16 px internal gap.
Space separates the two main sections without another horizontal rule beside the chart baseline and table rows.
This is the prototype default and awaits approval.

## Spacing levels (Gestalt proximity)

- **Related items: 8 px.** Use for the title and info icon, and between the chart and its date labels.
- **Inside groups: 16 px.** Use between the title and value, and between toolbar controls.
- **Between groups: 24 px.** Use between the breadcrumb, metric group, toolbar, and chart region.
- **Between main sections: 48 px.** Use between the chart labels and table. The wider comparison uses 64 px.

All levels follow the kit's [8 px base](../../assets/sketch.css#L11).
The kit has [8 px rows and 16 px stacks](../../assets/sketch.css#L111), plus [24 px page gaps](../../assets/sketch.css#L286).
It also uses 48 px for narrow-page padding and column gaps, but defines no chart-to-table spacing role.
These section roles are proposed.

Keep 32 px page padding from 600 px.
Below 600 px, keep 24 px vertical and 16 px horizontal padding.
Remove the template's 28 px page gap and 20 px phone padding from this prototype.
Remove default heading margins so explicit group gaps control the layout.
Keep existing component padding and table density.

## Compare in the app

Open [215-app-example.html](215-app-example.html) without a server.
The **Chart gap** switch changes three variants in place:

| Variant | Use | Cost |
| --- | --- | --- |
| **48 px, no line** | Clear sections with less ink | Recommended |
| 48 px, with line | Compare the line at equal spacing | Adds visual weight |
| 64 px, no line | Stronger separation | Adds 16 px of page height |

The choice criteria are a clear boundary, less visual weight, and useful phone height.
The line variant isolates the line's effect. The 64 px variant tests whether more space adds enough value.

## Acceptance

1. All three variants work offline at 1280 px and 390 px, including keyboard selection.
2. The measured chart-to-table gap is 48 or 64 px. Only the line variant has a top border.
3. Export stays at the toolbar's right end with its accessible name, tooltip, and working sample menu.
4. All 12 columns fit at 1280 px. At 390 px, chart and table scroll together with the first column pinned.
5. Period centers stay within 1 px of column centers. The page never scrolls sideways.
6. The standalone file stays below 1 MiB. Repository sketch sources remain unchanged.

Checks: 26 states at both requested widths, plus layout checks at four other widths.
At doubled text size, the comparison chip overflows on phones.
Existing comparison targets remain below 44 px.

## Pictures

- Recommended: ![1280 px](215-after-1280.png) ![390 px](215-after-390.png)
- 48 px without a line: ![48 px, no line](215-gap-48-space-1280.png)
- 48 px with a line: ![48 px, line](215-gap-48-line-1280.png)
- 64 px without a line: ![64 px, no line](215-gap-64-space-1280.png)

Back-end lesson: keep one source for each shared value.
