# Tip carousel

Captured: 2026-12-17, recorded by an agent

Best for: a guidance rail that shows one dismissible learning tip at a time.
Platforms: web
Row opens: no rows. The document link opens the tip document.
Patterns: none
Related: `onboarding/coachmark-tip`, a tip that points at one new part until the person closes it.
Layer: region
Contains: heading; previous and next controls; position count; tip card; tag (optional); reading time (optional); document link (optional); close control.

## Scenarios

- Read useful guidance without leaving the overview.
- Look through the tips in order, and go back to an earlier tip.

## States

- `first-tip`: One card with its tag, title, text, document link, reading time and close control. On the right of the heading row are the Previous button, the count `1 / 3` and the Next button. Previous is disabled. Drawn.
- `next-tip`: The middle tip replaces the first tip. The count is `2 / 3`. Previous and Next are enabled. Opens on: Next on the first tip, or Previous on the last tip. Drawn.
- `last-tip`: The last tip shows. The count is `3 / 3`. Next is disabled. Opens on: Next on the middle tip. Drawn.
- `tip-closed`: The closed tip is removed. The next tip shows, and the count is `1 / 2`. Opens on: Close tip. Drawn.
- `one-tip`: One tip remains. The heading row shows no arrows and no count. Opens on: Close tip when 2 tips remain. Drawn.
- `all-closed`: The whole tip group disappears, including its heading. Other parts of the rail remain. Opens on: Close the one tip that remains. Drawn.

- `narrow`: The guidance group uses one column within 390 pixels. The heading, the arrows and the count stay in one row. Opens on: the narrow state link. Drawn.

## Transitions

- `first-tip` to `next-tip` to `last-tip`. Trigger: click Next. Moves: the tip card and the count change at once. 0 ms, none. estimated.
- `last-tip` to `next-tip` to `first-tip`. Trigger: click Previous. Moves: the tip card and the count change at once. 0 ms, none. estimated.
- a tip to `tip-closed`, then to `one-tip`, then to `all-closed`. Trigger: click Close tip. Moves: the closed tip goes at once, and the count shows one tip fewer. 0 ms, none. estimated.
- After Close tip, the next tip shows. If the closed tip was the last in the order, the tip before it shows.
- No change has an animated transition. The heading row, the arrows and the card keep their places.

## Hard cases

- Long titles wrap within the card. The card grows down, and the heading row keeps its place.
- At narrow width, the cards keep one column.
- Previous is disabled on the first tip, and Next is disabled on the last tip. The count between them gives the reason.
- With one tip, the arrows and the count are hidden. The heading row keeps its height, so the card does not move.
- After a click on an arrow, keyboard focus stays on that arrow. If that arrow becomes disabled, focus moves to the other arrow.
- After Close tip, focus moves to the close control of the tip that shows. After the last tip closes, focus moves to a resource link when present. If the rail has no resource link, focus moves to the rail heading.
- A disabled arrow is not a Tab stop. The count is a polite live region, so a screen reader can say the new position.

## Notes

- Web record. Document actions show a sample message.
- Started from the dashboard metrics template.
- The arrows and the count are the choice of the designer. The first sketch had a heading with no controls and no count.
