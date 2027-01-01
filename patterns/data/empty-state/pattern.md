# Empty state

Captured: 2026-12-01, recorded by an agent. An agent added the state `plain-phone` on 2026-12-31, for the page of an owner picture.
Best for: a list, a pane or a group with no record to show says why, and gives the next action.
Platforms: all
Row opens: no rows. The list is empty.
Patterns: onboarding/referral-page; settings/add-ons

## Variations

Each variation is one form of the empty part, with its own states. The owner reviews each variation alone. A page uses one variation for each empty list. Each scenario sentence is for the owner to confirm.

The list is new and never had a record:

- `plain`: the list needs no explanation, and the create button is already in the title line. On a phone, the create button is below the line. States: `plain`, `plain-phone`. File: sketch.html.
- `example-sentence`: the record is a rule or an automation, and one real example says more than a description. States: `example-sentence`. File: sketch-example-sentence.html.
- `ghost-rows`: the records come from other people, and the person can only wait or share a link. States: `ghost-rows`. File: sketch-ghost-rows.html.
- `example-rows`: the record is of a new kind, and sample rows show what a full list looks like. States: `example-rows`. File: sketch-example-rows.html.

The list has records, and a filter or a search matches none of them:

- `filtered`: the page keeps the filter, says that nothing matches, and gives the action that clears the filter. States: `filtered`. File: sketch-filtered.html.

The person handled each record of the list:

- `all-done`: the page says that the list is cleared and when a new record shows. It gives no action. States: `all-done`. File: sketch-all-done.html.

Related: `onboarding/feature-intro-steps` and `onboarding/feature-intro-benefits` are full pages that present a feature before its first use. This pattern is the empty body of a list page that keeps its title, its tabs and its create button. `settings/label-table` is a page with such a list. `notices/inline-notice` is one line or one box with a fact about a page that has content. `data/loading-state` fills the same place while the read runs, and this pattern fills it when the read gives no records.

## States

- `plain`: the title with a lighter create button at its right, one help line with a link, 2 tabs, and a centred heading with one line below it. The heading says that the list is empty, and the line says what the first action gives. Opens on: a list with no records.
- `plain-phone`: the variation `plain` on a phone, for a page that is not a list page. A centred heading says that no account is there yet. One quiet line below it says what the first account gives. The create button, with a plus, is below the line, because the page has no title line with a button. The sketch draws only the empty part, with no page around it. The source shows no empty page. Opens on: a page with no record on a phone.
- `example-sentence`: a side list of 3 kinds of rule at the left. At the right, the heading of the chosen kind, one line, one switch, and one box in the place of the list. The box has a heading, one example of a record as a sentence, and a lighter create button at its right end. Opens on: a list with no records.
- `ghost-rows`: the head of the page as a placeholder, the head of the table with each column name and a sort mark, then 4 rows of grey bars that get lighter from top to bottom. Below them, a centred heading and one line. Opens on: a list with no records.
- `example-rows`: 4 summary tiles that each say "None", and 2 of them have an arrow. Then 3 tabs. Below, a small picture of 4 sample rows, and the last row is almost gone. One of the rows has a wash and shows the details that a real row gets. Below the picture, a centred heading, 2 lines and one lighter button. Opens on: a list with no records.
- `filtered`: the title with a lighter clear-filter button at its right, one help line with a link, 2 tabs, and a centred heading with one line below it. The heading says that nothing matches, and the line says to change or clear the filter. Opens on: a filter or a search that matches no record.
- `all-done`: the title with no button at its right, one help line with a link, 2 tabs, and a centred heading with one line below it. The heading says that the list is cleared, and the line says when a new record shows. Opens on: the person cleared the list.

## Transitions

Each state is one variation, and a page shows one of them. No transition goes between the variations. A tab changes its part at once. 0 ms, none. estimated. The capture did not press a tab.

## Hard cases

- A list that is empty because of a filter: use the variation `filtered`, also on a page that used a different variation for its first use.
- A person without the right to create: the variation stays, the button is disabled, and one line names who can create.
- Phone page with no title line: the `plain-phone` state. The create button moves from the title line to the place below the line, and it is the one filled button of the page.
- Narrow screen: the column names of a table go. The grey bars and the sample rows keep one column, and the heading and the line stay centred.
- A page with more than one empty list: each list gets the variation `plain`. The other variations are too heavy to show 2 times.

## Notes

- The empty page keeps the frame of the full page: the title, the tabs and the place of the create button. The person learns the page before the first record.
- The heading says what will be here, such as "Accepted invites show here". It does not say "No data".
- Each tab works in place. Drawn by the agent: the part of each second tab and third tab, because the capture did not press a tab.
- Local components: `sketch-button soft` is the lighter button of each variation. `sketch-badge soft` is the pale badge of the sample row. `sketch-skeleton` is a grey bar of the pale rows.
- The sketch has no line of links that changes the variation. The source has no such line.
- Parts of the source that the sketch leaves out: the names of the source's lists and the marks of other products in its sample rows.
