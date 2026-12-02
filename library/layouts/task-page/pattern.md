# Task page

Captured: 2026-12-02, recorded by an agent from the records of `tasks/task-steps`, `tasks/task-form`, `tasks/form-with-live-preview`, `pickers/method-choice` and `pickers/record-picker`. The agent read no new page.
Best for: the full page of one task, where a person works from a top line through a body to a foot with Back and Next.
Row opens: no rows.
Related: `layouts/app-frame` is the frame that this page leaves. `tasks/task-form`, `tasks/task-steps`, `pickers/method-choice`, `tasks/form-with-live-preview` and `pickers/record-picker` fill the body. `settings/settings` is a different page that leaves the frame.

The page has a top line with the name of the product and a close button. The body is one of the 7 tasks. A foot with Back and Next stands at the bottom when the body has steps. The top line, the close button and the foot stay in their places, and only the body changes from one task to the next.

## States

- `task-form-short`: the body is `tasks/task-form` in the variation `short`. A title stands above 3 fields: Amount, From and To, and a switch for a date and a note. The foot has Back and Next. Opens on: the control that moves money between accounts.
- `task-form-groups`: the body is `tasks/task-form` in the variation `groups`. A title stands above 2 field groups: Profile and Address. The foot has Back and a filled button that names the action, "Create recipient". Opens on: the control that makes a recipient.
- `method-choice`: the body is `pickers/method-choice`. A title stands above a card for a bank transfer with its account facts, and a list of the other methods. The page has no foot, because this body has no steps. Opens on: the control that adds money.
- `record-picker`: the body is `pickers/record-picker` in the variation `page`. A title stands above a drop box, or a search field with the rows of the results below it. The page has no foot. Opens on: the control that pays a recipient.
- `task-steps`: the body is `tasks/task-steps`. A list of 3 steps stands at the left, and the content of the step stands beside it. The foot has Back and Next. On the last step Next names the action, "Send payment". Opens on: a body with steps.
- `live-preview-steps`: the body is `tasks/form-with-live-preview` in the variation `steps`, an invoice. The body splits in 2 halves: the form at the left and a preview of the invoice at the right. The foot has Back and Next. Opens on: the control that sets up an invoice.
- `live-preview-one-form`: the body is `tasks/form-with-live-preview` in the variation `one-form`, a card. The body splits in 2 halves: the form at the left and a preview of the card at the right. The page has no foot. Opens on: the control that makes a card.

## Transitions

- A change of the task shows at once. 0 ms, none. estimated.
- In a task with steps. Trigger: Next or Back. Moves: the body changes its step at once, and the foot keeps its place. 0 ms, none. estimated. The body owns the motion of its own content. `tasks/task-steps` has a measured value for it.
- The foot shows and hides at once when the body gains or loses steps. 0 ms, none. estimated.

## Hard cases

- Close with unsaved work: not seen. The close button leaves the task. A product asks before it drops the work of a person.
- First step: Back returns to the page before the task. It is not off.
- Last step: the filled button names the action, such as "Send payment", and it has no chevron.
- Long body: the body scrolls with the page, and the foot stays at the bottom edge of the window.
- Body in 2 halves: the 2 tasks with a live preview split the body in 2 halves. Then the foot stands below the half that asks.
- Narrow screen: the body takes the full width, and the foot keeps Back and Next on one line. The 2 halves of a live preview go one above the other.
- Keyboard: Tab goes through the body and then to Back and Next. The close button is the first stop of the page. No record says what Escape does.
- Next that is off: the body says what is missing. A button that is off gives no reason.

## Notes

- The page has no navigation. A person sees only the task and one way out, so the task has no competition.
- The foot shows only when the body has steps. A body with one screen keeps its own send button.
- Each of the 5 parts above drew its own top line and its own foot before. This layout is the one place for them.
- The body keeps the states and the motion of its own pattern. The title and the fields of each task are the sample content of that pattern.
- The foot reads the measured motion of the body from the record of its pattern. It plays none of it here.
- Drawn by the agent: the sample content of each task, such as "Move money between accounts" and "Pine Street Cafe".
