# Filterable list

Captured: 2026-12-01, recorded by an agent
Best for: a list that a person narrows with filters, puts in groups and sorts, such as the page of a business tool with each action that waits for this person: an approval, a missing receipt or a document to sign, each with its due date. The variation fixed-groups is a list of tickets in groups by who must act next. The variation stage-tabs is an inbox with one tab for each stage of a record, such as a bill.
Row opens: on the record's own page. The row opens the list page of the records that the task is about, with a filter for these records.
Related: `notifications/updates-panel` lists the news of the product, and no item of it asks for an action. Each row of this list is an action with a due date, and it stays until the action is done. `layouts/app-frame` holds the link of this page and its count. `data/table-cell-edit` with `data/filter-bar` is a page that a row opens. `analytics/report-controls` is the bar of filters above a report, with a date range.

## The need and the case

The owner asked if this pattern covers the need and the case. The agent compared the 2 with the sketch.

| | What it is | What the sketch has for it |
| --- | --- | --- |
| The need | A person has a list that is too long or too mixed to read from top to bottom. The person narrows it to the records that matter now, and sees that it is narrowed. | 3 filters, a group button and a sort button in one line. The states `filtered` and `no-match` show a set filter: the count in the button, the line with the count of the tasks that stay, and "Clear filters". |
| The case | The tasks that wait for one person in a business tool. | The rows with a kind, a due date and a badge. The states `done`, `side-count`, `row-opens` and `empty`. |

Before this review, the sketch had the controls of the need and no state with a set filter. A filter worked only in place, it had no way to clear each filter in one action, and no state showed a list with no match. These 3 parts are now in the sketch.

The pattern does not cover a search by text and a saved set of filters. `data/filter-bar` has the filter buttons of a table, and `data/table-view-menus` has the saved views.

## Variations

Each variation is for the owner to confirm.

- `flat`: the states `list`, `row-hover`, `filtered`, `no-match` and the 5 menu states. One list in the order of the sort button, with no heading. It is better when a person has fewer than about 10 tasks, because the person sees the most urgent task first. File: sketch.html.
- `grouped`: the state `grouped`. One heading for each kind or each area. It is better when a person has many tasks and does the tasks of one kind in one sitting, such as all receipts. File: sketch-grouped.html.

### `fixed-groups` — Ticket list by turn
File: sketch-fixed-groups.html

Best for: a customer portal of a support team, where a customer sees each ticket of the account in groups by who must act next.

Row opens: in a pane. The pane pushes the list to the left. `data/list-with-pane` draws the pane.

Related: `data/list-with-pane` is the pane that a row opens. `navigation/action-menu` is the button at the right end of the tool line. `data/filter-bar` draws a line of filter buttons. `data/kanban` shows groups of records as columns of cards. `data/table-view-menus` groups a table by a field that the person chooses. `data/table-pager` draws the foot of a long table. `data/empty-state` is the page before the first record.

#### States

- `fixed-groups-list`: the list with its 3 groups open. A top line has the logo and the avatar of the customer. 3 tabs follow: the tickets, the tasks and the members. A tool line has the filters at the left, and a search button and the new-ticket button at the right. One table follows. Each group starts with a group row: a glyph, the name of the group, the count in brackets, and a chevron at the right end. The groups are "On the team", "On you" and "Closed". A ticket row has the number, the requester with an avatar, the title, 2 tags and the age. Opens on: the address of the portal.
- `fixed-groups-group-folded`: the rows of the first group are hidden. Its group row stays, with the count. Opens on: a click on a group row.
- `fixed-groups-row-open`: one row has an outline. The pane has the right 74% of the window. The list keeps the left 26%, and the window cuts its right part. Opens on: a click on a ticket row.

#### Transitions

- `fixed-groups-list` to `fixed-groups-row-open`. Trigger: a click on a ticket row. Moves: the outline of the row shows at once, in the same video frame as the click. estimated from the video. The motion of the pane is a part of `data/list-with-pane`.
- `fixed-groups-row-open` to `fixed-groups-list`. Trigger: the close button of the pane, or Escape. Moves: nothing. The list is back at once, in 2 video frames or less. estimated from the video.
- `fixed-groups-list` to `fixed-groups-group-folded`. Trigger: a click on a group row. Moves: nothing in the sketch. The capture did not fold a group, so the source value is not known.
- `transitions.json` is empty, because the sketch plays no motion.

#### Hard cases

- A group with no ticket: the group row stays and shows the count 0. The source shows "Closed (0)" this way.
- No ticket in each group: the capture does not show it. Use `data/empty-state`.
- Many closed tickets: the capture does not show it. A fold of the group "Closed" keeps the 2 other groups near the top. `data/table-pager` draws a foot for a long table.
- Long title: the title cell wraps. The other cells keep their place.
- Tickets of other people of the same account: the column of the requester tells them apart.
- Narrow screen: the video is 1920 px wide, so the source is not known. Below 600 px the sketch shows each ticket as a small block, with no head row. Below 1000 px the pane takes the place of the list.

#### Notes

- The groups say whose turn it is, in the words of the customer. They do not show the status names of the team. A customer sees at once which tickets wait for an answer of the customer.
- The order of the groups is fixed: the team, the customer, closed. The order is the same when a group is empty.
- Drawn by the agent, because one ink cannot show 2 colours. The 2 open groups of the source have the same glyph in 2 colours. The sketch gives each group its own glyph: a clock, a reply arrow and a check in a circle.
- Drawn by the agent, because the capture did not press these controls: the fold of a group, the change of the order at the head "Created", and the layout below 1000 px. The source shows a chevron on each group row and an arrow in the head "Created".
- The capture did not press the avatar and the search button. In the sketch, each shows a short message.
- Parts of other patterns are plain boxes: the filters (`data/filter-bar`), the new-ticket button (`navigation/action-menu`) and the pane (`data/list-with-pane`).
- Left out, because only the source has it: the foot line with the logo of the vendor.
- Local components: none. Glyphs: `arrow-down`, `clock`, `reply`, `check-circle`.

### `stage-tabs` — Bill inbox with stage tabs
File: sketch-stage-tabs.html

Scenario: a person collects the bills of the business in one inbox, and each tab shows the bills of one stage. This sentence is for the owner to confirm.

Best for: a business that gets bills from suppliers, where a person collects the bills in one place and moves each bill from received to approved, scheduled and paid.

Row opens: on the record's own page. The source shows no bill, so this value is the designer's choice.

Related: `data/document-match` puts an uploaded document beside the record that it becomes. `pickers/record-picker` starts a payment with no bill. `data/table-cell-edit` lists the payments after they leave.

#### States

- `stage-tabs-inbox-empty`: the title with 2 buttons: a quiet Send money and Upload bill with an outline. 4 tabs name the stages of a bill: inbox, needs approval, scheduled and paid. At the right end of the tabs, a chip with an envelope glyph shows the e-mail address of the inbox, and an icon button with a gear opens the settings of the inbox. The pointer or the keyboard focus on the gear shows its name in a tooltip below the gear. The table shows its head and a message in the middle: the inbox is empty, and a bill arrives by a drop on the page or by e-mail to the address of the inbox. Opens on: the payments item of the main menu.
- `stage-tabs-upload-open`: a popover below Upload bill with 2 parts. The first part gives the e-mail address of the inbox with a copy button. The second part is a drop zone that names the file types. Opens on: a click on Upload bill.
- `stage-tabs-bills`: the inbox has 3 bills. Each row has a check box, the due date, a status, the recipient, the amount, the invoice number and the date of the last change. One bill is overdue, and one bill is still read by the product. The source shows no bill, so the sketch draws this state. Opens on: an upload or a forwarded e-mail.

#### Transitions

- `stage-tabs-inbox-empty` to `stage-tabs-upload-open`. Trigger: a click on Upload bill. Moves: nothing. The popover shows at once. measured. The recorder read no transition on the popover.
- `stage-tabs-inbox-empty` to `stage-tabs-bills`. Trigger: an upload. Moves: the row shows at once. estimated.
- `transitions.json` has no record for this variation, because the sketch plays no motion.

#### Hard cases

- A bill that the product cannot read: the row keeps the file name in place of the recipient, with a status that asks for a check by a person.
- An overdue bill: the status says Overdue, and the due date stays in the first column.
- A file of a wrong type: the drop zone names the allowed types before the person chooses.
- Many bills: the check boxes select bills for one action, as `data/bulk-action-bar` shows.
- Narrow screen: at 390 px each bill is 2 lines, and the tabs scroll sideways.

#### Notes

- The kit makes the chosen tab bold, and then the next tabs move. This sketch keeps one weight for each tab and makes the other tabs muted, so no tab moves.
- The tabs are the stages of a bill in order. A bill moves from left to right, and a person sees where the work waits.
- The empty table says how a bill arrives, in the place where the bills will show.
- An e-mail address for the inbox lets a supplier or a colleague send a bill with no sign-in.
- The upload and the address sit in one popover, so one button answers "how do I add a bill".
- The page has no filled button. Upload bill has an outline, and Send money is quiet, because it starts a different task.
- New components in this sketch: `sketch-button quiet` and `sketch-tooltip`. New glyphs: `mail` and `gear`.
- The settings icon of the kit looks like a sun. The gear glyph and the tooltip make the settings button clear. The capture did not point at the button, so the words of the tooltip are drawn.
- The capture did not click the address chip or the settings button. Each shows only a message in the sketch.
- Left out, because only the source has them: the placeholder rows with a blur behind the empty message, and the New badge of the first tab.

## States

- `list`: the title, then one line of 5 buttons. The status, the area and the kind are at the left. The group button and the sort button are at the right, each with an icon before its value. Each button shows its value and an arrow down. Each row has a small icon for the kind, the action, what the task is about, and the due date at the right end. A row can have a small badge before the date, such as "Expires in 12 days". Opens on: the Tasks link of the side list.
- `status-menu`: a menu below the status button with "To do" and "Done". The current choice has a check mark. The arrow of the button points up. Opens on: a click on the status button.
- `area-menu`: a menu with one check box for each area of the product, 5 in the source. No box is ticked at the start. Opens on: a click on the area button.
- `kind-menu`: a menu with one check box for each kind of task, 8 in the source. Opens on: a click on the kind button.
- `group-menu`: a menu with "Kind", "Area", "Urgency" and "None". "Urgency" has the check mark at the start. Opens on: a click on the group button.
- `sort-menu`: a menu with "Due: Soonest first", "Due: Latest first", "Received: New to old" and "Received: Old to new". The first has the check mark at the start. Opens on: a click on the sort button.
- `row-hover`: the row has a wash and a thin frame. The word "View" with an arrow stands in the place of the due date. Opens on: the pointer on a row. The sketch shows the same on keyboard focus, which the capture does not show.
- `row-opens`: the list page of the records that the task is about, with a filter for these records. The page of tasks goes. Opens on: a click on a row.
- `done`: only the status button stays in the line, with the value "Done". 2 arrow buttons for the pages stand at the right end, and both are off. A table has the columns "Description", "Received", "Completed on" and "Completed by". Each row starts with the icon of its kind. Opens on: "Done" in the status menu.
- `side-count`: the link "Tasks" of the side list has the count of the tasks to do at its right end. Opens on: each page of the product, while a task waits.
- `grouped`: the same rows below one heading for each kind. Drawn by the agent, because the capture opened the group menu and chose no value. The source shows no such state. Opens on: "Kind" or "Area" in the group menu.
- `filtered`: one box of the kind menu is ticked. The kind button shows "Kind (1)". A line above the rows gives the count of the tasks that stay, such as "2 of 5 tasks", and a text button "Clear filters". The list shows only the tasks of that kind. Drawn by the agent, because the capture ticked no box. Opens on: a ticked box in the area menu or the kind menu.
- `no-match`: the same line says that no task fits the filters, with "Clear filters". No row shows, and the 5 buttons stay. Drawn by the agent. Opens on: a set of ticked boxes that no task has.
- `empty`: one line says that no task waits, and one line says when a task shows. The buttons go, because there is nothing to filter. Drawn by the agent, because the source shows no such state. Opens on: the last task done, or a new member.

## Transitions

- `list` to `status-menu`, `area-menu`, `kind-menu`, `group-menu` or `sort-menu`, and back. Trigger: a click on the button, Escape, or a click outside the menu. Moves: the arrow of the button turns to point up (transform). 200 ms, cubic-bezier(0.35, 0, 0.25, 1). measured. The same value plays when the menu closes. The menu shows and goes at once. 0 ms, none. estimated. The recorder read no transition on the menu.
- `status-menu` to `done`. Trigger: "Done" in the menu. Moves: the table takes the place of the rows at once. 0 ms, none. estimated. The arrow of the button turns back with the measured value of the line above. The sketch changes the full page at this step, so it does not play this turn.
- `list` to `row-hover`. Trigger: the pointer on a row. Moves: the wash, the frame and the word "View" show at once. 0 ms, none. estimated. The record has no step with the pointer on a row.
- `list` to `row-opens`. Trigger: a click on a row. Moves: nothing. The new page takes the place of this page. 0 ms, none. estimated. The record of this step has only the motions of the new page.
- `list` to `filtered` or `no-match`. Trigger: a ticked box in the area menu or the kind menu. Moves: the rows change at once, and the line with the count shows above them at once. 0 ms, none. estimated. The menu stays open, so the person ticks more boxes.
- `filtered` or `no-match` to `list`. Trigger: "Clear filters". Moves: each row shows again, and the line goes at once. 0 ms, none. estimated. The focus goes to the area button, because the button "Clear filters" goes.
- `list` to `grouped`, and a choice in the area menu, the kind menu or the sort menu. Moves: the rows change at once. 0 ms, none. estimated. Drawn by the agent, because the capture chose no value.

The capture read each measured value from the page with a getAnimations recorder. The record of the step that opens the page of tasks has 3 more values, on the link of the side list. Its wash, its icon and its text change in 160 ms, ease-out. They belong to `layouts/app-frame`.

## Hard cases

- One task: the page looks the same with one row. The source shows the list with 2 rows.
- Overdue task: the source shows only the date, also for a date that is past. The words "Overdue" and "Due" before the date are the choice of the agent.
- No due date: not known. The sketch says "No due date" in the place of the date, so each row ends at the same edge.
- Long text: the text about the task is cut after one line in the list and in the table of done tasks.
- No task fits the filters: the state `no-match`. The capture ticked no box, so the source is not known. The line says so in the place of the rows, with "Clear filters", and the buttons stay.
- A filter that the person forgot: the count in the button and the line above the rows stay while a filter is set. So a short list never looks like the full list.
- A filter and a group: the headings of the groups with no task go. The line counts the tasks of each group together.
- Many done tasks: the 2 arrow buttons change the page of the table. The source shows 14 rows with both arrows off, so the size of a page is not known.
- An old task: the table shows a date of an earlier year with its year.
- How the count changes: not known. The capture completed no task, because that changes the data of the account.
- Narrow screen: the capture has no narrow picture. Drawn by the agent: the group button and the sort button go below the 3 filters. The due date goes below the text of its row, and each cell of the table says what it is.
- Touch screen: no pointer rests on a row, so the due date stays. The full row is the link.

## Notes

- A row starts with the kind of action, as a verb. A person sees at once what to do, before they read about what.
- The page has only the tasks of this person. The count beside the Tasks link in the side list is the count of the tasks to do.
- The status has 2 values and no "All". The page starts at "To do". The done tasks are one click away, as a proof of what the person did and when.
- The status, the group and the sort take one value, so each is a menu with a check mark. The area and the kind take many values, so each is a menu of check boxes that stays open.
- The done tasks are a table, not a list of rows. A done task has 3 facts to compare: when it came, when it was done and who did it.
- A row does not open a page of the task. It opens the place where the person does the work, with the records of the task ready.
- A set filter shows in 3 places: the count in its button, the count of the tasks that stay, and "Clear filters". The line with the count is above the rows, where the person looks for the tasks.
- What moves: only the arrow of a button, the rows, the menu and the line of a set filter. The line shows together with the change of the rows, so the rows move one time. Each button has room for its longest value, so a new value moves no other button. The word "View" and the due date lie in one cell, so the pointer moves no part.
- The capture opened each menu and chose no value. So these parts are drawn by the agent: the count of ticked boxes in a button, such as "Area (2)", the rows that a filter hides, the order of each sort, and the headings of a group. The source shows no heading for the group "Urgency" with 2 rows. So the sketch draws no heading for "Urgency", and "None" looks the same.
- Drawn by the agent: the side list in `side-count` is a plain box that names `layouts/app-frame`. Only the link and its count are drawn. The page in `row-opens` is a plain box that names `data/table-cell-edit`. The button "Back to Tasks" is a help of the sketch, and the source has no such button.
- The capture did not click a row of the table of done tasks. So the rows of the table open nothing in the sketch.
- Local components: none. Each button is the outlined button of the kit, each check box is the choice of the kit, and the badge is the badge of the kit. Glyphs: `document`, `group`, `sort`.
- Parts of the source that the sketch leaves out: the names of the source's products in the area menu and the texts of its tasks. The badge of the source has a warm colour, and the sketch has one ink.
