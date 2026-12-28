# Work panel

Captured: 2026-12-25, recorded by an agent
Best for: a product where a person works on one page and opens tools beside it, such as a terminal, a browser and notes, each in its own tab.
Platforms: all
Row opens: in place. A row of the start page opens its tool or its page in the tab.
Layer: region
Patterns: none
Related: `layouts/split-panel` is a panel for one record, with no tabs. `navigation/side-list` is the list at the other side of the page. `navigation/panel-tabs` are the fixed parts of one area. `layouts/app-frame` has a slot for a panel.

## States

- `open`: the page at the left and the panel at the right, 360 px wide. The head of the panel holds a strip with one tab, a plus button and a fold button. The tab has the name "New tab" and its own close button. The panel shows the start page of a new tab: a field, a list of 3 tools with their keys, and a list of 4 suggested pages. Opens on: the address of the page, or the button in the top corner of the page.
- `two-tabs`: the strip has 2 tabs. The open tab has a pale ground and a bold name, and it shows its close button. The panel shows the tool of the open tab. Opens on: a row of the start page, or the plus button.
- `resized`: the panel is 480 px wide, and the page is narrower. Opens on: a drag on the left edge of the panel, or an arrow key on that edge.
- `closed`: the page alone, at the full width of the window. One button stands in its top right corner. Opens on: the fold button of the panel.
- `narrow`: the panel lies over the page from the right edge, and 56 px of the page stay in view. The page behind it is dim. The fold button is a close button. Opens on: the button in the top corner of the page, on a screen below 1000 px.
- `many-tabs`: 7 tabs. The strip scrolls sideways and fades at the end that hides tabs. The open tab is in view. The plus button and the fold button stay in view. Opens on: more tabs than the strip has room for.
- `no-tab`: the strip is empty, and the plus button and the fold button stay. The panel shows the start page of a new tab. Drawn by the agent. Opens on: the close button of the last tab.
- `long-tab-name`: the open tab has a long page title. The tab is at most 168 px wide. The title stays on one line and ends with 3 dots, and the close button stays in view. Opens on: a page with a long title.
- `hover-focus`: the second tab has a pale ground and shows its close button, as it does below the pointer. The plus button has the focus outline of the kit. The line at the left edge of the panel shows. Drawn by the agent. Opens on: the pointer on a tab or on the edge, and Tab to a button.

## Transitions

- `open` to `closed`. Trigger: the fold button. Moves: the column of the panel closes, grid-template-columns on the layout motion. The panel moves 24 px to the right on the same motion, translate, and goes clear, opacity on the close motion. The button in the corner of the page shows after 160 ms, opacity on the open motion. measured.
- `closed` to `open`. Trigger: the button in the corner of the page. Moves: the column opens, grid-template-columns on the layout motion. The panel moves back, translate, and goes solid, opacity on the open motion. The button goes, opacity on the close motion. measured.
- `narrow`, the panel opens. Trigger: the button in the corner of the page. Moves: the panel comes in from the right edge, translate on the move-in motion. The scrim shows, opacity on the open motion. measured.
- `narrow`, the panel closes. Trigger: the close button, Escape, or a press on the dim page. Moves: the panel leaves to the right edge, translate on the move-out motion. The scrim goes, opacity on the close motion. measured.
- `hover-focus`. Trigger: the pointer on a tab. Moves: the ground of the tab changes, background-color on the control motion. Its close button shows, opacity on the open motion. measured.
- `hover-focus`. Trigger: the pointer on the left edge of the panel. Moves: the line shows, opacity on the open motion. measured.
- `resized`. Trigger: a drag on the left edge. Moves: nothing. The width follows the pointer, 0 ms. measured.
- A new tab, a closed tab and a change of the tab. Moves: nothing. The strip and the panel change at once, 0 ms. measured.
- Reduced motion: each change is at once.

## Hard cases

- Width: a drag gives a width from 280 px to 560 px. A double click on the edge gives the first width of 360 px.
- Keyboard, the edge: Arrow left and Arrow right move the edge by 16 px, and by 48 px with Shift. Home gives the largest width, End gives the smallest width, and Enter gives the first width.
- Keyboard, the strip: Tab goes to the open tab, then to the plus button and the fold button, then into the panel. Arrow left and Arrow right go to the next tab and open it, and they go around at the ends. Home and End go to the first and the last tab. Delete and Backspace close the tab that has the focus.
- A closed tab: the tab at its right comes to the front. If no tab is at its right, the tab at its left comes to the front. The focus goes to that tab.
- The last tab closes: the panel stays open and shows the start page. The focus goes to its field. A row of the start page or the plus button makes a tab.
- Many tabs: a tab keeps the width of a name that fits in 168 px. A tab with a longer name gets narrower first, and it is at least 128 px wide. Then the strip scrolls sideways, and the open tab scrolls into view.
- Long name: a tab cuts a name that does not fit in 168 px. A row of the start page cuts its title and its grey line in the same way.
- The close button of a tab is 44 px wide and 44 px high. It shows on the open tab, below the pointer and with the focus in the tab. Each tab keeps 44 px at its end for the button, so a name never lies under it.
- Fold and open: the panel keeps its tabs, its open tab and its width. The focus goes to the button in the corner of the page, and back to the open tab.
- Narrow screen: the panel is at most 360 px wide and has no edge to drag. While it is open, the page behind it takes no input.
- A tool in a tab keeps its own content. The sketch shows a placeholder with the name of the tool.

## Notes

- The panel is a place for tools, and the page is the work. The page keeps its content and its scroll position when the panel opens, closes or changes its width.
- The owner chose the start page for a panel with no tab.
- The tabs are 44 px high.
- The steps of 16 px and 48 px for the arrow keys are a choice of the agent.
- The rule that a tab with a longer name gets narrower first is a choice of the agent.
- The kit has a handle for the edge of a column. It keeps the width in the browser and has no largest width. This record needs a fixed range and a first width, so the edge is a local part.
- Drawn by the agent: the fade at the end of a strip that scrolls.
- The words are sample content.
- The strip of tabs with a close button on each tab is the kit part `sketch-strip`. `layouts/app-frame` and `templates/layouts/app-with-work-panel` use it too.
- Local components: the edge that sets the width, and the keys of a tool row.
