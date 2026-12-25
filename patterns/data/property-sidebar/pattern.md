# Property sidebar

Captured: 2026-12-17, from owner pictures
Best for: an operator reads and copies the properties of one record beside its main content.
Platforms: web
Row opens: no rows. The designer chose in-place controls.
Layer: region
Patterns: none
Related: `data/key-value-editor`, free pairs on one record. `data/activity-timeline`, the order of changes to one record.

## States

- `properties`: A property column beside a plain main-content box, in the calm look. Based on the picture. Opens on: the `properties` hash.
- `narrow`: The property column follows the main-content box. Drawn. The source shows no such state. Opens on: the `narrow` hash or its control.
- `copied`: The selected copy glyph changes to a check glyph without visible text. Drawn. The source shows no such state. Opens on: the `copied` hash or its control.
- `copy-failed`: The selected fact shows the words Copy failed and a Try again control under its value. Drawn. The source shows no such state. Opens on: the `copy-failed` hash.
- `full-time`: The Due date shows its full time in a kit tooltip. Drawn from the dotted underline in the picture. Opens on: the `full-time` hash. The pointer or the focus on the date opens the same tooltip in each state.

## Transitions

- State changes fade the destination in with the kit motion `open`. Duration: 120 ms. Delay: 0 ms. Easing: cubic-bezier(0.23, 1, 0.32, 1). All values are estimated.
- The tooltip of the date shows at once. Duration: 0 ms, estimated.
- Copy and check glyphs fade in with the kit motion `open`. Duration: 120 ms. Delay: 0 ms. Easing: cubic-bezier(0.23, 1, 0.32, 1). Estimated.
- The Copy failed line fades in with the kit motion `open`, with the same estimated values.
- The check glyph remains for 1500 ms before the copy glyph returns. Estimated.
- Reduced motion ends each fade at once. The glyphs still change, and the 1500 ms hold remains.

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

- Each heading and its facts form one group. The heading gap is 16 px, and the group gap is 48 px. Labels and values use matching 24 px lines, and fact pairs are 20 px apart. Each label is 13 px in the muted ink, with a regular weight.
- Copy first calls navigator.clipboard.writeText, then falls back to a temporary text area with document.execCommand('copy'). On success the copy glyph becomes a check glyph for 1.5 s and then returns, with no visible word. On failure a line under the value shows Copy failed and a Try again control. Try again moves focus to the copy button and copies again.
- Delivery has a box glyph before its value, Description and Group have inline Edit controls, and a phone number with no value shows "-". The Due date is a kit link button that opens a tooltip with the full time.
- On a pointer device, a copy button shows only while the pointer is on its fact or the keyboard focus is on the button. On a touch device, each copy button shows always.
