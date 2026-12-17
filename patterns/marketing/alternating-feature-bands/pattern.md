# Alternating feature bands

Captured: 2026-12-01, recorded by an agent
Best for: a visitor of a public product page reads 3 to 5 benefits in turn, each with its own picture as proof.
Platforms: web
Row opens: no rows. A band holds text and one picture, and it holds no records.
Patterns: none
Related: `marketing/benefit-summary-grid` gives the short form of the same benefits before the bands. `marketing/feature-preview` shows one benefit at a time. `marketing/vertical-feature-story` puts each picture above its text.

A title is above a column of bands. A band is split in 2, with text on one side and a picture on the other side. The sides change in each band.

## States

- `default`: a title in the middle, then 4 bands. The first band has its text at the start and its picture at the end. The second band has the picture at the start. The text of a band is a small title, sometimes a small soft button, a rule, and a list of lines that each start with an arrow. One band has one short paragraph and no list. 2 pictures have a round play button on their lower left corner. Opens on: scroll to the section.

## Transitions

- The bands have no transition. `transitions.json` is empty. The play button changes to a pause button at once.

## Hard cases

- Narrow screen: each band stacks, with the text first and the picture second. The agent drew this, because the capture has no phone picture of this section.
- Play: the round button starts the motion of its picture and changes to a pause button. The sketch changes only the button, because its picture is a still box.
- Short text: the text is in the middle of the height of its picture.
- Long list: keep a list to 5 lines. A longer list makes the band taller than its picture.
- Slow network and errors: the section loads with the page. The source shows no loading state and no error state.

## Notes

- Keep each picture square and at one size, so that the bands read as one set.
- A band has at most one button, and the button is soft. The main action of the page is in the hero.
- The sketch has 2 parts that the kit lacks: `sketch-media-button`, and `sketch-button soft` with `pill` and a small size. It adds the glyphs `play` and `pause`.
- The words, the names and the numbers are sample content. The pictures of the source are not in the sketch.
