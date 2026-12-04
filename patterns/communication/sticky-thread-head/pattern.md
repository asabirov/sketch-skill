# Sticky thread head

Captured: 2026-12-01, recorded by an agent
Best for: a product with long threads. A reader far down the page sees which thread it is and its state, and goes to the top in one step.
Row opens: no rows. The head stays at the top of the window, and its link takes the reader to the top of the page.
Related: `communication/comment-thread` is the library pattern of the long thread under the head. `communication/answered-mark` is the mark that the head shows at its right. `communication/answer-excerpt` has the other link that moves the page.

## States

- `top`: the page shows its title, and no head. Opens on: the page loads.
- `scrolled`: a head with a line at its foot stays at the top of the window. Its first line has the title and the number of the thread. Its second line has the small avatar and the name of the author, the date, and the counts of the comments and of the replies. At the right are the answered mark, as a plain box, and the link "Return to top". Opens on: the title leaves the window.

## Transitions

- `top` to `scrolled`. Trigger: the reader scrolls, and the title leaves the window. Moves: the head shows at once. 0 ms, none. measured.
- `scrolled` to `top`. Trigger: a click on "Return to top". Moves: the page scrolls to its top with the smooth scroll of the browser, and the head goes when the title comes back. About 1500 ms on the long page of the source. The browser sets the time from the distance. measured with a frame timer. The capture script reads no CSS transition for a scroll, so `transitions.json` has no entry.

## Hard cases

- Long title: the title stays on one line and is cut with an ellipsis.
- Narrow screen: the head has no "Return to top" and no name of the author. The answered mark is a round check icon with no words.
- The reader asks for less motion: the page goes to the top at once.
- A thread with no answer: the head has no mark, and the link "Return to top" stays at the right.

## Notes

- The head repeats only what a reader needs far down the page: which thread, by whom, how long, and its state.
- The head is 58 px high in the source at 1280 and 768 px. It has no transition.
- The source joins the date and the counts with dots. The sketch puts each fact in its own place.
- Parts of other patterns are plain boxes: the answered mark, the question and the comments.
- Local components: `sketch-link` is "Return to top".
