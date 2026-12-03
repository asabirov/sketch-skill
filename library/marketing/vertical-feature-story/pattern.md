# Vertical feature story

Captured: 2026-12-01, recorded by an agent
Best for: a visitor of a public product page follows a short story of 3 or 4 product scenes while the visitor scrolls.
Row opens: no rows. A scene holds one preview and one sentence, and it holds no records.
Related: `marketing/alternating-feature-bands` puts the text beside each picture. `marketing/feature-preview` shows the steps of one task in one place. `communication/doom-scrolling-feed` is a list of events in an app.

The scenes are in one column in the middle of the page, directly below the hero. Each scene is one preview and one sentence.

## States

- `default`: 3 scenes in one column, with much space between them. A scene is one preview of the product, about half as wide as the page, then one sentence of 2 lines in the middle. The scenes have no title, no button and no rule. Opens on: scroll below the hero.

## Transitions

- The capture measured no motion of the scenes. `transitions.json` is empty. The full-page picture shows each scene in place. It does not show if a scene moves in when the visitor scrolls.

## Hard cases

- Narrow screen: the preview takes the full width, and the sentence wraps to 3 or 4 lines. The agent drew this, because the capture has no phone picture of this section.
- Different previews: in the source the previews have different sizes and forms, such as a card, a list and a log. The sketch draws them at one size.
- Long sentence: keep the sentence to 2 lines on a wide screen. The preview tells the story.
- Empty area: one page of the source has a tall empty area in the full-page picture of this section. The capture does not show what is there.
- Slow network and errors: the section loads with the page. The source shows no loading state and no error state.

## Notes

- Use this section for a story with an order. Use `marketing/alternating-feature-bands` for benefits with no order.
- Each sentence says what the person does and what the product then does.
- Give the scenes much space. In the source the space between 2 scenes is as tall as a preview.
- The words, the names and the numbers are sample content. The pictures of the source are not in the sketch.
