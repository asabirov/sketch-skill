# Article card carousel

Captured: 2026-12-01, recorded by an agent
Best for: a reader of a publication home looks through 6 to 10 stories of one topic in one row.
Platforms: web
Row opens: a new page. A card opens its story.
Patterns: none
Related: `data/fact-cards#card-strips` is a row of cards that scrolls sideways in an app. `marketing/feature-preview` shows one wide slide at a time. `marketing/editorial-index` is the page that holds this row.

One row of story cards scrolls sideways below a title. 2 arrow buttons below the row move it.

## States

- `default`: a title of 3 lines in the middle and a small soft button to all stories of the topic. One row of story cards follows. 3 cards are in view, and the start of the fourth card shows at the edge of the page. A card is a picture, a small category, a title, 3 lines of text and the author. A rule is below the row. 2 round arrow buttons are below the rule, at the start. Opens on: scroll to the section.
- `next`: the row is one card further. The second card is at the start of the row, and the first card is out of view. The 2 arrows are on. Opens on: the next arrow.

## Transitions

- The capture measured no transition of the row. `transitions.json` is empty. The row scrolls, and the browser sets the motion of the scroll.

## Hard cases

- No layout shift: the row scrolls inside its own box. The title, the rule and the arrows do not move.
- Ends: the sketch turns the arrow before off at the start of the row, and the next arrow off at its end. The pictures of the source do not prove this. A different carousel of the same source shows the arrow before off on its first slide.
- Step: the picture of the source after one click shows the row further by about one card. The sketch moves the row by one card.
- Narrow screen: one card and the start of the next card are in view. The reader also moves the row with a finger. The agent drew this, because the capture has no phone picture of this section.
- Keyboard: the row takes the focus, and the arrow keys scroll it. Each card is a link.
- Few stories: with 3 stories or less, the row does not scroll. Hide the 2 arrows in that case.
- Reduced motion: the row jumps to its new place.
- Slow network and errors: the section loads with the page. The source shows no loading state and no error state.

## Notes

- Keep the next card in view at the edge. It tells the reader that the row moves.
- Put the arrows below the row at the start, as the source does. They are then at the same place for each row of the page.
- The sketch has 2 parts that the kit lacks: `sketch-icon-button soft`, and `sketch-button soft` with `pill` and a small size.
- The words, the names and the numbers are sample content. The pictures of the source are not in the sketch.
