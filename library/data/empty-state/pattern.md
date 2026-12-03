# Empty state

Captured: 2026-12-01, recorded by an agent
Best for: a list, a pane or a group with no record to show says why, and gives the next action.
Row opens: no rows. The list is empty.

## Variations

Each variation is for the owner to confirm.

- `plain`: the list needs no explanation, and the create button is already in the title line.
- `create-row`: the column names explain the record, and the first action stands where the first row comes.
- `example-sentence`: the record is a rule or an automation, and one real example says more than a description.
- `ghost-rows`: the records come from other people, and the person can only wait or share a link.
- `example-rows`: the record is of a new kind, and sample rows show what a full list looks like.

The 3 causes are first use, a filter that matches nothing, and a cleared list. A cause changes only the words and the action. The causes `filtered` and `all-done` use only the variation `plain`, so their state ids are `plain-filtered` and `plain-all-done`.

Related: `onboarding/feature-intro-steps` and `onboarding/feature-intro-benefits` are full pages that present a feature before its first use. This pattern is the empty body of a list page that keeps its title, its tabs and its create button. `settings/label-table` and `onboarding/referral-page` are pages with such a list. `notices/inline-notice` is one line or one box with a fact about a page that has content.

## States

- `plain`: the title with a lighter create button at its right, one help line with a link, 2 tabs, and a centred heading with one line below it. The heading says that the list is empty, and the line says what the first action gives. Opens on: a list with no records.
- `create-row`: one help line with a link, the head of the table with each column name, and one row below it. The row is a button with a plus mark in a round wash and the words of the first action. Opens on: a list with no records.
- `example-sentence`: a side list of 3 kinds of rule at the left. At the right, the heading of the chosen kind, one line, one switch, and one box in the place of the list. The box has a heading, one example of a record as a sentence, and a lighter create button at its right end. Opens on: a list with no records.
- `ghost-rows`: the head of the page as a placeholder, the head of the table with each column name and a sort mark, then 4 rows of grey bars that get lighter from top to bottom. Below them, a centred heading and one line. Opens on: a list with no records.
- `example-rows`: 4 summary tiles that each say "None", and 2 of them have an arrow. Then 3 tabs. Below, a small picture of 4 sample rows, and the last row is almost gone. One of the rows has a wash and shows the details that a real row gets. Below the picture, a centred heading, 2 lines and one lighter button. Opens on: a list with no records.
- `plain-filtered`: the title with a lighter clear-filter button at its right, one help line with a link, 2 tabs, and a centred heading with one line below it. The heading says that nothing matches, and the line says to change or clear the filter. Opens on: a filter or a search that matches no record.
- `plain-all-done`: the title with no button at its right, one help line with a link, 2 tabs, and a centred heading with one line below it. The heading says that the list is cleared, and the line says when a new record shows. Opens on: the person cleared the list.

## Transitions

The states are forms of one part, and a page shows one of them. No transition goes between them. A tab changes its part at once. 0 ms, none. estimated. The capture did not press a tab.

## Hard cases

- A list that is empty because of a filter: use the state `plain-filtered`. The page keeps the filter and says that nothing matches, with a clear-filter action.
- A person without the right to create: the form stays, the button is disabled, and one line names who can create.
- Narrow screen: the column names of a table go. The grey bars and the sample rows keep one column, and the heading and the line stay centred.
- A page with more than one empty list: each list gets the form `plain`. The other forms are too heavy to show two times.

## Notes

- The empty page keeps the frame of the full page: the title, the tabs and the place of the create button. The person learns the page before the first record.
- The heading says what will be here, such as "Accepted invites show here". It does not say "No data".
- Form `plain`: use it for a list that needs no explanation, where the create button is already in the title line.
- Form `create-row`: use it when the column names explain the record. The first action is in the place where the first row comes.
- Form `example-sentence`: use it for a rule or an automation. One real example says more than a description.
- Form `ghost-rows`: use it when records come from other people, and the person can only wait or share a link.
- Form `example-rows`: use it for a new kind of record that the person did not see before. The sample rows show what a full list looks like.
- Each tab works in place. Drawn by the agent: the part of each second tab and third tab, because the capture did not press a tab.
- Local components: `sketch-button soft` is the lighter button of each form. `sketch-disc` is the round wash of the plus mark. `sketch-badge soft` is the pale badge of the sample row. `sketch-skeleton` is a grey bar of the pale rows.
- The sketch no longer has a line of links that changes the form. The source has no such line.
- Parts of the source that the sketch leaves out: the names of the source's lists and the marks of other products in its sample rows.
