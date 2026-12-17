# Pricing feature matrix

Captured: 2026-12-01, recorded by an agent
Best for: a visitor of a public pricing page checks each feature of 3 plans, group by group.
Platforms: web
Row opens: in place. A group title opens the rows of that group below it.
Patterns: none
Related: `marketing/pricing-plan-columns` is the short form above this table. `marketing/service-price-list` lists one plan. `marketing/question-accordion` opens answers in the same way. `analytics/breakdown-table` is a table of numbers in an app.

A head row with the names of 3 plans is above a list of groups. Each group opens its rows of features in place.

## States

- `collapse-all`: a title in the middle. The head row has a small soft button "Expand all" at the start and the names of the 3 plans. 5 groups follow. A group is one row with an icon and a title at the start and a chevron at the end, with a rule above it. No group is open. Opens on: page load, or the button "Close all".
- `group-open`: the third group is open, and its chevron points up. 3 rows are below its title. A row has the feature at the start and one cell for each plan. A cell holds a check or a short text. One feature has a small info icon. Opens on: the title of the group.
- `group-open-2`: the third and the fourth group are open together. One feature of the fourth group has a small muted line below it. Opens on: the title of the fourth group while the third group is open.
- `expand-all`: each group is open. The button of the head row reads "Close all". Opens on: the button "Expand all".

## Transitions

- Group closed to open. Trigger: click on the title of a group, or on "Expand all". Moves: the rows of the group grow down from the title with `grid-template-rows`. 300 ms, cubic-bezier(0.16, 0, 0.13, 1). measured.
- Group open to closed. Trigger: click on the title of an open group, or on "Close all". Moves: the rows close up to the title with `grid-template-rows`. 300 ms, cubic-bezier(0.16, 0, 0.13, 1). measured.
- The chevron turns over 300 ms, cubic-bezier(0.4, 0, 0.2, 1). measured. In the source the 2 lines of the chevron turn. In the sketch the icon turns.
- "Expand all" and "Close all" play the same animation on each group at the same time. measured.

## Hard cases

- Layout shift: an open group moves the groups below it down. This is the purpose of the control. The head row and the columns do not move, and the button of the head row keeps its width when its label changes.
- Button label: the capture does not show the label when only some groups are open. The sketch shows "Expand all" until each group is open.
- Info note: the pointer or the keyboard focus on the info icon shows a short note above it. The capture shows the icon. It does not show the open note, so the agent drew the note.
- A plan that lacks a feature: the pictures of the source show a check or a text in each cell. They show no empty cell. Decide the mark for a missing feature before you build.
- Long page: the head row stays at the top of the screen, so that the visitor always sees the name of each column.
- Narrow screen: the first column is wider, and a text cell wraps. The 3 plan columns stay side by side. The agent drew this, because the capture has no phone picture of this section.
- Keyboard: each group title is a button. A closed group takes no focus.
- Reduced motion: a group opens and closes at once.
- Slow network and errors: the section loads with the page. The source shows no loading state and no error state.

## Notes

- Keep the group rows as the kit class `sketch-disclosure`. One row opens the part below it in place.
- Start with each group closed. The visitor then reads the list of groups as a table of contents.
- A text cell says the limit in a few words, such as "No limit".
- A rule is above each group row, and a rule is below the last row. The source does not draw the rule above when the group is open.
- The sketch has 2 parts that the kit lacks: `sketch-button soft` with `pill` and a small size, and `sketch-info-button` with `sketch-tooltip`.
- The words, the names and the numbers are sample content. The pictures of the source are not in the sketch.
