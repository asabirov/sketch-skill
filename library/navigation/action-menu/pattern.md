# Move money menu

Captured: 2026-12-01, recorded by an agent
Best for: a money product with a few ways to move money, where a person starts any of them from each page.
Row opens: no rows.
Related: `navigation/action-row` shows the same actions as a row of buttons on an overview page. `navigation/account-menu` is the menu of the person's account in the same top bar. `layouts/app-frame` holds the top bar with this button. `pickers/record-picker` and `data/new-item` are the first screens of two of the actions.

## States

- `closed`: the top bar of the product. One button with an icon and the words Move money sits before the icon buttons at the right end. Opens on: each page of the product.
- `menu-open`: a menu below the button. It has one row for each way to move money: send, transfer, deposit and request. Below a line it has one more row for a bill upload. Each row has an icon and one or two words. Opens on: a click on the button.

## Transitions

- `closed` to `menu-open`. Trigger: a click on the button. Moves: nothing. The menu shows at once. measured. The recorder read no transition on the menu.

## Hard cases

- A person with no right to send money: the source does not show it. A product can turn the row off and keep it in the menu.
- Narrow screen: at 390 px the button keeps its words, and the menu opens below it within the screen.
- Keyboard: the arrow keys move through the rows, and Escape closes the menu.

## Notes

- One button holds each way to move money, so a person does not search the navigation for Send or Transfer.
- The rows are verbs. The less common start, a bill upload, sits below a line.
- The button stays in the top bar of each page, also on the pages that are not about payments.
- Each row has its own glyph: a paper plane for Send, 2 arrows that point apart for Transfer, a plus for Deposit, an arrow that comes to a line for Request, and an arrow up for the upload. The button has 2 arrows in opposite directions.
- New glyphs in this sketch: `transfer`, `swap` and `request`.
- Left out, because only the source has them: the other icon buttons of the top bar.

## Variations

- `in-top-bar`: the states `closed` and `menu-open` above. File: sketch.html.

### `in-list-head` — New ticket menu
File: sketch-in-list-head.html

Best for: a customer portal of a support team with more than one kind of request, where a customer starts a ticket from the list and chooses the form first.

Row opens: no rows. A row of the menu opens the page of its form.

Related: `data/new-item` is the page that a row opens. `data/filterable-list` is the list with this button in its tool line. `navigation/action-menu` is a button in a top bar with a menu of money actions.

#### States

- `in-list-head-closed`: a filled button with the words "New ticket" and a chevron stands at the right end of the tool line, after the search button. Opens on: the address of the portal.
- `in-list-head-one-form`: a small menu stands below the right edge of the button. It has one row, with the name of the one form of the team. Opens on: a click on the button, for a team with one form.
- `in-list-head-menu-open`: the same menu with 3 rows, one for each form. Opens on: a click on the button, for a team with 3 forms.

#### Transitions

- `in-list-head-closed` to `in-list-head-one-form`. Trigger: a click on the button. Moves: nothing. The menu shows in 1 or 2 video frames, with no slide. estimated from the video.
- `in-list-head-one-form` to the form page. Trigger: a click on the row. Moves: nothing. The page of the form shows at once. estimated from the video.
`transitions.json` is empty, because the sketch plays no motion. Each value of this record comes from frames of a 1920 by 1080 video at 30 frames in a second. One frame is 33 ms.

#### Hard Cases

- One form: the source keeps the menu with one row. A customer makes 2 clicks to reach the form.
- Many forms: the capture does not show it. The menu of the sketch grows down and keeps its right edge.
- Narrow screen: the video is 1920 px wide, so the source is not known. Below 600 px the sketch keeps the button at the right end of its own line.

#### Notes

- The button is the one filled button of the list page. Its chevron says that a menu opens.
- A row has the name of a form, as the team wrote it. The source row is a phrase that starts with a verb.
- Drawn by the agent, because the source has only one form: the state `in-list-head-menu-open` with 3 rows. It shows why the button opens a menu.
- The menu is the menu of the sketch kit. Escape, a click on a row, and a click out of the menu close it.
- Parts of other patterns are plain boxes: the filters (`data/filter-bar`) and the list (`data/filterable-list`).
- Local components: none.

### `in-action-row` — More menu in an action row
File: sketch-in-action-row.html

Best for: an overview page with more actions than fit on one line. A More button at the right end of the action row holds the actions that do not fit, in the same order. For the owner to confirm.

Row opens: no rows. A row of the menu starts its action.

Related: `navigation/action-row` shows the same row of actions and the same More menu. `navigation/action-menu` is the menu of money actions in a top bar.

#### States

- `in-action-row-closed`: a row of actions. One filled main action comes first, then the outlined actions that fit, then a More button with a chevron, then a page action at the right end. Opens on: the address of the page.
- `in-action-row-menu-open`: the menu below the More button. It lists the actions that did not fit, in the same order, each with its icon. Opens on: a click on More.

#### Transitions

- `in-action-row-closed` to `in-action-row-menu-open`. Trigger: a click on More. Moves: nothing. The menu shows at once. 0 ms, none. estimated. The capture of the source read no transition for the menu.

#### Hard Cases

- Long labels: the row measures the real widths, so a long label moves more actions into More.
- One action only: the row shows no More.
- Narrow screen: the row holds only the main action, More and the page action. The menu lists every outlined action.
- Keyboard: the arrow keys move through the rows, and Escape closes the menu.

#### Notes

- Only the main action is filled, so the eye finds the main job first. The main action never goes into More.
- The row moves actions into More from the end. Put the actions in the order of use.
- The page action, such as Customize, is not a job. It stays apart, at the right end.
- The menu is the menu of the sketch kit. Escape, a click on a row, and a click out of the menu close it.
- Local components: none.

### `in-pane` — More menu in a detail pane
File: sketch-in-pane.html

Best for: a detail pane of a record with a few actions. The actions that a person uses less often stand behind a More button in the row of text actions. For the owner to confirm.

Row opens: no rows. A row of the menu starts its action or opens its part.

Related: `data/list-with-pane` is the pane that holds this row of actions and its More menu. `navigation/action-menu` is the menu of money actions in a top bar.

#### States

- `in-pane-closed`: the foot of a detail pane. One row of 3 text actions stands above the facts: Freeze, Transactions and More. The More button has a chevron. Opens on: the pane of a record.
- `in-pane-menu-open`: the menu below the More button. It lists the actions of the record, each with a glyph: Edit nickname, Restrict to merchant, Restrict merchant types, Edit limit and Reset PIN. Opens on: a click on More.

#### Transitions

- `in-pane-closed` to `in-pane-menu-open`. Trigger: a click on More. Moves: nothing. The menu shows at once. 0 ms, none. estimated. The capture of the source read no transition for the menu.

#### Hard Cases

- Narrow screen: the pane takes the full width, and the 3 text actions stay in one row.
- Long label: the menu grows down and keeps its right edge.
- Keyboard: the arrow keys move through the rows, and Escape closes the menu.

#### Notes

- The text actions sit at the foot of the pane, above the facts. Freeze is a direct action, and More holds the actions that a person uses less often.
- Each row has its own glyph, so a person finds an action by its mark as well as its name.
- The menu is the menu of the sketch kit. Escape, a click on a row, and a click out of the menu close it.
- The pane itself is a part of `data/list-with-pane`, so this sketch draws it as a plain box with that name.
- Local components: the glyphs `snow`, `list`, `store`, `tag` and `lock`.
