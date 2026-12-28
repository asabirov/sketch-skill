# Action menu

Captured: 2026-12-25, recorded by an agent
Best for: a record with a few actions that a person uses less often, where one button holds them in a menu next to the record.
Platforms: all
Layer: part
Row opens: no rows. A row of the menu starts its action, and the menu closes.
Patterns: data/filter-bar; data/filterable-list; data/list-with-pane
Related: `navigation/action-row` shows actions as a row of buttons on an overview page. `navigation/account-menu` is the menu of the person's account. `navigation/bottom-sheet` is the sheet that holds the rows on a phone. `navigation/command-palette` runs each command of a tool by its name.

## States

- `closed`: the head of a record page. The name of the record stands at the left. One outlined button stands at the right, with an icon of 3 dots, the words "Project actions" and a chevron that points down. Opens on: the address of the page, a row that ran, Escape, a click on the button, or a click outside the menu.
- `menu-open`: a menu below the button, with its right edge on the right edge of the button. It has 2 rows, a line, and one more row for the action that removes the record from the lists. Each row has an icon and a short name that starts with a verb. The chevron of the button points up. One pale mark lies on the first row, and that row has the focus. Opens on: a click on the button, or Enter, Space or Arrow down on the button.
- `hover-focus`: the mark lies on the row below the pointer, and not on the first row. That row has the focus outline of the kit, as it has after an arrow key. Drawn by the agent. Opens on: the pointer on a row, or an arrow key.
- `long-label`: a button with a long name and 2 rows with long names. The name of the button stays on one line and ends with 3 dots, and the button is at most 280 px wide. A long row name goes to 2 lines, the row grows, and the icon stays at the first line. The menu is at most 320 px wide. Opens on: a record with long names.
- `disabled-row`: one row is off. Its icon and its name are grey, and a second grey line gives the reason. The pointer puts no mark on it, and the arrow keys go past it. The agent drew the reason line. Opens on: a record that an action does not apply to.
- `phone-sheet`: the same rows in a sheet at the bottom of the screen. The page behind it is dim. The sheet has a grab line, the name of the button as its title, a close button, and rows of the full width. Below 600 px each state with an open menu shows this sheet. At 600 px or more, only this state shows it, with a width of 480 px, so a reader of the sketch sees it on each screen. Drawn by the agent. Opens on: a tap on the button, below 600 px.

## Transitions

- `closed` to `menu-open`. Trigger: a click on the button. Moves: the menu goes from clear to solid on the `open` motion of the kit, and from 97% of its size and 5 px above its place to its full size and place. opacity and transform 140 ms, cubic-bezier(0.16, 1, 0.3, 1). measured. The chevron of the button turns to point up, rotate 140 ms, cubic-bezier(0.22, 1, 0.36, 1). measured.
- The mark in `menu-open` and `hover-focus`. Trigger: the pointer moves to a different row. Moves: the mark and the focus go to that row. The mark glides, translate 160 ms, cubic-bezier(0.22, 1, 0.36, 1). estimated. The mark shows and goes in 80 ms. For an arrow key the mark jumps, 0 ms.
- Each open state to `closed`. Trigger: a click on a row, on the button, or outside the menu. Moves: the menu goes clear on the `close` motion of the kit, opacity 80 ms, cubic-bezier(0.22, 1, 0.36, 1). measured. The chevron turns back, rotate 140 ms. Escape closes the menu of the sketch at once.
- `closed` to `phone-sheet`. Trigger: a tap on the button, below 600 px. Moves: the sheet rises from the bottom edge, translate 240 ms, cubic-bezier(0.22, 1, 0.36, 1). estimated. The agent chose the value. The sheet closes at once.
- Reduced motion: the menu and the sheet show and close at once, and the mark jumps.

## Hard cases

- Keyboard: Enter, Space or Arrow down on the button opens the menu with the focus on the first row. The arrow keys move through the rows, and Home and End go to the first and the last row. Enter starts the row. Escape closes the menu, and the focus returns to the button.
- A row that is off: it stays in the menu, so the menu keeps its order. It tells the reason in a second line.
- Long name: the button cuts its name. A row never cuts its name, because the name is the only label of the action.
- Narrow screen: below 600 px the rows open in a sheet, so each row has the full width for a thumb. The page behind the sheet is not in use.
- The action that removes: it stands last, below a line. In the sketch only its place sets it apart, because the sketch has one ink.
- No room below the button: the menu of the kit opens below the button and gets a scroll bar when the room is small.
- After an action: one short message names the action that ran, and the focus returns to the button.

## Notes

- One button holds the actions that a person uses less often. The main action of the record stays outside the menu, as a button of its own.
- The names of the rows are verbs with their object, such as "Download brief".
- The mark is one part that moves between the rows. It shows the row that Enter starts, for the pointer and for the keyboard.
- The rows are 44 px high at each width.
- The owner chose the sheet for a phone.
- Before 2026-12-25, the base states of this record showed a menu of money actions in a top bar. They now show the general menu, and the 3 variations stay as they were.
- The words are sample content.
- Local components: the mark of the rows, and the sheet with its grab line.

## Variations

- `in-page-head`: the 6 states above. File: sketch.html.

### `in-list-head` — New ticket menu
File: sketch-in-list-head.html

Best for: a customer portal of a support team with more than one kind of request, where a customer starts a ticket from the list and chooses the form first.

Row opens: no rows. A row of the menu opens the page of its form.

Related: `data/new-item` is the page that a row opens. The base states of `navigation/action-menu` show the button and its menu in the head of a record page.

#### States

- `in-list-head-closed`: a filled button with the words "New ticket" and a chevron stands at the right end of the tool line, after the search button. Opens on: the address of the portal.
- `in-list-head-one-form`: a small menu stands below the right edge of the button. It has one row, with the name of the one form of the team. Opens on: a click on the button, for a team with one form.
- `in-list-head-menu-open`: the same menu with 3 rows, one for each form. Opens on: a click on the button, for a team with 3 forms.

#### Transitions

- `in-list-head-closed` to `in-list-head-one-form`. Trigger: a click on the button. Moves: nothing. The menu shows at once, with no slide. estimated.
- `in-list-head-one-form` to the form page. Trigger: a click on the row. Moves: nothing. The page of the form shows at once. estimated.
`transitions.json` has no record for this variation, because the sketch plays no motion.

#### Hard Cases

- One form: the menu keeps its one row. A customer makes 2 clicks to reach the form.
- Many forms: the menu grows down and keeps its right edge.
- Narrow screen: below 600 px the button stays at the right end of its own line.

#### Notes

- The button is the one filled button of the list page. Its chevron says that a menu opens.
- A row has the name of a form, as the team wrote it.
- Drawn by the agent: the state `in-list-head-menu-open` with 3 rows. It shows why the button opens a menu.
- The menu is the menu of the sketch kit. Escape, a click on a row, and a click out of the menu close it.
- Parts of other patterns are plain boxes: the filters (`data/filter-bar`) and the list (`data/filterable-list`).
- Local components: none.

### `in-action-row` — More menu in an action row
File: sketch-in-action-row.html

Best for: an overview page with more actions than fit on one line. A More button at the right end of the action row holds the actions that do not fit, in the same order. For the owner to confirm.

Row opens: no rows. A row of the menu starts its action.

Related: `navigation/action-row` shows the same row of actions and the same More menu. The base states of `navigation/action-menu` show the button and its menu in the head of a record page.

#### States

- `in-action-row-closed`: a row of actions. One filled main action comes first, then the outlined actions that fit, then a More button with a chevron, then a page action at the right end. Opens on: the address of the page.
- `in-action-row-menu-open`: the menu below the More button. It lists the actions that did not fit, in the same order, each with its icon. Opens on: a click on More.

#### Transitions

- `in-action-row-closed` to `in-action-row-menu-open`. Trigger: a click on More. Moves: nothing. The menu shows at once. 0 ms, none. estimated.

#### Hard Cases

- Long labels: the row measures the real widths, so a long label moves more actions into More.
- One action only: the row shows no More.
- Narrow screen: the row holds only the main action, More and the page action. The menu lists every outlined action.
- Keyboard: the arrow keys move through the rows, and Escape closes the menu.

#### Notes

- Only the main action is filled, so the eye finds the main job first. The main action never goes into More.
- The row moves actions into More from the end. Put the actions in the order of use.
- The page action, such as Customize, is not a job. It stays apart, at the right end.
- Drawn by the agent: the actions Schedule, Add recipient and Statements. With them, the row has more actions than fit on one line at 1280 px.
- The menu is the menu of the sketch kit. Escape, a click on a row, and a click out of the menu close it.
- Local components: none.

### `in-pane` — More menu in a detail pane
File: sketch-in-pane.html

Best for: a detail pane of a record with a few actions. The actions that a person uses less often stand behind a More button in the row of text actions. For the owner to confirm.

Row opens: no rows. A row of the menu starts its action or opens its part.

Related: The base states of `navigation/action-menu` show the button and its menu in the head of a record page.

#### States

- `in-pane-closed`: the foot of a detail pane. One row of 3 text actions stands above the facts: Freeze, Transactions and More. The More button has a chevron. Opens on: the pane of a record.
- `in-pane-menu-open`: the menu below the More button. It lists the actions of the record, each with a glyph: Edit nickname, Restrict to merchant, Restrict merchant types, Edit limit and Reset PIN. Opens on: a click on More.

#### Transitions

- `in-pane-closed` to `in-pane-menu-open`. Trigger: a click on More. Moves: nothing. The menu shows at once. 0 ms, none. estimated.

#### Hard Cases

- Narrow screen: the pane takes the full width, and the 3 text actions stay in one row.
- Long label: the menu grows down and keeps its right edge.
- Keyboard: the arrow keys move through the rows, and Escape closes the menu.

#### Notes

- The text actions sit at the foot of the pane, above the facts. Freeze is a direct action, and More holds the actions that a person uses less often.
- Each row has its own glyph, so a person finds an action by its mark as well as its name.
- The menu is the menu of the sketch kit. Escape, a click on a row, and a click out of the menu close it.
- The pane itself is a part of `data/list-with-pane`, so this sketch draws its head and its facts as plain boxes with that name.
- Local components: the glyphs `snow`, `list`, `store`, `tag` and `lock`.
