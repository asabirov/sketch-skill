# Setup steps card

Captured: 2026-12-01, recorded by an agent
Best for: a business account that needs several steps over days or weeks before a change is complete, where some steps wait for the provider and not for the person. A card on the home page says what is done, what happens now and what comes next.
Row opens: no rows. The card holds steps, and it holds no records.

## Variations

Each variation is for the owner to confirm.

- `card`: the steps take days or weeks, and some steps wait for the provider. File: sketch.html.
- `page`: the person can do all steps in one sitting, directly after the sign-up. File: sketch.html.

Related: `account/email-code-signup` and `account/live-preview-signup` are the steps of a sign-up in one sitting. This card is for steps that take weeks, on the home page of an account that already works. `analytics/dashboard-grid` is the home page that holds the card above its other cards. `layouts/app-frame` is the frame around the page.

## States

- `current-step`: a card at the top of the home page. Its head has the name of the change, a small info button directly after the name, and a Hide button with no outline at the right end. A line divides the head from the body. The left side lists 4 steps from top to bottom. A done step has a check mark in a pale circle, the current step has a filled number and bold words, and a later step has an outlined number. A vertical line divides the steps from the right side. The right side says what happens in the current step and how long it takes, and it lists 2 things that come after it, each with an icon. Opens on: the home page, while the change is not complete.
- `info-open`: a small filled tooltip above the info button, with one line that says what a click does. A click on the info button opens the help page. Opens on: the pointer over the info button, or the focus on it.
- `hidden`: the card is folded to its head. The head keeps the name and says which step is the current one. After a fold from a different state, it says "needs your action", "did not complete" or "Complete". The Hide button is a Show button of the same width, at the same place. Show opens the state that the person folded. The capture did not press Hide, so the agent drew this state. Opens on: the Hide button.
- `needs-action`: the provider cannot complete its step without the person. The current step has a warning icon in its filled mark. The right side starts with one line on a pale ground, with a warning icon, that says what the provider could not do and why. Below it, one sentence says what starts the step again and how long it then takes. One button opens the place where the person repairs the cause. Opens on: the home page, after a check of the provider fails.
- `your-step`: step 4 is the current step, and it waits for the person. The right side says what the step does, how long it takes and that no payment stops. One button starts the step. Opens on: the home page, after the provider completed step 3.
- `step-running`: the same card. The button says "Moving…" and is off. Opens on: the button of `your-step`, or Try again.
- `step-error`: the same card. One line on a pale ground, directly above the button, says that the move did not complete and what stays as before. The button is Try again. Opens on: a move that fails.
- `all-done`: each step has a check mark. The right side says that the change is complete, with one button to remove the card. Opens on: the last step done.
- `removed`: the home page without the card. The cards of the home page are directly below the top bar, and a toast says that the card is removed. This is the end of the pattern. Opens on: "Remove this card".
- `loading`: the head of the card shows at once. Grey blocks stand in the places of the 4 steps and of the text. Opens on: the load of the home page, or Try again in `load-error`.
- `load-error`: the head stays. The body has one line on a pale ground that says that the steps did not load and that the move goes on, with a Try again button. Opens on: a load that fails.

The source has one picture of the card. So the agent drew each state from `needs-action` to `load-error`. The sketch cannot fail, so `needs-action`, `step-error` and `load-error` open only from their address. A wait state that opens from its address stays, so a reader can look at it.

## Transitions

- `current-step` to `info-open`, and back. Trigger: the pointer over the info button, the focus, Escape, or the pointer away. Moves: the tooltip shows and goes at once. It lies over the page, so no part moves. 0 ms, none. estimated. The recorder read no transition on the tooltip at this step. It can miss a transition that is shorter than its interval.
- `current-step` to `hidden`, and back. Trigger: a click on Hide, or on Show. Moves: the body of the card goes and shows at once. The head and its buttons stay in place. The cards below the card move up, because the fold gives its space to them. 0 ms, none. estimated. The capture did not press Hide. The focus goes to the Show button, and back to the Hide button.
- `your-step` or `step-error` to `step-running`. Trigger: a click on the button. Moves: the words of the button change at once. 0 ms, none. estimated. The sketch waits 1200 ms. A product waits for its server.
- `step-running` to `all-done`. Trigger: the move ends. Moves: the last mark gets its check mark, and the text changes, at once. 0 ms, none. estimated. The focus goes to the text.
- `step-running` to `step-error`. Trigger: the move fails. Moves: the error line shows above the button at once, and the button moves down by the height of the line. 0 ms, none. estimated.
- `all-done` to `removed`. Trigger: a click on "Remove this card". Moves: the card goes at once, and the cards below it move up. The toast shows. 0 ms, none. estimated.
- `loading` to `current-step`. Trigger: the steps arrive. Moves: each grey block fades in and out while the steps load (opacity). 1600 ms, ease-in-out. estimated. The steps then show at once. With reduced motion, the blocks stay still. The sketch waits 900 ms after Try again.
- `loading` to `load-error`. Trigger: the load fails. Moves: the error line shows at once. 0 ms, none. estimated.

## Hard cases

- A step that waits for the provider: the text says who acts now and how long it usually takes. It has no button, because the person has nothing to do.
- A step that waits for the person: the `your-step` state. The right side has one button that starts the step.
- A step of the provider that fails: the `needs-action` state. The text gives the cause and one action, because "something went wrong" leaves the person with a call to the support team.
- An action of the person that fails: the `step-error` state. The line says what did not change, so the person knows that a second try is safe.
- A second click during the move: the button is off in `step-running`, so one click starts one move.
- The steps do not load: the `load-error` state. The line says that the move goes on, because a broken card must not look like a broken move.
- Slow network: the `loading` state stays until the steps arrive. The head shows at once, so the page does not jump when the body arrives.
- The end: the card stays in `all-done` until the person removes it. Then `removed` has no card and no way back, because the change is complete.
- Narrow screen: the steps come first, and the text of the current step comes below them.
- Folded card: the head still names the current step, so a person who hid the card sees the progress. A step that needs the person or that failed says so in the folded head.
- Keyboard and screen reader: each done step reads "done" after its name, and the step with a problem reads "needs your action". Each error line is an alert. After the move, the focus goes to the text of the card. After the removal, the focus goes to the page.
- Long step name: the name goes to a second line, and the mark stays at the first line.

## Notes

- The card answers 3 questions in one view: what is done, who acts now, and what the person gets next.
- The time of the current step is in the text, such as "2 to 3 weeks". A person who knows the wait does not ask the support team.
- The person can fold the card and cannot remove it before the last step. The change is not optional, so the card stays.
- The owner said that the pattern was not complete: it had no end state and no errors. So the sketch now has each end of a step: the provider works, the provider needs the person, the person acts, the action runs, the action fails, each step is done, and the card is removed. It also has the load of the steps and a load that fails.
- The buttons of the sketch work: the button of `your-step` goes through `step-running` to `all-done`, and "Remove this card" goes to `removed`. Hide and Show work in each state.
- Local components: `sketch-tooltip` is the filled one-line label above the info button. `sketch-button quiet` is the Hide button with no fill and no outline. `steps_alert` is the error line on a pale ground with a warning icon, with square corners. The glyphs `bank` and `arrow-to-bar` are the icons of the 2 things that come next.
- Drawn by the agent: each state other than `current-step` and `info-open`, and the narrow layout, because the capture has one picture of the card, at laptop width.
- Parts of the source that the sketch leaves out: the names of the source's partners and the text of its steps.
