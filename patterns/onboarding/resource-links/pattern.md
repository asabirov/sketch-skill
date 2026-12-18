# Resource links

Best for: a guidance rail with a short set of links to learning documents.
Platforms: web
Row opens: a document in a new tab.
Patterns: none
Layer: region
Contains: heading; link list; description (optional); outside-link icon.

## Scenarios

- Read useful guidance without leaving the overview.

## States

- `resources`: A plain list of two links under the heading. Each title is the link, with an outside-link icon after it and one line of secondary text under it. Based on the picture, in a simpler form.

- `narrow`: The guidance group uses one column within 390 pixels. Opens on: the address of the state. Drawn.

## Transitions

- Content changes at once. Duration: 0 ms, estimated. No animated transition.

## Hard cases

- A long title wraps within the width of the list. The outside-link icon stays at the end of the row.
- At narrow width, the list keeps one column.
- Each title is the visible label of its link. The accessible name of the link adds a new-tab notice.
- Only the title link takes the click, not the room beside it and not the line of text. The title link is 44 px high.
- Keyboard focus: the focus ring goes around the title link and stays clear of the line of text.

## Notes

- Web record. Document actions show a sample message.
- Started from the dashboard metrics template.
- The picture shows each link as a framed card with a separate "Learn more" link. The owner asked for a simpler form, so the sketch shows a plain list with no frame.
