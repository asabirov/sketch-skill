# Trust evidence strip

Captured: 2026-12-01, recorded by an agent
Best for: a visitor of a public page reads 3 or 4 numbers that show how many people trust the product.
Platforms: web
Row opens: no rows. The strip holds numbers, and it holds no records and no links.
Patterns: none
Related: `data/fact-cards` shows facts of a record in an app. `marketing/customer-logo-strip` gives the same proof with logos. `analytics/summary-card` is a number with a trend in an app.

A title in the middle is above one row of 4 numbers. A rule stands between 2 numbers.

## States

- `default`: a title of at most 3 lines in the middle. 4 numbers follow in one row. A number is large and has a label of 2 lines below it. A thin rule is at the start of each number. Opens on: scroll to the section.

## Transitions

- The strip has no transition. `transitions.json` is empty. The capture shows no count-up of the numbers.

## Hard cases

- Narrow screen: 2 numbers in a row, in 2 rows. The agent drew this, because the capture has no phone picture of this section.
- Long number: a number keeps to one line. Shorten it with a unit, such as "1.2M".
- Long label: a label wraps to at most 3 lines. The numbers of one row stay on one line.
- Slow network and errors: the section loads with the page. The source shows no loading state and no error state.

## Notes

- Keep to 3 or 4 numbers. Each number needs a label that says what it counts.
- The numbers are text, not pictures. They have no icon and no card.
- A number that needs a legal note gets a small note mark in the source. The note is at the end of the page.
- The words, the names and the numbers are sample content. The pictures and the logos of the source are not in the sketch.
