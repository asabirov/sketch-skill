# Decision stack

Captured: 2026-12-28, recorded by an agent
Best for: a product where a person goes through a short queue of records one at a time and gives each record one of 2 answers, such as skip or shortlist.
Platforms: all
Row opens: no rows.
Layer: region
Patterns: none
Related: `data/row-swipe-actions` changes one record of a list with a swipe, and the list stays in view. `data/document-match` compares 2 records before one decision. This pattern shows one record at a time and asks for an answer on each.

## States

- `default`: the top card shows one place: a code, the dates, the name, the country and 3 facts with an icon each. The edges of 2 more cards show behind it. 3 buttons stand below: Skip, Undo and Shortlist. Undo is off. Opens on: the page of the queue.
- `undone`: one answer can go back, so Undo is on. The picture shows the next card on top with one card behind it. When Undo takes the first answer back, the card returns from the side where it left, and a line above the cards says "Restored Vienna." Opens on: click on Undo, or Backspace on the stack.
- `empty`: one card says "No places to review" and "New places show here.", with a button "Check again". Skip, Undo and Shortlist are off. Opens on: a queue with no record. The source shows no empty state. The designer drew it.
- `error`: the card is on top again. An error line above the cards says "Error: Vienna was not shortlisted. The card is back. Try again." Opens on: an answer whose request fails. The source shows no error state. The designer drew it.
- `long-text`: the name of the place has 2 lines, and each fact wraps. The card gets taller, and the cards behind it get the same height. Opens on: a record with long texts. The source shows no long text. The designer drew it.
- `slow-network`: the card stays, with the mark "Shortlist" at its top edge. The 3 buttons are off, and Shortlist says "Saving…". A line above the cards says "Saving takes longer than usual. The card stays until it is saved." Opens on: an answer whose request takes more than 1 second. The 1 second is the designer's choice. The source shows no slow network state. The designer drew it.
- `focus`: a ring shows around the stack. A line above the cards says "Left arrow skips. Right arrow shortlists. Backspace undoes." Opens on: the Tab key. The source shows no focus state. The designer drew it.
- `last-card`: one card shows, with no card behind it. Undo is on. Opens on: the answer on the card before the last. The source shows no such state. The designer drew it.

## Transitions

- `default` to the next card. Trigger: click on Skip or Shortlist, the Left key or the Right key on the stack, a drag of the top card of 100 px or more, or a fast release of 0.5 px or more for each ms. Moves: the card goes out to the side of its answer, turns 14 degrees and fades, with `card-fly`. 200 ms, cubic-bezier(0.4, 0, 1, 1). The mark of the answer shows on the card. The cards behind come up one place with `card-rise`, 300 ms with the kit spring. A line above the cards says the result, such as "Shortlisted Vienna." estimated.
- A card to `undone`. Trigger: click on Undo, or Backspace. Moves: the last card comes back from the side where it left, with `card-back`. 300 ms, cubic-bezier(0.2, 0.8, 0.2, 1). The other cards go back one place with `card-sink`, with the same values. estimated.
- A drag. Trigger: a drag on the top card. Moves: the card follows the pointer and turns a little. The mark of the answer shows after 100 px. This move has no duration. A release of 100 px or more decides the card. A release before 100 px decides the card if the speed at the release is 0.5 px or more for each ms. A slower release puts the card back in 200 ms. A cancelled drag puts the card back and records no answer. estimated, the designer's choice.
- `last-card` to the end. Trigger: an answer on the last card. Moves: `card-fly`. A card that says "All 3 places decided" shows, with a button "Start over". The sketch gives this card no state of its own. estimated, the designer's choice.

## Hard cases

- Undo: `undone`. Each answer can go back, one step at a time, down to the first card. Undo is off when no answer is left.
- Last card: `last-card`. No card shows behind the top card, so the person sees that the queue ends.
- End of the queue: a card says how many records are decided, and Undo still works.
- Empty: `empty`. The stack says that it has no record, and gives the next action. A click on Check again keeps the empty card and says "Checked. No new places." above it.
- Error: `error`. The card comes back, and the line says which answer was not saved.
- Slow network: `slow-network`. The card stays until the answer is saved, so the person does not answer the next card before the first is safe.
- Long text: `long-text`. The texts wrap and the card grows. No text is cut.
- Narrow screen: the stack has one width of 320 px and gets narrower with the screen. The 3 buttons stay in one row down to 320 px.
- Keyboard: `focus`. The stack takes the focus. The Left key skips, the Right key shortlists and Backspace takes one step back. The 3 buttons do the same.
- Pointer and touch: a drag and the buttons do the same. A drag that goes more up or down than sideways scrolls the page.
- Screen reader: the top card has its place as its name, and the cards behind it are hidden. A hidden line gives the keys. The result line is a status line, and the error line is an alert.
- Reduced motion: no card flies. The decided card fades out in 150 ms at its place, and the next card shows at once.
- Loading and hover: the source shows no such state, and the designer drew none.

## Notes

- One record at a time keeps the decision small. The 2 answers have fixed sides, and the card leaves to the side of its answer.
- The edges of the next cards show that more records wait. Keep them, and drop them on the last card.
- Each answer has a button. The drag is a second way, not the only way.
- Undo brings the card back from the side where it left, so the person sees which answer goes back.
- The result line and the error line are above the cards, not under the buttons.
- The places and facts are sample content.
- Local components: the card stack, and the card of one record.
