# Resource links

Best for: a guidance rail with a short set of links to learning documents.
Platforms: web
Row opens: a document in a new tab.
Patterns: none
Layer: region
Contains: heading; link cards; description (optional); outside-link marker.

## Scenarios

- Read useful guidance without leaving the overview.

## States

- `resources`: Two link cards with a title, one line of text and an outside link. Based on the picture.

- `narrow`: The guidance group uses one column within 390 pixels. Opens on: the address of the state. Drawn.

## Transitions

- Content changes at once. Duration: 0 ms, estimated. No animated transition.

## Hard cases

- Long titles wrap within the card.
- At narrow width, the cards keep one column.
- Each link has a visible label and a new-tab notice.
- Only the label of a link takes the click, not the room beside it. The link is 44 px high.

## Notes

- Web record. Document actions show a sample message.
- Started from the dashboard metrics template.
