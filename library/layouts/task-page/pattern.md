# Task page

Captured: 2026-12-02, recorded by an agent from the records of `tasks/task-steps`, `tasks/task-form`, `tasks/form-with-live-preview`, `pickers/method-choice` and `pickers/record-picker`. The agent read no new page.
Best for: the full page of one task, where a person works from a top line through a body to a foot with Back and Next.
Row opens: no rows.
Related: `layouts/app-frame` is the frame that this page leaves. `tasks/task-form`, `tasks/task-steps`, `pickers/method-choice`, `tasks/form-with-live-preview` and `pickers/record-picker` fill the body. `settings/settings` is a different page that leaves the frame.

## States

- `body`: the page takes the full window and has no side list and no top bar. The top line has the name of the product at the left and a close button at the right, with no line below it. The body is one column in the middle, with the title of the task above one region. The sketch draws that region as a plain box. The page has no foot, because this body has no steps. Opens on: the control that starts the task.
- `steps`: a foot stands at the bottom edge of the window, with a thin line above it. It has Back and Next at the left edge of the body column. Next is the filled button and has a chevron after its word. On the last step, the filled button names the action. Opens on: a body that has steps.
- `invalid`: the body is a real field with a thick frame and one error line below it. Next is off. The sketch draws the real field here, because the field of the body turns off the button of the foot. Opens on: a step whose fields are not complete.

## Transitions

- `body` to `steps`. Trigger: a body with steps fills the slot. Moves: the foot shows at once. 0 ms, none. estimated.
- In `steps`. Trigger: Next or Back. Moves: the body changes its step at once, and the foot keeps its place. 0 ms, none. estimated. The body owns the motion of its own content. `tasks/task-steps` has a measured value for it.
- `steps` to `invalid`, and back. Trigger: a field of the step becomes empty or wrong, or the person corrects it. Moves: Next turns off or on at once. 0 ms, none. estimated.

## Hard cases

- Close with unsaved work: not seen. The close button leaves the task. A product asks before it drops the work of a person.
- First step: Back returns to the page before the task. It is not off.
- Last step: the filled button names the action, such as "Send", and it has no chevron.
- Long body: the body scrolls with the page, and the foot stays at the bottom edge of the window.
- Body in 2 halves: a body such as `tasks/form-with-live-preview` takes the full width. Then the foot stands below the half that asks.
- Narrow screen: the body takes the full width, and the foot keeps Back and Next on one line.
- Keyboard: Tab goes through the body and then to Back and Next. The close button is the first stop of the page. No record says what Escape does.
- Next that is off: the body says what is missing. A button that is off gives no reason.

## Notes

- The page has no navigation. A person sees only the task and one way out, so the task has no competition.
- The foot shows only when the body has steps. A body with one screen keeps its own send button.
- The slot contract of the body is the state `invalid`. A part in the body that has this state can turn Next off.
- Each of the 5 parts above drew its own top line and its own foot before. This layout is the one place for them.
- Drawn by the agent: the title "Title of the task", the sample field of the state `invalid`, and the step count in the plain box.
