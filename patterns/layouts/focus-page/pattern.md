# Focus page

Captured: 2026-12-02, recorded by an agent from the records of `data/new-item`, `pickers/method-choice` and `pickers/record-picker`. The agent read no new page.
Best for: the full page of one task, where a person sees only the task and one way out: a top line, a body, and a foot with Back and Next.
Platforms: all
Row opens: no rows.
Patterns: data/new-item#live-preview; data/new-item#steps; pickers/method-choice; pickers/record-picker
Related: `layouts/app-frame` is the frame that this page leaves. `settings/settings` is a different page that leaves the frame.

## Slots

- `top`: one line with the name of the product and a close button. Each page has it.
- `body`: one task. A pattern fills it, such as `data/new-item` or `pickers/method-choice`. Each page has it. It is one column in the centre of the page, or 2 halves. "Screen sizes" gives the width of the column. A body with steps has a side part, such as its list of steps.
- `foot` (optional): Back and Next at the bottom edge of the window. A body with steps has it. A body with one screen keeps its own send button, and the page has no foot.

The sketch draws each part of the body slot as a plain box with its name. The top line and the foot are real, because this layout owns them. The top line, the close button and the foot stay in their places, and only the body changes.

## Screen sizes

| Width | Body | Foot |
| --- | --- | --- |
| Below 600 px | The body takes the width of the screen. The side part is one row above it. | Back keeps its width, and the filled button takes the free width. |
| From 600 px | One column of 520 px in the centre. The side part is one row above it. | Back and Next start at the left edge of the column. |
| From 1000 px | One column of 560 px. The side part is a column of 240 px at its left. | Back and Next start at the left edge of the column, not of the side part. |
| From 1600 px | One column of 640 px. The side part is 280 px. | The same. |

- `no-foot`: below 600 px, the body fills the screen, and its send button stands at the bottom of the screen and takes its width. From 600 px, the body is a short block in the upper part of the page, and its send button stands below it at the left.
- `split-preview`: below 900 px, the page shows one half, and a switch in the top line chooses Form or Preview. From 900 px, the 2 halves stand side by side. From 1600 px, the half that asks keeps 720 px, and the half that shows takes the free width.

## States

- `with-foot-step`: the top line, the body as 2 plain boxes, and the foot with Back and Next. One box is the side part, and one box is the step. Next is the filled button and has a chevron. Opens on: the control that starts a task with steps.
- `with-foot-last-step`: the same page on the last step. The filled button names the action, such as "Create record", and it has no chevron. Opens on: Next on the step before the last.
- `no-foot-page`: the top line and the body. The body is 2 plain boxes: the screen, and its own send button. The page has no foot. Opens on: the control that starts a task with one screen.
- `split-preview-step`: the body has 2 halves. The half that asks is at the left. The half that shows is at the right, on a quiet ground. The foot stands below the half that asks. Below 900 px, the page shows one half, and a switch in the top line chooses it. Opens on: the control that starts a task with a live preview.
- `split-preview-last-step`: the same page on the last step. The filled button names the action. Opens on: Next on the step before the last.

## Transitions

- `step` to `last-step` of each variation, and back. Trigger: Next or Back. Moves: the body changes its step at once, and the foot keeps its place. The focus goes to the filled button of the new step. 0 ms, none. estimated. The body owns the motion of its own content. `data/new-item` has a measured value for it, in its variation steps.
- The close button leaves the task at once. 0 ms, none. estimated.
- In `split-preview`, below 900 px. Trigger: the switch in the top line. Moves: the other half shows at once. 0 ms, none. estimated.

## Hard cases

- Close with unsaved work: not seen. The close button leaves the task. A product asks before it drops the work of a person.
- First step: Back returns to the page before the task. It is not off.
- Last step: the filled button names the action, and it has no chevron.
- Long body: the body scrolls with the page, and the foot stays at the bottom edge of the window.
- Narrow screen: the body takes the full width, and the foot keeps Back and Next on one line. The page shows one of the 2 halves, and the switch keeps its place in the top line. A new step shows the half that asks.
- Wide screen: the column stops at 640 px, so a line of text stays short. The free width stays empty at both sides. Only the half that shows takes more width.
- Keyboard: Tab goes through the body and then to Back and Next. The close button is the first stop of the page. No record says what Escape does.
- Next that is off: the body says what is missing. A button that is off gives no reason.

## Variations

- `with-foot`: a person does a task of 2 or more steps, and goes between the steps with Back and Next. States: `with-foot-step`, `with-foot-last-step`. File: sketch.html.
- `no-foot`: a person does a task that has one screen, such as the choice of a method or of a record. States: `no-foot-page`. File: sketch-no-foot.html.
- `split-preview`: a person fills a form and sees the result change beside it, such as a document for a customer. States: `split-preview-step`, `split-preview-last-step`. File: sketch-split-preview.html.

The 3 scenario sentences are for the owner to confirm.

## Notes

- The page has no navigation. A person sees only the task and one way out, so the task has no competition.
- The foot shows only when the body has steps. A body with one screen keeps its own send button.
- The slot contract: a part in `body` owns its title, its fields and its motion. A part with steps gives the foot the name of its last action.
- In the variation `split-preview`, the foot stands below the half that asks. So Back and Next stay near the fields.
- The body keeps the states and the motion of its own pattern. This sketch plays none of it.
- The owner asked for a page for each screen size, and said that the variation no-foot looked strange. The widths, the side part, the send button box of no-foot and the switch of split-preview are the proposal of the agent. The record of `data/new-item` puts the preview below the form on a narrow screen. A switch keeps the preview one tap away, so the agent proposes it here.
- The owner chose the plain box for the body. An earlier record of this page drew 7 sample tasks in the body, and they are removed.
- Drawn by the agent: the label "Create record" of the last step, and the words of each plain box.
