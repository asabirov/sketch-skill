# Panel tabs

Captured: 2026-12-25, recorded by an agent
Best for: one record or one area with a few parts of equal weight, where a person changes the part and stays on the page.
Platforms: all
Layer: part
Row opens: no rows. A tab shows its panel below the strip.
Patterns: none
Related: `data/filter-tabs` narrows one list to a status, and its menu adds and hides tabs. `navigation/action-menu` holds the actions of a record. `data/empty-state` shows the forms of an empty list.

## States

- `selected`: a strip of 3 tabs above one panel: Overview, Activity and Settings. The first tab is chosen. Its name is bold, and one thick line lies below it. A pale line below the strip is the base of the tabs. The panel shows one line of text and the list of the area. Opens on: the address of the page.
- `tab-changed`: the second tab is chosen, and the line lies below it. The panel shows a table with a head row and 4 rows. Opens on: a click on the tab, or an arrow key in the strip.
- `panel-empty`: the second tab is chosen, and its panel has no content. An icon, one bold line and one grey line stand in the centre of the panel. The grey line says what shows here later. Drawn by the agent. Opens on: a tab with no content.
- `many-tabs`: 9 tabs. The tabs that do not fit are not in the strip. A More button with a chevron stands at the end of the strip, and its menu lists them in their order. The menu is open in this state. Drawn by the agent. Opens on: a strip that is wider than its room.
- `hover-focus`: the chosen tab has the focus outline of the kit. The next tab has a pale ground, as it has below the pointer. Drawn by the agent. Opens on: Tab into the strip, and the pointer on a tab.
- `long-label`: the second tab has a long name. The tab is at most 200 px wide, and at most 40% of a narrow screen. Its name stays on one line and ends with 3 dots. Drawn by the agent. Opens on: a tab with a long name.
- `disabled-tab`: the last tab is off. Its name is grey. A click does nothing, and the arrow keys go past it. Opens on: a part that the person cannot open.

## Transitions

- `selected` to `tab-changed`, and each change of the tab by the pointer. Trigger: a click on a tab that is not chosen. Moves: the line glides to the new tab and takes its width, translate and width 240 ms, cubic-bezier(0.22, 1, 0.36, 1). estimated. The new panel goes from clear to solid, opacity 180 ms, cubic-bezier(0.16, 1, 0.3, 1). measured. The new panel also moves 4 px from the side of its tab, translate 240 ms, cubic-bezier(0.22, 1, 0.36, 1). estimated.
- A change of the tab by an arrow key. Moves: nothing. The line and the panel change at once, 0 ms. measured.
- `many-tabs`, a click on a row of the menu. Moves: the tab of the row takes the last place of the strip, and the line glides to it. The tab that had this place goes into the menu. The values are those of the first line.
- Reduced motion: the line and the panel change at once.

## Hard cases

- Keyboard: Tab goes to the chosen tab, then to the More button, then into the panel. Arrow right and Arrow left go to the next tab and choose it, and they go around at the ends. Home and End go to the first and the last tab of the strip.
- A tab that is off: it stays in the strip, so the order of the tabs does not change.
- Many tabs: the chosen tab always stays in the strip. The menu holds the others in their order, and a tab that is off is off in the menu also.
- Long name: the tab cuts its name. The menu shows the full name on more than one line.
- Narrow screen: the same strip. More tabs go into the menu. A table in a panel puts the cells of each row on lines, as the table of the kit does.
- Empty panel: the tab stays in the strip. The panel says what will show.
- The height of the panel changes with its content, and the page below it moves at once.

## Notes

- The tabs are parts of one area, and not filters of one list. Each tab has its own panel.
- The sketch keeps the line of the kit tabs, and it moves that line from tab to tab.
- The owner chose the menu at the end of the strip for the tabs that do not fit, as `data/filter-tabs` has.
- The tabs are 44 px high.
- The words are sample content.
- Local components: the line that moves below the chosen tab.
