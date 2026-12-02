# Setup steps card

Captured: 2026-12-01, recorded by an agent
Best for: a business account that needs several steps over days or weeks before a change is complete, where some steps wait for the provider and not for the person. A card on the home page says what is done, what happens now and what comes next.
Row opens: no rows. The card holds steps, and it holds no records.

## Variations

Each variation is for the owner to confirm.

- `card`: the steps take days or weeks, and some steps wait for the provider.
- `page`: the person can do all steps in one sitting, directly after the sign-up.

Related: `account/email-code-signup` and `account/live-preview-signup` are the steps of a sign-up in one sitting. This card is for steps that take weeks, on the home page of an account that already works. `analytics/dashboard-grid` is the home page that holds the card above its other cards. `layouts/app-frame` is the frame around the page.

## States

- `current-step`: a card at the top of the home page. Its head has the name of the change, a small info button directly after the name, and a Hide button with no outline at the right end. A line divides the head from the body. The left side lists 4 steps from top to bottom. A done step has a check mark in a pale circle, the current step has a filled number and bold words, and a later step has an outlined number. A vertical line divides the steps from the right side. The right side says what happens in the current step and how long it takes, and it lists 2 things that come after it, each with an icon. Opens on: the home page, while the change is not complete.
- `info-open`: a small filled tooltip above the info button, with one line that says what a click does. A click on the info button opens the help page. Opens on: the pointer over the info button, or the focus on it.
- `hidden`: the card is folded to its head. The head keeps the name and says which step is the current one. The Hide button is a Show button of the same width, at the same place. The capture did not press Hide, so the agent drew this state. Opens on: the Hide button.
- `all-done`: each step has a check mark. The right side says that the change is complete, with one button to remove the card. The source pictures show no such state, so the agent drew it. Opens on: the last step done.

## Transitions

- `current-step` to `info-open`, and back. Trigger: the pointer over the info button, the focus, Escape, or the pointer away. Moves: the tooltip shows and goes at once. It lies over the page, so no part moves. 0 ms, none. estimated. The recorder read no transition on the tooltip at this step. It can miss a transition that is shorter than its interval.
- `current-step` to `hidden`, and back. Trigger: a click on Hide, or on Show. Moves: the body of the card goes and shows at once. The head and its buttons stay in place. The cards below the card move up, because the fold gives its space to them. 0 ms, none. estimated. The capture did not press Hide.

## Hard cases

- A step that waits for the provider: the text says who acts now and how long it usually takes. It has no button, because the person has nothing to do.
- A step that waits for the person: the right side has one button that starts the step.
- Narrow screen: the steps come first, and the text of the current step comes below them.
- Folded card: the head still names the current step, so a person who hid the card sees the progress.
- Long step name: the name goes to a second line, and the mark stays at the first line.

## Notes

- The card answers 3 questions in one view: what is done, who acts now, and what the person gets next.
- The time of the current step is in the text, such as "2 to 3 weeks". A person who knows the wait does not ask the support team.
- The person can fold the card and cannot remove it before the last step. The change is not optional, so the card stays.
- Local components: `sketch-tooltip` is the filled one-line label above the info button. `sketch-button quiet` is the Hide button with no fill and no outline. The glyphs `bank` and `arrow-to-bar` are the icons of the 2 things that come next.
- Drawn by the agent: the states `hidden` and `all-done` and the narrow layout, because the capture has one picture of the card, at laptop width.
- Parts of the source that the sketch leaves out: the names of the source's partners and the text of its steps.
