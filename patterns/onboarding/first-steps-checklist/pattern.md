# First steps checklist

Captured: 2026-12-31, from a picture and a recording of the owner
Best for: the first tasks of a new workspace, in one card inside the app. The card lists a few steps. One step is open, with a note and its main button. A tick moves a step to a folded list of completed steps, and a ring with a count shows the progress until the workspace is ready.
Platforms: all
Row opens: in place. A press on the name of a step opens its note and its main button in the row, and the step that was open closes.
Layer: part
Patterns: none
Related: `onboarding/setup-steps-card` lists steps that wait for a provider over days or weeks. `onboarding/workspace-setup-steps` does the setup steps before the app, and this card continues the setup inside the app. `account/email-code-signup` signs in and creates the workspace that these steps continue.

## States

The source shows the states `default`, `checked`, `folded` and `complete`. The agent drew each other state.

- `default`: one card, 548 px wide at most. Its head has a progress ring, the title "Set up [Workspace]", the count "1 of 4 done" and the button "Hide" with an arrow up. Below a thin line are the 3 steps that are not done, each with an empty check box and its name. The first of them, "Invite your team", is open: it has a light ground, the grey note "Two teammates are waiting." and the small filled button "Send invites" with an arrow. The last row is "1 completed" with an arrow down. The quiet button "Reset" is below the card. Opens on: the first visit of the app after the workspace is made.
- `checked`: 2 steps are done. The count is "2 of 4 done", and the ring shows 2 of 4 parts. The next step, "Connect a repository", is open. The row "2 completed" is open, and it shows the 2 ticked steps: a filled box with a tick, and a grey name with a line through it. A ticked step has no note and no button. Opens on: a press on a check box, or the main button of a step, and then a press on the completed row.
- `folded`: the card shows only its head. The button reads "Show" with an arrow down. The ring and the count stay. Opens on: "Hide".
- `complete`: the title is "[Workspace] is ready", the count is "4 of 4 done", and the ring is a full circle with a tick. The list holds only the row "4 completed" with the 4 ticked steps. The filled button "Close checklist" is at the lower right. Opens on: the tick of the last step.
- `empty`: the workspace has no setup task. The count reads "No tasks", the ring is empty, and the card says "No setup tasks yet" and "An admin adds the first tasks. Check back later." The source does not show this state. Opens on: a workspace with no setup task.
- `loading`: the ring is empty, and grey bars are in the place of the title, the count and 3 step names. The boxes are pale and take no press. "Hide" works. The source does not show this state. Opens on: the card, while the steps load.
- `error`: the open step keeps its note. The bold line "Error: The invites were not sent. Check the addresses and try again." is directly above the button, and the button reads "Try again". The box stays empty and the count stays. The source does not show this state. Opens on: a main button whose action fails.
- `slow-network`: the main button reads "Sending…" with a spinner and takes no press. Directly below it is "Still working. Your progress is kept. You can keep using the page." Each other control works. The source does not show this state. Opens on: a main button whose action takes longer than usual.
- `long-text`: the title has 2 lines, a step name has up to 3 lines, and the note has 2 lines. The check box stays at the first line of its name, and "Hide" keeps its width. The source does not show this state. Opens on: long names, such as in a different language.
- `narrow`: the card is as wide as the screen, with less space around its head. In a wide window, the sketch draws this state in a frame with the width of a phone. The source does not show this state. Opens on: a screen that is narrower than 520 px.
- `focus`: the outline that the Tab key gives to a control, drawn on each control at one time: "Hide", each check box, each step name, the main button, the completed row and "Reset". The source does not show this state. Opens on: the Tab key.

## Transitions

Each value is estimated. The agent read the values from the live page by eye and from the recording, which has 10 frames each second.

- In `default`, a different step opens. Trigger: a press on the name of a step. Moves: the note and the main button of the step grow from no height and fade in (height, opacity). 300 ms, cubic-bezier(0.2, 0, 0, 1). estimated. The step that was open closes at once. A press on the name of the open step closes it.
- `default` to `checked`, the tick. Trigger: a press on a check box. Moves: the box fills and its tick grows from 60% (animation `fsc_pop`). 300 ms, cubic-bezier(0.2, 0, 0, 1). estimated. The name goes grey and gets its line (animation `fsc_grey`). 200 ms, ease-out. estimated. The arc of the ring grows to the new part (stroke-dasharray). 400 ms, cubic-bezier(0.2, 0, 0, 1). estimated. The count changes at once.
- `default` to `checked`, the fold. Trigger: none, 720 ms after the tick. Moves: the ticked row folds shut and fades (height, opacity). 360 ms, cubic-bezier(0.2, 0, 0, 1). estimated. The count of the completed row grows by 1 when the fold ends. If the ticked step was open, the note of the next step opens with the same values. If it was closed, no other step opens.
- The main button of a step. Trigger: a press on the button. Moves: a spinner takes the place of the arrow for 850 ms. estimated. The box stays empty and the count stays. Then the icon of the button is a tick, and the tick and the fold above run.
- `checked` to `default`, a tick that a person takes back. Trigger: a press on a ticked box in the completed list. Moves: the count and the title change at once, and the arc of the ring goes back with its 400 ms. The row folds shut and fades (height, opacity). 400 ms, cubic-bezier(0.2, 0, 0, 1). estimated. Then the step shows with the open steps, in the order of the steps, closed and with an empty box.
- `default` to `folded` and back, and the completed row. Trigger: a press on "Hide", "Show" or the completed row. Moves: the list shows and goes at once. 0 ms, none. estimated.
- The last tick, to `complete`. Moves: the title changes at once, and the tick shows in the ring when the arc is full. 0 ms, none. estimated.
- With reduced motion, each change shows at once, and the main button gives the tick with no wait.

## Hard cases

- A tick by accident: the ticked row stays in its place for 720 ms, and the completed list keeps each ticked step with its box. A press on that box takes the tick back.
- A main button that fails: the step stays open, the error line is directly above the button, and the button reads "Try again". The tick comes only after the action works.
- A slow action: the button says "Sending…" and takes no second press. The line below it says that the progress is kept, and the other steps stay in use.
- No task: the card says so, and it keeps "Hide".
- All steps done: the card does not go by itself. The person closes it with "Close checklist".
- A long step name: the name goes to more lines, and the box stays at the first line.
- Narrow screen: the card takes the width of the screen. No part goes below another part.
- Keyboard: each check box, each step name, the main button, "Hide" and the completed row take the Tab key. After a change, the focus stays on the control that had it. A step name says to a screen reader if its note is open.
- A screen reader gets "Mark done" or "Mark not done" with the name of the step for each box, and the error line as an alert.

## Notes

- The card answers one question: what is left to do before the workspace is ready.
- Only one step is open at a time, so the card shows one main button.
- A step has 2 ways to its tick. The main button does the task. The check box is for a task that the person did in another place.
- The ticked steps go to a folded list. The open list shows only what is left.
- "Hide" keeps the ring and the count in the head, so a person who folds the card still sees the progress.
- The button "Reset" is from the source, where it starts the demo again. In the sketch, it puts each step back to its start, and a toast says "Checklist reset".
- "Close checklist" shows a toast in the sketch. The sketch does not draw the app without the card.
- Sample words replace the names that only the source has: "[Workspace]" for the name of the workspace, "Two teammates" for the names of 2 people, and "Connect a repository" for the name of a code host.
- Local components: the progress ring is a local SVG with a track, an arc and a tick. The tick of a check box is a local mark on the kit check box. The spinner of the main button is a local ring with the kit class `sketch-spin`. The loading bars are `sketch-skeleton`.
- Parts of the source that the sketch leaves out: the grey ground of the demo page.
