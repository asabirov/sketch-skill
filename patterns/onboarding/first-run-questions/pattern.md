# First-run questions

Captured: 2026-12-18, recorded by an agent
Best for: a phone app that needs a few answers from a new person before its first screen can show that person's own content.
Platforms: mobile app
Row opens: no rows. The practice step holds one sample task, and it opens nothing.
Layer: page
Patterns: none
Related: `onboarding/workspace-setup-steps` is the setup of a team on each platform, with forms and a plan offer. `analytics/streak-counter` is the screen that can follow the last step.

## States

- `welcome`: the first screen. It shows a picture, a title, one line that says how many questions follow, and one button. Opens on: the first start of the app, or Back of `one-choice`.
- `one-choice`: a question with 4 answers. The person can pick one answer. No answer is picked, and no Continue button shows. A bar at the top shows Back and the progress, "Step 1 of 4". Opens on: the button of `welcome`. The source shows no Back control and no progress. The designer drew both.
- `one-choice-picked`: the same question with one answer filled and a Continue button. Opens on: tap on an answer, or Back of `many-choices`.
- `many-choices`: a question with 8 chips. The person can pick more than one chip. "Suggest for me" picks 3 chips. Continue is off until one chip is picked, and a line above the button gives the reason. Skip shows in the bar. Opens on: Continue of `one-choice-picked`, or Back of `permission`. The source shows Skip on one question only. The designer drew Skip on each step that the product can do without.
- `permission`: a card that asks for notifications before the system dialog, with "Allow notifications" and "Not now". Opens on: Continue or Skip of `many-choices`, or Back of `practice`.
- `practice`: a practice on one sample task. A hint line says what to do. No Continue button shows. Skip shows in the bar. Opens on: each button of `permission`, or tap on the checked box of `practice-done`.
- `practice-done`: the task is checked, the hint line says that the task is done, and a Continue button shows. Opens on: tap on the box of the task.
- `saving`: the app saves the answers. The button says "Saving" and is off. A line says that a slow network needs a moment. Back and Skip do not show. Opens on: Continue of `practice-done`, Skip of `practice`, or "Try again" of `error`. The source shows no saving state. The designer drew it for a slow network.
- `error`: the save failed. A line says that the answers are not saved and that they are still on the phone. "Try again" saves again. Opens on: a save that fails. The source shows no error state. The designer drew it.
- `ready`: the end screen. It shows the answers and one button that opens the app. Opens on: the end of the save.

## Transitions

- `welcome` to `one-choice`. Trigger: tap on the button. Moves: the question comes in from the right with `screen-push`. 470 ms, cubic-bezier(0.2, 0.8, 0.2, 1). estimated.
- `one-choice` to `one-choice-picked`. Trigger: tap on an answer. Moves: the fill of the answer and the Continue button. They show together, about 100 ms after the tap. This change has no duration. estimated.
- `one-choice-picked` to `many-choices`. Trigger: tap on Continue. Moves: the old step goes to the left and fades with `step-exit`. 400 ms, cubic-bezier(0.4, 0, 1, 1). Then the new step comes in from the right and settles with `step-enter`. 880 ms, cubic-bezier(0.05, 0.7, 0.1, 1), 440 ms after the tap. The change ends 1,320 ms after the tap. estimated.
- `many-choices` to `many-choices`. Trigger: tap on a chip. Moves: the `background-color` and the `color` of the chip. 300 ms, ease. estimated.
- `many-choices` to `permission`. Trigger: tap on Continue or Skip. Moves: the old step leaves with `step-exit`. 400 ms, cubic-bezier(0.4, 0, 1, 1). Then the card rises and fades in with `card-enter`. 130 ms, ease-out, 500 ms after the tap. estimated.
- `permission` to `practice`. Trigger: tap on "Allow notifications" or "Not now". Moves: `step-exit`, then `step-enter`, with the values of the step change. estimated.
- `practice` to `practice-done`. Trigger: tap on the box of the task. Moves: the box changes in less than 50 ms, with no duration. The old hint line fades out with `hint-out`. 200 ms, ease-in. Then the new line fades in with `hint-in`. 350 ms, ease-out, 200 ms after the tap. estimated.
- `practice-done` to `saving`. Trigger: tap on Continue. Moves: the label of the button. This change has no duration. estimated, the designer's choice.
- `saving` to `ready`. Trigger: the end of the save. Moves: `step-exit`, then `step-enter`, with the values of the step change. estimated.
- `saving` to `error`. Trigger: a save that fails. Moves: the hint line and the label of the button. This change has no duration. estimated, the designer's choice.
- Each step to the step before it. Trigger: tap on Back. Moves: the old step goes to the right and fades with `back-exit`. 400 ms, cubic-bezier(0.4, 0, 1, 1). Then the earlier step comes in from the left with `back-enter`. 880 ms, cubic-bezier(0.05, 0.7, 0.1, 1), 440 ms after the tap. estimated, the designer's choice: the values of the step change in the other direction.
- Each step change. Moves: the `width` of the fill of the progress. 300 ms, cubic-bezier(0, 0, 0.2, 1), 400 ms after the tap. estimated, the designer's choice.

## Hard cases

- Empty: Continue of `many-choices` is off while no chip is picked. Skip goes on without an answer, and `ready` then says "Not chosen".
- Error: `error` keeps each answer. The person does not answer again.
- Loading and slow network: `saving` shows from the tap until the save ends. The source shows no such state.
- Long text: a long answer wraps in its card. The chips wrap to more lines.
- Narrow screen: one column. The main button is at the bottom of the screen, in reach of the thumb.
- Wide screen: the column stays at most 440 px wide, in the centre.
- Back: each answer stays when the person goes back and comes again.
- Keyboard and screen reader: the progress has the name "Step N of 4". The heading takes the focus when a step changes.
- Hover and focus: each control has the hover and the focus ring of the kit.
- Reduced motion: the movement stops. The state changes stay.

## Notes

- One question on each screen keeps each choice small. The person always sees where they are and can go back.
- `ready` shows the answers. So the person sees what the questions were for.
- The practice uses a real task of the product. The person does the main action one time before the first screen.
- The card asks before the system dialog, because the system dialog shows only one time. After "Not now", the app can ask again later.
- The source has 19 steps before its first screen, with no progress and no Back control. The designer drew 4 steps, and added Back, the progress and Skip.
- The source asks for a rating, shows 2 plan offers and makes the person sign up before the first screen. These steps are not a part of this pattern. Do not copy them.
- The sketch leaves out these source parts: a message with falling items after the chips, a second practice that skips a task with a double tap, and 2 more chip steps.
- The step change of the source is slow: 1,320 ms. The designer compares each value with the design system before a product uses it.
- Local components: the bar with Back, the progress and Skip, the card that asks for notifications, and the practice task.
