# Property Sidebar

Captured: 2026-12-17, from owner pictures
Best for: an operator reads and copies the properties of one record beside its main content.
Platforms: web
Row opens: no rows. The designer chose in-place controls.
Layer: region
Patterns: none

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

## Owner layout revision

- Each heading and its facts form one group. The heading gap is 16 px, and the group gap is 48 px.
- Labels and values use matching 24 px lines. Links and copy controls keep 44 px targets without adding text space.

- Link and plain-value text share one alignment. Fact pairs are 20 px apart.
- Duration, delay and easing remain estimated.

## Copy interaction

- Copy first calls navigator.clipboard.writeText with the selected value.
- If that call fails, a temporary text area selects the value for document.execCommand('copy').
- The temporary field is removed, and focus returns to the copy button.
- On success, the copy glyph changes to a check glyph for 1.5 seconds, then returns. No visible word appears.
- The copy button pauses during its success feedback, then becomes available again.
- One polite live region announces Copied to screen readers. Its text is visually hidden.
- If both methods fail, the selected fact shows a line under its value: the words Copy failed and a Try again control. The live region announces Copy failed. Try again.
- The copy glyph remains and shows while the line shows. The copy button also tries again.
- Try again moves the keyboard focus to the copy button and copies again. The line stays until the next copy or a state change.
- Feedback stays at the selected fact. Success adds no line. Only a failure adds a line, under the value of its fact.
- The copied state and the copy-failed state are Drawn. The sample feedback and the 1500 ms hold are estimated.
- This record defines the full copy interaction because the library has no separate copy pattern.

- This icon feedback is the copy feedback of this record and a candidate for a kit part.

## Restored details

- Delivery has a mark before its value: the kit box glyph before Parcel 5810.
- Description has an inline Edit control next to its value. It is a kit link button with the edit glyph.
- Phone number has no value and shows "-". Screen readers get the words No value.
- The Due date is a kit link button with a dotted underline. The pointer or the focus opens a kit tooltip with the full time: the year, the seconds and the time zone.
- The Group heading has its own action: an inline Edit control with the accessible name Edit group.
- Email address has a long value with a copy button. The value wraps in a narrow column, and the copy button stays on its line.
- Edit, Edit group and each link show a sample message. They open no editor and no page.
- Each link keeps the person in the current state.

## Owner fix round

- No part changed. The owner keeps the inline Edit control of Description and the glyph before the Delivery value.

## Owner fix round 2

- A state `calm` showed a calmer variant next to `properties`.

## Owner fix round 3

- The owner chose the calm look. It is now the look of each state. The separate state `calm` is removed.
- Each label is 13 px in the muted ink, with a regular weight. The earlier label was 14 px and bold.
- The groups are 48 px apart, and each heading is 16 px above its facts. The earlier gaps were 32 px and 12 px.
- Status has no About statuses link, and Due has no View schedule link. Each fact is a label and one line.
- The Group heading has the same inline Edit control as Description. The boxed button is removed.
- On a device with a pointer, a copy button shows only while the pointer is on its fact or the keyboard focus is on the button. On a touch device, each copy button shows always.
- The check glyph of the copy feedback shows always.
- When the copy feedback ends, the keyboard focus returns to the copy button.
- Description keeps its inline Edit control, and Delivery keeps its glyph.
