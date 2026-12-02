# Move money menu

Captured: 2026-12-01, recorded by an agent
Best for: a money product with a few ways to move money, where a person starts any of them from each page.
Row opens: no rows.
Related: `navigation/action-row` shows the same actions as a row of buttons on an overview page. `navigation/account-menu` is the menu of the person's account in the same top bar. `layouts/app-frame` holds the top bar with this button. `pickers/record-picker` and `tasks/task-form` are the first screens of two of the actions.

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

- `in-top-bar`: the states of the variation `in-top-bar`.
- `in-list-head`: the states of the variation `in-list-head`.
