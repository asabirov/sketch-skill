# Action row with a More menu

Captured: 2026-11-25, recorded by an agent. An agent drew the phone states on 2027-01-01, after two owner notes, a study of public phone apps and platform guidelines, and a design review.
Best for: the top of an overview page, where a person starts the most common jobs of the product without a menu.
Platforms: all
Row opens: no rows.
Patterns: none
Related: `analytics/summary-card` holds one direct action for one part of the product. `analytics/balance-card` is often the first card below this row.

## Scenarios

- Start the most common job with one click on the filled main action.
- Start a less common job from an outlined action.
- On a narrow screen, reach the actions that do not fit through More.
- Change the page, such as its cards, from the page action at the right end.
- On a phone, start a common job from the row under the balance, and reach the other jobs through More.

## States

- `actions`: one filled main action, 4 outlined actions with an icon each, and a page action at the right end. Opens on: the address of the page.
- `more-open`: in a narrower space, the row keeps the actions that fit. More holds the others, in the same order. Opens on: a click on More.
- `narrow`: at about 360 px, the row holds only the main action, More and the page action. Opens on: a narrow screen or a narrow column.
- `narrow-more`: More lists all 4 outlined actions. Opens on: a click on More in the `narrow` state.
- `action-started`: the action opens its own page in the place of the overview, at every width. A bar holds Back and the name of the action. The page has a form with a field for the person or the account, an amount, one main button and a button Cancel. The form of Upload bill has a file zone in place of the two fields, and its main button is "Upload". Back or Cancel returns to the overview and puts the focus on the action that opened the page, or on More when that action sits in More. Opens on: a click on an action. The capture shows that the action opens its own form, and not where. The designer chose the page.
- `phone-actions`: a whole phone screen that fills its frame. A title bar holds the name of the account. The balance comes next, with its label. The row of actions follows it, and a list of 5 recent records closes the screen. The row has 4 slots of the same width: 3 actions and More. Each slot has a round icon with its name below it. No slot is filled, and the order shows the priority. Opens on: the page of an account on a phone. The capture shows only the row, with no page around it. The designer added the balance, the list and the 4 slots.
- `phone-more-open`: a sheet rises from the lower edge, over a dim page. It has a title, "More", and a Close button. Each other job is one row: an icon in a box, a name, one quiet line of help and a chevron. The page behind the sheet takes no input. Opens on: a tap on More. The capture shows no such state. The designer drew it.
- `phone-action-started`: the screen of a job that needs input replaces the page. A bar holds Back and the name of the job. Add money asks for the account that the money comes from. Send and Request ask for a person. Each screen has an amount, with one line of help under it, and one full-width button at the foot. The button names its result in one verb or in a verb with its object, such as "Review" or "Send request". Request never says "Send" alone, because Send is the name of a different job. Opens on: a tap on an action. The capture shows no such state. The designer drew it.
- `phone-page-started`: the screen of a job from the sheet replaces the page. Statements lists the months, each with a download. Spend limits has one field with the current limit and a button at the foot. Account details lists each value with a Copy button. Opens on: a tap on a row of the sheet. The capture shows no such state. The designer drew it.

## Transitions

- `actions` to `more-open`. Trigger: a click on More. Moves: nothing. The menu shows at once. measured.
- `actions` to `narrow`. Trigger: the width changes. Moves: nothing. The actions move into More at once. estimated.
- `narrow` to `narrow-more`. Trigger: a click on More. Moves: nothing. The menu shows at once. 0 ms. estimated.
- `actions` to `action-started`. Trigger: a click on an action, or on an item of More. Moves: nothing. The page of the action replaces the overview at once. 0 ms. estimated. The focus goes to the first field of the form.
- `phone-actions` to `phone-more-open`. Trigger: a tap on More. Moves: the dim layer and the sheet fade in with the kit motion `open`. 120 ms. estimated, the designer's choice. The capture shows no such move.
- `action-started` to `actions`. Trigger: a click on Back or Cancel. Moves: nothing. The overview shows at once. 0 ms. estimated. The focus goes to the action that opened the page, or to More when that action sits in More.
- `phone-more-open` to `phone-actions`. Trigger: a tap on Close, a tap on the dim layer, or Escape. Moves: nothing. The sheet goes at once. 0 ms. estimated.
- `phone-actions` to `phone-action-started`. Trigger: a tap on an action. Moves: the new screen comes in from the right edge with the kit motion `move-in`. 500 ms. estimated, the designer's choice.
- `phone-more-open` to `phone-page-started`. Trigger: a tap on a row of the sheet. Moves: the new screen comes in with the kit motion `move-in`. 500 ms. estimated, the designer's choice.
- `phone-action-started` and `phone-page-started` to `phone-actions`. Trigger: a tap on Back. Moves: nothing. The page shows at once, with the sheet closed. 0 ms. estimated. The focus goes back to the action that started the job, or to More when the job came from the sheet.

## Hard cases

- Long labels: the row measures the real widths, so a long label moves more actions into More.
- One action only: the row shows no More.
- Translation: the order stays the same in More, so a person finds an action in the same place.
- Touch screen: each button, field and icon button has a target of at least 44 px.
- Narrow screen: the source shows only the main action and More at 390 px. The sketch uses the same rule at every width, not only on a phone.
- Phone app: the `phone-actions` state. The row sits directly under the thing that its actions change, such as the balance. Without that thing above it, the icons have no context.
- Number of slots: a phone row has at most 4 slots. With 4 jobs or fewer, each job has a slot, and the row shows no More. With more jobs, the 4th slot is More, and the row holds 3 jobs.
- A slot has its name below its icon, because 4 slots in one row have no room for a name beside the icon. A name is one or two short words. A longer name goes to 2 lines and the icons stay on one line. Do not cut a name with 3 dots.
- Small phone: at 320 px, the 4 slots keep one row. Each slot is at least 44 px wide and 44 px high. The round icon is 56 px.
- Frame size: each phone state fills its frame in width and in height, at 320, 390, 430 and 780 px. The screen never stays a small column at the top of a larger frame. The button of a form sits at the foot of the screen, at any height. The screen takes its size from the edges of the frame, not from a viewport unit such as `100dvh`. When a viewer zooms the page, a viewport unit gives a length that is not the height of the frame. The wider side space from 600 px comes from the width of the screen, not from the width of the viewport.
- Text size: the smallest text is 14 px. The names of the jobs are 14 px, the records are 16 px, and the title of the bar is 18 px.
- What More holds: the jobs that a person starts less often, in the same order as on the desktop. The main jobs never go into More.
- More as a sheet: a phone shows the other jobs as a sheet from the lower edge, not as a small menu. Each row has one line of help and a target of at least 44 px. Close, Escape and a tap on the dim layer close it, and the focus goes back to More.
- Jobs that need input: a tap opens the form on a new screen with Back. A job that only shows a page does the same, with its own content, not a line of text. No job starts with one tap and no more input.
- The main button of a form is one verb, or a verb with its object, such as "Review" or "Send request". The title of the screen already names the job, and the button never uses the name of another job. The field of a job asks for what the job needs: an account for Add money, a person for Send and Request.
- The message of a button never covers that button. On a phone screen with a button at the foot, the message sits above the button.
- Slow network on a phone: the designer chose that the row stays in use while the balance loads, because the jobs do not need the balance to start. The capture shows no such state.
- Empty and error on a phone: the page shows `data/empty-state` or an error in the place of the list. The row stays.
- One job only: the row shows one slot, with no More.
- Touch: a phone has no hover. Each slot gives a press feedback, as the kit does for a button.
- Screen reader: the row is a toolbar named "Quick actions". More says that it opens a dialog.
- Recent records: the list under the row is context. It is not part of this pattern. `analytics/balance-card` draws the balance, and `data/activity-timeline` draws a list of records.

## Notes

- Only the main action is filled, so the eye finds the main job first. The main action never goes into More.
- The row moves actions into More from the end. Put the actions in the order of use.
- The page action, such as Customize, is not a job. It stays apart, at the right end.
- Left out, because only the capture has them: the names of its own jobs and its icons.
- On a phone, the row holds the jobs that a person starts most often. The sheet of More holds the others, each with a line of help, because the help has no room in the row.
- The study of public phone apps of banking, payments, travel, health and work, and of the platform rules, shows the same form. The jobs sit directly under the thing that they change. There are at most 4 of them, each with a short name, and the rest go into More. A page that has only one dominant job gets one button for it.
- Each phone state is a whole screen, so the designer can check the row in its context. The sketch shows no tile of people. The study does not support it as a part of the action row.
