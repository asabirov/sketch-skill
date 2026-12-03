# Focus page

Captured: 2026-12-02, recorded by an agent from the records of `tasks/task-steps`, `tasks/task-form`, `tasks/form-with-live-preview`, `pickers/method-choice` and `pickers/record-picker`. The agent read no new page.
Best for: the full page of one task, where a person sees only the task and one way out: a top line, a body, and a foot with Back and Next.
Row opens: no rows.
Related: `layouts/app-frame` is the frame that this page leaves. `tasks/task-form`, `tasks/task-steps`, `pickers/method-choice`, `pickers/record-picker` and `tasks/form-with-live-preview` fill the body slot. `settings/settings` is a different page that leaves the frame.

## Slots

- `top`: one line with the name of the product and a close button. Each page has it.
- `body`: one task. A pattern fills it, such as `tasks/task-steps` or `pickers/method-choice`. Each page has it. It is one column of 520 px in the centre of the page, or 2 halves.
- `foot` (optional): Back and Next at the bottom edge of the window. A body with steps has it. A body with one screen keeps its own send button, and the page has no foot.

The sketch draws the body slot as a plain box with its name. The top line and the foot are real, because this layout owns them. The top line, the close button and the foot stay in their places, and only the body changes.

## States

- `with-foot-step`: the top line, the body as a plain box, and the foot with Back and Next. Next is the filled button and has a chevron. Opens on: the control that starts a task with steps.
- `with-foot-last-step`: the same page on the last step. The filled button names the action, such as "Create record", and it has no chevron. Opens on: Next on the step before the last.
- `no-foot-page`: the top line and the body. The page has no foot. Opens on: the control that starts a task with one screen.
- `split-preview-step`: the body has 2 halves. The half that asks is at the left. The half that shows is at the right, on a quiet ground. The foot stands below the half that asks. Below 900 px, the half that shows stands below the half that asks. Opens on: the control that starts a task with a live preview.
- `split-preview-last-step`: the same page on the last step. The filled button names the action. Opens on: Next on the step before the last.

## Transitions

- `step` to `last-step` of each variation, and back. Trigger: Next or Back. Moves: the body changes its step at once, and the foot keeps its place. The focus goes to the filled button of the new step. 0 ms, none. estimated. The body owns the motion of its own content. `tasks/task-steps` has a measured value for it.
- The close button leaves the task at once. 0 ms, none. estimated.

## Hard cases

- Close with unsaved work: not seen. The close button leaves the task. A product asks before it drops the work of a person.
- First step: Back returns to the page before the task. It is not off.
- Last step: the filled button names the action, and it has no chevron.
- Long body: the body scrolls with the page, and the foot stays at the bottom edge of the window.
- Narrow screen: the body takes the full width, and the foot keeps Back and Next on one line. The 2 halves go one above the other.
- Keyboard: Tab goes through the body and then to Back and Next. The close button is the first stop of the page. No record says what Escape does.
- Next that is off: the body says what is missing. A button that is off gives no reason.

## Variations

- `with-foot`: a person does a task of 2 or more steps, and goes between the steps with Back and Next. States: `with-foot-step`, `with-foot-last-step`.
- `no-foot`: a person does a task that has one screen, such as the choice of a method or of a record. States: `no-foot-page`.
- `split-preview`: a person fills a form and sees the result change beside it, such as a document for a customer. States: `split-preview-step`, `split-preview-last-step`.

The 3 scenario sentences are for the owner to confirm.

## Notes

- The page has no navigation. A person sees only the task and one way out, so the task has no competition.
- The foot shows only when the body has steps. A body with one screen keeps its own send button.
- The slot contract: a part in `body` owns its title, its fields and its motion. A part with steps gives the foot the name of its last action.
- In the variation `split-preview`, the foot stands below the half that asks. So Back and Next stay near the fields.
- The body keeps the states and the motion of its own pattern. This sketch plays none of it.
- The owner chose the plain box for the body. An earlier record of this page drew 7 sample tasks in the body, and they are removed.
- Drawn by the agent: the label "Create record" of the last step, and the words of each plain box.
