# Property Sidebar

Captured: 2026-12-17, from owner pictures
Best for: an operator reads and copies the properties of one record beside its main content.
Row opens: no rows. The designer chose in-place controls.
Layer: region
Patterns: none

## States

- `properties`: A property column beside a plain main-content box. Based on the picture. Opens on: the `properties` hash.
- `narrow`: The property column follows the main-content box. Drawn. The source shows no such state. Opens on: the `narrow` hash or its control.
- `copied`: The selected copy glyph changes to a check glyph without visible text. Drawn. The source shows no such state. Opens on: the `copied` hash or its control.

## Transitions

- State changes fade the destination in. Duration: 160 ms. Delay: 0 ms. Easing: ease-out. All values are estimated.
- Copy and check glyphs fade and scale into place. Duration: 120 ms. Delay: 0 ms. Easing: cubic-bezier(0.23, 1, 0.32, 1). Estimated.
- The check glyph remains for 1500 ms before the copy glyph returns. Estimated.
- Reduced motion removes the state fade and both glyph motions. The glyphs still change, and the 1500 ms hold remains.

## Hard cases

- Narrow width: labels wrap, and controls retain their targets.
- Long values: text wraps inside the region.
- Keyboard: each control has a label and visible focus.
- No network: this sketch changes only local sample data.

## Notes

- Web record only.
- Started from `settings/fact-rows`. Only kit controls remain after the block extraction.
- Copy buttons, badge, links and second group (optional).
- The main-content box gives placement context only. It is not a page template.
- Below 600 px, properties follow the main content. The narrow state also shows this arrangement at wide widths.
- Links simulate destinations with a message. Copy shows its result at the selected button.

## Owner layout revision

- Each heading and its facts form one group. The heading gap is 12 px, and the group gap is 32 px.
- Labels and values use matching 24 px lines. Links and copy controls keep 44 px targets without adding text space.

- Link and plain-value text share one alignment. Fact pairs remain 20 px apart, and property groups remain 32 px apart.
- Duration, delay and easing remain estimated.

## Copy interaction

- Copy first calls navigator.clipboard.writeText with the selected value.
- If that call fails, a temporary text area selects the value for document.execCommand('copy').
- The temporary field is removed, and focus returns to the copy button.
- On success, the copy glyph changes to a check glyph for 1.5 seconds, then returns. No visible word appears.
- The copy button pauses during its success feedback, then becomes available again.
- One polite live region announces Copied to screen readers. Its text is visually hidden.
- If both methods fail, the copy glyph remains and the live region announces Copy failed. Try again.
- Feedback stays at the selected button. It does not add a line below the properties.
- The copied state is Drawn. Its sample feedback and the 1500 ms hold are estimated.
- This record defines the full copy interaction because the library has no separate copy pattern.

- This icon feedback is the copy feedback of this record and a candidate for a kit part.
