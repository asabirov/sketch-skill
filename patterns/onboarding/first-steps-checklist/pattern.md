# First steps checklist

Captured: 2026-12-05, recorded by an agent
Best for: the first tasks a new workspace does inside the app, where a card in the sidebar lists a few steps that each open in their own dialog, and the card counts what is done until the workspace is set up.
Platforms: all
Row opens: no rows. Each task is one button, and the first task opens its own dialog over the card.
Patterns: layouts/app-frame; navigation/side-list; navigation/top-bar
Related: `account/live-preview-signup` collects the sign-up details and takes the first steps, and `account/email-code-signup` signs in and creates the workspace that these steps continue. `onboarding/workspace-setup-steps` does the setup steps before the app, and this card continues the setup inside the app. `onboarding/setup-steps-card` lists steps that wait for a provider over days or weeks.

## States

- `first-task`: a card at the foot of the sidebar of the app. Its head has a progress mark, the words "First steps", the count of tasks left, and a fold button. The body lists 4 tasks: make the first item, invite a teammate, connect a tool, and get the phone app. The first task opens its own dialog; the other tasks run in the built app and show a toast. Opens on: the app, after the workspace is set up.
- `task-dialog`: a dialog over the card. Its heading is "New [item]", where [item] is the product's word for its first container, such as a space, a project, a board or a channel. The dialog has a name field, an optional description, and Cancel and Create. Opens on: the first task.
- `task-dialog-error`: the same dialog, with the error "Enter a name for the space." and the name field marked invalid. The error keeps the dialog open. Opens on: Create with an empty name.
- `task-done`: the card with the first task done: a tick, a line through the words, and the count down by one. The progress mark fills by one part. Opens on: Create with a name, or the other tasks in the built app.
- `folded`: the card folded to its head. The head keeps the progress mark, the count and the fold button, now pointing down. Opens on: the fold button.
- `all-done`: the card with all 4 tasks done, the count at "All 4 tasks are done", and a "Hide the checklist" button. Opens on: the last task.
- `removed`: the app without the card, and a toast that says the card is removed. This is the end of the pattern. Opens on: "Hide the checklist".

The card is the same in every state; each state changes only its parts. The dialog and the error states show the card under them. The sketch draws the states `task-dialog-error`, `folded`, `all-done` and `removed` from the same card, because the capture has one picture of the first task.

## Transitions

- The name field focus: border-color and box-shadow 80 ms ease-out.
- A done task: the tick pops in (check-pop 240 ms linear), the old progress mark fades out (mark-fade-out 200 ms linear), and the new progress mark grows (mark-grow 240 ms linear, 80 ms delay). The task box fills 160 ms cubic-bezier(0.36, 0.19, 0.29, 1).
- The fold and the removal show at once, with no motion. The dialog is a native dialog and shows at once.

## Hard cases

- Narrow screen: the card stands above the page, and the tasks list in one column.
- Medium screen: the tasks list in 2 columns.
- Wide screen: the card stands at the foot of the sidebar, and the page is to its right.
- A task done: the task is no longer a control. It keeps its place, with a tick and a line through its words.
- A name that is empty: the dialog shows the error and marks the field invalid. The error goes when the person writes a name.
- The last task done: the card shows "Hide the checklist", and the person removes it. The end is `removed`, with no way back.
- Keyboard: Escape or a click on the backdrop closes the dialog and gives the focus back to the first task. A done task reads as done.
- A long task name: the name goes to a second line, and the tick stays at the first line.

## Notes

- The card answers one question: what is left to do before the workspace is ready.
- The first task opens its own dialog, so the person does the one task the product must guide. The other tasks open their own dialogs in the built app.
- The progress mark is a circle that fills by one part for each done task, so the person sees the count without reading it.
- The fold keeps the count in the head, so a person who folds the card still sees the progress.
- The heading "New [item]" is a placeholder. The product's word for its first container replaces [item]. The sample content uses "space" as that word.
- Local components: `sketch-motion` is not used; the reward motion is local keyframes. The progress mark is a local circle with two shared parts.
