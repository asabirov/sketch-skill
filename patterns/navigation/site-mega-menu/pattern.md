# Site mega menu

Captured: 2026-12-01, recorded by an agent
Best for: a visitor of a large public site finds a product, a use case, a resource or a company page from the header.
Platforms: web
Row opens: no rows. The menu holds links to pages, and it holds no records.
Patterns: none
Related: `navigation/site-mega-menu` is the phone form of the same menu. `navigation/site-directory-footer` lists the same pages at the end of the page. `navigation/account-menu` is the menu of a signed-in member.

The header holds the logo, the groups in the middle and the account actions at the end. A group with a chevron opens a panel that hangs from the header at the full width. A group with no chevron is a link.

## States

- `closed`: the header alone. Each group with a panel shows a chevron down. Opens on: page load, the open group, Escape, a click on the page, or a link in a panel.
- `menu-open`: the first panel. A lead column holds a large link with one line of words, 2 link rows between rules and a soft button. A 2 by 2 grid of cells follows. Each cell holds a large link, a small label in capitals and a list of links. Opens on: the first group.
- `menu-switch`: the second panel. 6 large links, each with one line of words, are in 2 columns. A third column after a rule holds a small label and a list of 6 links. Opens on: the second group with a panel.
- `menu-switch-resources`: the third panel. 3 columns each hold a large link, a small label and a list of links. A foot row at the full width holds one large link with a round arrow button. Opens on: the third group with a panel.
- `menu-switch-about`: the fourth panel. The first column holds a large link with one line of words. 2 columns each hold a small label and a list. One link shows an arrow up and right, because it opens in a new tab. A foot row holds one large link with a round arrow button. Opens on: the fourth group with a panel.

## Transitions

- `closed` to `menu-open`, or to each other panel. Trigger: click on a group. Moves: the panel plays `scaleIn`. 250 ms, cubic-bezier(0.2, 1, 0.4, 1). measured.
- One panel to a different panel. Trigger: click on a different group. Moves: the content of the panel plays `fadeIn`. 175 ms, ease. measured. The panel changes its height at once.
- Each panel to `closed`. The sketch closes the panel at once. The source plays an exit that the capture did not tie to a step.
- The open group shows the wash pill and the chevron up at once.

## Hard cases

- Narrow screen: below 1000 px, the menu changes to the `drilldown` form below. The wide states keep the groups in one row that scrolls sideways and put the columns of a panel in one column, so that each state can be read at 390 px.
- Tall panel: the panel is never taller than the window below the header. Its content scrolls inside it.
- Keyboard: Escape closes the panel, and the focus goes back to the group that opened it. A click on a different group keeps the focus on that group.
- Long text: a line of words below a large link wraps at 36 characters. A link in a list wraps inside its column.
- Reduced motion: the panel and its content show at once.
- Slow network and errors: the menu loads with the page. The source shows no loading state and no error state.

## Notes

- Keep the 3 levels of a panel: a large link with one line of words, a small label in capitals, and a list of plain links.
- Keep the panel at the full width of the header, with thin rules between its columns and cells. The page under the panel does not move.
- A link that leaves the site shows the arrow up and right. A foot row holds the one link that fits no column.
- The sketch has 3 parts that the kit lacks: `sketch-nav-trigger`, `sketch-button soft` with `pill`, and `sketch-icon-button soft`. It adds the glyph `arrow-up-right`.
- The source shows a second soft button for a demo in the header in some captures. The sketch leaves it out.
- The source logo, its product names and its words are not in the sketch. The groups, products and pages are sample content.

## Variations

### `drilldown` — Menu on a phone
File: sketch-drilldown.html

Best for: a visitor of a large public site on a phone finds a product, a use case, a resource or a company page.

Row opens: on the record's own page. A row with a chevron opens the screen of its group. A row with no chevron opens its page.

Related: `navigation/site-mega-menu` is the wide form of the same menu. `navigation/swipe-back` is the way back in a phone app.

The menu fills the screen of the phone. A row with a chevron changes the content of the screen to its group. The account actions stay at the foot of the screen in each level.

#### States

- `drilldown-closed`: the header holds the logo and a menu button. Opens on: page load, Close, or Escape.
- `drilldown-menu-open`: the bar holds only Close at its end. 6 rows at the full width follow, each with a rule below it. 4 rows end with a chevron right, and 2 rows are links. The foot holds one soft button at the full width, then the main action and a soft button side by side. Opens on: the menu button, or Back in a group.
- `drilldown-group-open`: the bar holds a Back link with the word "Menu" and Close. The content scrolls between the bar and the foot. A lead block holds a large link with one line of words and 2 link rows between rules, each with an arrow right. Then one block follows for each part of the group: a large link, one line of words, a small label in capitals and a list of links. The foot holds the same 3 buttons. Opens on: the first row with a chevron.

#### Transitions

- The capture of this menu is still pictures, so it read no transition. Each change shows at once in the sketch.

#### Hard cases

- Wide screen: from 1000 px, the menu changes to the wide states above. The sketch keeps the phone width at each window width.
- Long group: the content of a group scrolls. The bar and the foot buttons stay in view.
- Other groups: the capture shows one group. In the sketch, each other row with a chevron shows a toast.
- Keyboard: Escape closes the menu from each level. The focus goes to the menu button. Back puts the focus on the row of the group.
- Long text: a line of words below a large link wraps.
- Slow network and errors: the menu loads with the page. The source shows no loading state and no error state.

#### Notes

- Keep one level on the screen at a time. Do not open a group as an accordion in the list.
- Keep Close at the same place in each level. Keep Back at the start of the bar, with the name of the level above.
- Keep the 3 account buttons at the foot in each level. The main action is the only solid button.
- The sketch has 2 parts that the kit lacks: `sketch-nav-rows` and `sketch-button soft` with `pill`.

