# Cookie consent bar

Captured: 2026-12-01, recorded by an agent
Best for: a visitor of a public site accepts, refuses or chooses the purposes for which the site stores data, without leaving the page.
Platforms: web
Row opens: no rows. The bar holds one decision, and it holds no records.
Patterns: none
Related: `settings/notification-settings` is a page of choices for a signed-in member. This pattern is one bar over a public page.

The bar floats over the foot of the page, in the middle. It holds one line. The Customize button changes the content of the same bar to the purposes.

## States

- `banner`: a bold name, one sentence and a link to the notice. Then 2 equal soft buttons for accept and reject, and a quiet Customize button with a pencil icon. Opens on: the first visit.
- `customize-open`: the same bar with new content. A bold question, 4 checkboxes in one row and one main button at the end. The first checkbox is checked and locked. Opens on: Customize.
- `purpose-on`: the same bar with one more purpose checked. Opens on: a checkbox of a purpose.
- `closed`: the page with no bar. Opens on: accept, reject, or the main button.

## Transitions

- The capture tied no transition of the bar to a step. `transitions.json` is empty. Each change shows at once in the sketch.

## Hard cases

- Narrow screen: the source shows no phone form of the bar. The agent drew one: the sentence wraps, and the buttons and the checkboxes go to the next lines. The bar grows upward and stays at the foot.
- No layout shift: the bar is fixed over the page. No change of the bar moves the page. On a wide screen, the bar keeps its height between the first 3 states.
- Locked purpose: the essential purpose is checked and cannot change. Its label says why.
- Keyboard: Customize puts the focus on the first checkbox. A checkbox keeps the focus after a change.
- No way back: the source shows no control that goes back from the purposes to the first line. The sketch adds none.
- After the decision: the source shows no way to open the bar again. The sketch shows a toast that names the decision, because it stores no choice.
- Slow network and errors: the source shows no loading state and no error state.

## Notes

- Keep accept and reject equal in size and in weight. The only solid button is the one that confirms the chosen purposes.
- Keep the bar to one line on a wide screen. Do not use a dialog that blocks the page.
- The sketch has one part that the kit lacks: `sketch-button soft` with `quiet` and `pill`.
- The source shows a strip with a legal notice below the bar. It belongs to the source, and the sketch leaves it out.
- The words of the bar and the names of the purposes are sample content.
