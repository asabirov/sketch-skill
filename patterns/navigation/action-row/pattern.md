# Action row with a More menu

Captured: 2026-11-25, recorded by an agent. An agent drew the phone states and the pages of the jobs on 2027-01-01, after two owner notes, a study of public phone apps and platform guidelines, and a design review. Each page of a job copies a library record.
Best for: the top of an overview page, where a person starts the most common jobs of the product without a menu.
Platforms: all
Row opens: no rows.
Patterns: navigation/action-menu#in-action-row; navigation/action-menu (state phone-sheet); pickers/record-picker#page; data/new-item#steps; data/new-item#form; pickers/method-choice; data/file-field; data/document-library; data/edit-dialog; data/record-page; analytics/dashboard-grid
Related: `analytics/summary-card` holds one direct action for one part of the product. `analytics/balance-card` is often the first card below this row.

## Scenarios

- Start the most common job with one click on the filled main action.
- Start a less common job from an outlined action.
- On a narrow screen, reach the actions that do not fit through More.
- Change the page, such as its cards, from the page action at the right end.
- On a phone, start a common job from the row under the balance, and reach the other jobs through More.

## States

Each job has one state on a wide screen and one state on a phone. The jobs, in one order everywhere: Send (the main action), Add money, Request, Transfer, Upload bill, Statements, Spend limits, Account details.

- `actions`: one filled main action, outlined actions that fit, More, and a page action at the right end. Opens on: the address of the page.
- `more-open`: in a narrower space, the row keeps the actions that fit. More holds the others in the same order. The menu is `navigation/action-menu#in-action-row`. Opens on: a click on More.
- `narrow`: at about 360 px, the row holds only the main action, More and the page action. Opens on: a narrow screen or a narrow column.
- `narrow-more`: More lists all the outlined actions. Opens on: a click on More in the `narrow` state.
- `send`, `send-amount`, `send-purpose`, `send-details`, `send-review`: the page of Send is `pickers/record-picker#page`, with its upload drop. The steps of `data/new-item#steps` follow: Amount, Purpose, Details and Review, with the list of steps at the left, a Back button and a Next button at the foot. Each step keeps each value that a person can edit when the person goes back, with Back in the header, with Back at the foot or with the list of steps. The Details step has a memo, a chip for each address that gets the receipt, a list of known addresses that opens from the chevron of that field, a check box, a closed group for bill details, an internal note, and the attachment field of `data/file-field`. The Review shows the dots loader, and then each current value. A value that the person removed shows as "None" or "No one". Its last button is "Send wire". Opens on: a click on Send, and then on Next or on a recipient.
- `add-money`: `pickers/method-choice`, a list of ways to bring money in, with copy buttons. Opens on: a click on Add money.
- `request`, `request-amount`: the same two pages as Send, with the wording of a request. The steps are Recipient and Amount, the person pays, the last button is "Request", and the upload drop is absent. Opens on: a click on Request.
- `transfer`: `data/new-item#form`, a short form with an amount and two accounts, with validation. Opens on: a click on Transfer.
- `upload-bill`, `upload-bill-uploading`, `upload-bill-failed`: the single field of `data/file-field`. The zone takes a file by a click on Choose the bill or by a drop, and checks its type and its size. A chosen file shows its row with a progress bar and a Cancel button. The finished row has Replace and Remove, and a failed row has Retry. A drag over the zone, or over the row, changes its look. Send the bill checks the field and then shows "Bill sent". Opens on: a click on Upload bill. `upload-bill-uploading` and `upload-bill-failed` open on their address, with the row already in that state.
- `statements`: `data/document-library`. Each row has a check box with a target of 44 px, and a click on the target selects the row. Opens on: a click on Statements.
- `spend-limits`: `data/edit-dialog`, a row with its value and an edit dialog. Opens on: a click on Spend limits.
- `account-details`: `data/record-page`, with copy and show buttons. Opens on: a click on Account details.
- `customize`, `customize-add`, `customize-settings`: `analytics/dashboard-grid` in its edit mode, with Card and Done at the top. Card, and the dashed card at the end, open the dialog of the library, with Apply and Cancel. Settings of a card opens its popover, with the size and Apply. A card moves by a drag of its title or by Alt with an arrow key. Remove takes a card off the page. Done returns to the overview. Opens on: a click on the page action. `customize-add` and `customize-settings` open on their address, with the dialog or the popover open, also in the page with the kit inlined. They stay open until the person acts.
- `phone-actions`: a whole phone screen that fills its frame. A title bar holds the name of the account. The balance comes next, then the row, then 5 recent records. The row has 4 slots of the same width: Send, Add money, Request and More. Each slot has a round icon with its name below. Opens on: the page of an account on a phone.
- `phone-more-open`: the sheet of `navigation/action-menu (state phone-sheet)` rises from the lower edge. The head is "More", with a Close button. Each other job is one row with an icon and a name. The page behind takes no input. Opens on: a tap on More.
- `phone-send`, `phone-send-amount`, `phone-send-purpose`, `phone-send-details`, `phone-send-review`, `phone-add-money`, `phone-request`, `phone-request-amount`, `phone-transfer`, `phone-upload-bill`, `phone-statements`, `phone-spend-limits`, `phone-account-details`: the same page as the wide state of the job, on a whole phone screen. A bar holds Back. Opens on: a tap on a slot, or on a row of the sheet.

## Transitions

- `actions` to `more-open`. Trigger: a click on More. Moves: nothing. The menu shows at once. measured.
- `actions` to `narrow`. Trigger: the width changes. Moves: nothing. The actions move into More at once. estimated.
- `narrow` to `narrow-more`. Trigger: a click on More. Moves: nothing. The menu shows at once. 0 ms. estimated.
- `actions` to the page of a job. Trigger: a click on an action, or on an item of More. Moves: nothing. The page replaces the overview at once. 0 ms. estimated. The focus goes to the first field of the page, or to its heading.
- The page of a job to `actions`. Trigger: a click on Back. Moves: nothing. The overview shows at once. 0 ms. estimated. On a page with steps, Back goes one step back first. The focus goes to the action that opened the page, or to More when that action sits in More.
- One step of Send or Request to the next. Trigger: a click on Next, on a recipient, or on a step of the list. Moves: the content of the step slides in with `transform`. 500 ms, cubic-bezier(0.32, 0.72, 0, 1). measured, as `data/new-item#steps`. Each step keeps the values of the person. The Review shows the loader first.
- `send-details` to the list of known addresses, and back. Trigger: a click on the chevron of the receipt field, and Escape or Done. Moves: the list fades in and out (opacity). 120 ms, cubic-bezier(0.23, 1, 0.32, 1). estimated from the kit popover. The list stays open while the person checks addresses, and each check changes the chips at once.
- `upload-bill` to `upload-bill-uploading`. Trigger: a file that passes the checks. Moves: the fill of the bar moves with `transform`, each step 300 ms, linear. measured, as `data/file-field`. A drag over the zone changes `border-color` and `background-color`. 150 ms. measured.
- `customize` to `customize-add`, or to `customize-settings`. Trigger: a click on Card, or on Settings of a card. Moves: the dialog shows at once. The popover shows in 120 ms, cubic-bezier(0.23, 1, 0.32, 1). estimated, as `analytics/dashboard-grid`. The cards change their places in 300 ms, cubic-bezier(0, 0, 0.2, 1). estimated.
- `phone-actions` to `phone-more-open`. Trigger: a tap on More. Moves: the sheet rises from the lower edge, 240 ms, with the motion of `navigation/action-menu (state phone-sheet)`. estimated, the designer's choice.
- `phone-actions` to the page of a job. Trigger: a tap on a slot. Moves: the new screen comes in from the right with the kit motion `move-in`. 500 ms. estimated, the designer's choice.
- `phone-more-open` to the page of a job. Trigger: a tap on a row of the sheet. Moves: the same `move-in`. 500 ms. estimated.
- `phone-more-open` to `phone-actions`. Trigger: a tap on Close, a tap beside the sheet, or Escape. Moves: nothing. The sheet goes at once. 0 ms. estimated. The focus goes to More.
- The phone page of a job to `phone-actions`. Trigger: a tap on Back in the header. Moves: nothing. 0 ms. estimated. On a page with steps, Back goes one step back first. The page always returns to `phone-actions`, also when the job came from the sheet. The focus goes to the control that opened the job, or to More when the job came from the sheet.
- The phone page of a job to `phone-more-open`, when the job came from the sheet. Trigger: the back button of the browser. Moves: nothing. 0 ms. estimated. The sheet shows again and the focus goes to its row of the job. A second use of the back button of the browser returns to `phone-actions`, with the focus on More. When the job came from a slot, the back button of the browser returns to `phone-actions`, with the focus on that slot.

## Hard cases

- Long labels: the row measures the real widths, so a long label moves more actions into More.
- One action only: the row shows no More.
- Translation: the order stays the same in More, so a person finds an action in the same place.
- Touch screen: each button, field, check box and icon button has a target of at least 44 px. Two targets stay smaller, as their library records draw them: Remove on a card of the library dialog is 32 px, and a chip of the receipt field is 32 px high.
- Narrow screen: the source shows only the main action and More at 390 px. The sketch uses the same rule at every width, not only on a phone.
- Phone app: the `phone-actions` state. The row sits directly under the thing that its actions change, such as the balance. Without that thing above it, the icons have no context.
- Number of slots: a phone row has at most 4 slots. With 4 jobs or fewer, each job has a slot, and the row shows no More. With more jobs, the 4th slot is More, and the row holds 3 jobs.
- A slot has its name below its icon, because 4 slots in one row have no room for a name beside the icon. A name is one or two short words. A longer name goes to 2 lines and the icons stay on one line. Do not cut a name with 3 dots.
- Small phone: at 320 px, the 4 slots keep one row. Each slot is at least 44 px wide and 44 px high. The round icon is 56 px.
- Frame size: each phone state fills its frame in width and in height, at 320, 390, 430 and 780 px. The screen never stays a small column at the top of a larger frame. The button of a form sits at the foot of the screen, at any height. The screen takes its size from the edges of the frame, not from a viewport unit such as `100dvh`. When a viewer zooms the page, a viewport unit gives a length that is not the height of the frame. The wider side space from 600 px comes from the width of the screen, not from the width of the viewport.
- Text size: the smallest text is 14 px. The names of the jobs are 14 px, the records are 16 px, and the title of the bar is 18 px.
- What More holds: the jobs that a person starts less often, in the same order as on the desktop. The main jobs never go into More.
- More as a sheet: a phone shows the other jobs as a sheet from the lower edge, not as a small menu. Each row has a target of at least 44 px. Close, Escape and a tap on the dim layer close it, and the focus goes back to More.
- Jobs that need input: a tap opens the page of a library record on a new screen with Back. A job that only shows a page does the same, with its own content. No job starts with one tap and no more input.
- The main button of a step names its result: "Next" while steps remain, and "Request" at the end of a request. Request never says "Send", because Send is a different job.
- The message of a button never covers that button. On a phone screen with a button at the foot, the message sits above the button.
- Slow network on a phone: the designer chose that the row stays in use while the balance loads, because the jobs do not need the balance to start. The capture shows no such state.
- Empty and error on a phone: the page shows `data/empty-state#plain` or an error in the place of the list. The row stays.
- One job only: the row shows one slot, with no More.
- Touch: a phone has no hover. Each slot gives a press feedback, as the kit does for a button.
- Screen reader: the row is a toolbar named "Quick actions". More says that it opens a dialog.
- Recent records: the list under the row is context. It is not part of this pattern. `analytics/balance-card` draws the balance, and `data/activity-timeline` draws a list of records.

## Notes

- Only the main action is filled, so the eye finds the main job first. The main action never goes into More.
- The row moves actions into More from the end. Put the actions in the order of use.
- The page action, such as Customize, is not a job. It stays apart, at the right end.
- Left out, because only the capture has them: the names of its own jobs and its icons.
- On a phone, the row holds the jobs that a person starts most often. The sheet of More holds the others.
- The study of public phone apps of banking, payments, travel, health and work, and of the platform rules, shows the same form. The jobs sit directly under the thing that they change. There are at most 4 of them, each with a short name, and the rest go into More. A page that has only one dominant job gets one button for it.
- Each phone state is a whole screen, so the designer can check the row in its context. The sketch shows no tile of people. The study does not support it as a part of the action row.
- Deviations from the library records, each a choice of the sketch: the list of known addresses and the attachment field of the Details step work here, while `data/new-item#steps` shows a message for both of them. The last button of the steps, "Send wire" or "Request", shows a toast, as the source does, because a payment is outside this pattern. The dashboard has its edit mode only. Its loading, error and detail states, and the page of a card detail, are outside this pattern, so the cards of the library dialog have no More details link. The header with the name of a product and its close button are absent. The filters of `data/document-library` are ported to work in the frame.
