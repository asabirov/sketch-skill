# Tip carousel

Best for: a guidance rail that shows one dismissible learning tip at a time.
Platforms: web
Row opens: no rows. The document link opens the tip document.
Patterns: none
Layer: region
Contains: heading; tip card; tag (optional); reading time (optional); document link (optional); close control.

## Scenarios

- Read useful guidance without leaving the overview.

## States

- `first-tip`: One card with its tag, title, text, document link, reading time and close control. The heading has no controls or count. Drawn.
- `next-tip`: The next tip replaces the first tip. Opens on: Close the first tip. Drawn.
- `tip-closed`: The closed tip is removed. The next tip shows. Opens on: Close tip. Drawn.
- `all-closed`: The whole tip group disappears, including its heading. Resource links elsewhere in the rail remain. Opens on: Close the last tip. Drawn.

- `narrow`: The guidance group uses one column within 390 pixels. Opens on: the narrow state link. Drawn.

## Transitions

- Closing a tip shows the next tip. Closing the last tip removes the group.
- Content changes at once. Duration: 0 ms, estimated. No animated transition.

## Hard cases

- Long titles wrap within the card.
- At narrow width, the cards keep one column.
- Keyboard focus stays on a control while tips remain. After the last tip closes, focus moves to a resource link when present. If the rail has no resource link, focus moves to the rail heading.

## Notes

- Web record. Document actions show a sample message.
- Started from the dashboard metrics template.
