# Customer story carousel

Captured: 2026-12-01, recorded by an agent
Best for: a visitor of a public page reads 2 to 5 short customer stories, each with a large photo.
Platforms: web
Row opens: in place. A line below the card shows the story of that line in the same card.
Patterns: none
Related: `marketing/customer-story-carousel` is the same carousel with no photo. `data/fact-cards#card-strips` is a row of cards that scrolls sideways.

One wide photo card holds a tag, a quote, a name and a role. One line for each story is below the card.

## States

- `default`: the first story. The tag is on the upper left corner of the photo. The quote, the bold name and the role are on the lower left part. 3 lines are below the card in the middle, and the first line is filled. Opens on: page load, or the first line.
- `quote-2`: the second story in the same card, and the second line is filled. The source shows no such state: the 2 pictures of this step show a different section. The agent drew it from the first story. Opens on: the second line.
- `quote-3`: the third story, and the third line is filled. The source shows no such state, for the same reason. Opens on: the third line.

## Transitions

- The capture measured no transition between the stories. `transitions.json` is empty. Each change shows at once in the sketch.
- A picture 12 seconds after the load shows the first story. So the capture does not prove that the stories change on a timer.

## Hard cases

- No layout shift: the card has a fixed ratio on a wide screen and a fixed least height on a phone. The text box keeps the height of the longest quote. The lines do not move.
- Narrow screen: the card is taller than it is wide, and the text box takes the full width of the card. The agent drew this, because the capture has no phone picture of this section.
- Text on a photo: the source puts the text on a plain part of the photo. The sketch puts it in a box, because its photo is a crossed box.
- Keyboard: each line is a button with a name, such as "Story 2 of 3". The focus stays on the line after the change. A picture of the source shows the focus ring on the first line.
- Long quote: keep a quote to 3 lines on a wide screen.
- Slow network and errors: the section loads with the page. The source shows no loading state and no error state.

## Notes

- Keep one story in view. The lines show how many stories there are and which one is shown.
- Each line is 72 px wide in the sketch, and its target is 44 px tall.
- The sketch has one part that the kit lacks: `sketch-step-lines`.
- The words, the names and the numbers are sample content. The pictures and the logos of the source are not in the sketch.

## Variations

### `words` — Text quote carousel
File: sketch-words.html

Best for: a visitor of a public product page reads 2 to 5 short customer quotes with no photo.

Row opens: in place. A line below the quote shows the quote of that line in the same place.

Related: `marketing/customer-story-carousel` is the same carousel with a large photo. `marketing/question-accordion` often follows this section.

#### States

- `words-default`: the first quote in the middle, at most 4 lines. Its first sentence is bold, and the other sentences are muted. The bold name and the muted role are below. 3 lines follow, and the first line is filled. Opens on: page load, or the first line.
- `words-quote-2`: the second quote in the same place, and the second line is filled. Opens on: the second line.
- `words-quote-3`: the third quote, and the third line is filled. The source shows no such state. The agent drew it from the second quote. Opens on: the third line.

#### Transitions

- One quote to a different quote. Trigger: click on a line. Moves: the new quote plays `fadeInTabTranslate`. 300 ms after a delay of 300 ms, ease-in-out. measured.
- The capture did not measure the exit of the old quote. The sketch hides it at once.
- The line of the shown quote is filled at once.

#### Hard Cases

- No layout shift: the quote keeps the height of the longest quote. The lines do not move.
- One quote only: one page of the source shows one quote with no lines. Then leave out the lines.
- Narrow screen: the quote wraps to more lines, and its box keeps one height. The agent drew this, because the capture has no phone picture of this section.
- Keyboard: each line is a button with a name, such as "Quote 2 of 3". The focus stays on the line after the change.
- Reduced motion: the new quote shows at once.
- Slow network and errors: the section loads with the page. The source shows no loading state and no error state.

#### Notes

- Make the first sentence the claim. The reader who reads only the bold words gets the point.
- Keep a quote to 4 lines on a wide screen.
- The sketch has one part that the kit lacks: `sketch-step-lines`.
- The words, the names and the numbers are sample content. The pictures and the logos of the source are not in the sketch.
