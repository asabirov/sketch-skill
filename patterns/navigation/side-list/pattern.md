# Side list

Captured: 2026-12-25, recorded by an agent. The states `sections` and `section-selected` come from the record of `layouts/app-frame` of 2026-12-02.
Best for: a signed-in product where a person moves between sections, child pages and groups from a list at the side of the frame.
Platforms: all
Row opens: on the record's own page. A link of the list opens its page in the main slot of the frame.
Layer: region
Patterns: navigation/account-menu; navigation/product-switcher; navigation/sidebar-shortcuts
Related: `layouts/app-frame` holds this list in its side slot. `navigation/top-bar` is the bar above the page. `layouts/work-panel` is the panel at the other side of the page.

## States

- `sections`: a column of 248 px on a pale ground, with a thin line at its right edge. From the top it has the head, the product switcher, 3 links for each day, a thin line, the 5 links of the sections, a thin line, and the bookmarks. A fold button with a chevron stands at the right of the head. Each link has an icon before its name. The link of the open page has a wash and bold words. One link has a plain count at its right end. A section with child pages has a chevron at its right end. Opens on: the address of the product.
- `section-selected`: a section with child pages is open. Its child links show below it on a vertical line, and its chevron points up. The open child page has a short thick mark on that line, and the section has no wash. Opens on: a click on a section that has child pages.
- `folded`: the list is a rail of 60 px. It shows only the icon of each link, in the same order. The button at its top opens the list. Each slot is a box of 44 px. The counts and the chevrons do not show. The page takes the free width. Opens on: the fold button.
- `rail-names`: the rail, with the focus on the second icon. The name of that link shows beside the icon, as white words on a dark label. The label lies over the page and moves nothing. Opens on: the pointer or the focus on an icon of the rail.
- `resized`: the list is 320 px wide, and the page is narrower. The names have more room. Opens on: a drag on the right edge of the list.
- `narrow`: the list lies over the page from the left edge. It is 280 px wide, and at least 56 px of the page stay in view at its right. The page behind it is dim, and a person cannot use it. A close button stands at the right of the head in place of the fold button. The sketch shows this state at each width. Opens on: the menu button of the page, below 1000 px.
- `hover-focus`: the fold button has the focus outline of the kit. The second link has a pale ground, as it has below the pointer. A thick line shows at the right edge of the list, as it does below the pointer and with the focus. Drawn by the agent. Opens on: Tab into the list, and the pointer on a link or on the edge.
- `long-names`: the list has its smallest width, 220 px. The head is the name of the workspace, with a square letter before it and a chevron after it. The group of projects has 2 long names. Each long name keeps one line and ends with 3 dots, and the chevron and the fold button stay in view. Drawn by the agent. Opens on: a workspace or a project with a long name.
- `many-projects`: the group of projects has 24 links. The middle of the list scrolls. The head stays at the top, and the cards and the account stay at the foot. Drawn by the agent. Opens on: more projects than the list has room for.
- `no-project`: the group of projects has its heading, the grey line "No project yet." and the button "New project". Drawn by the agent. Opens on: a workspace with no project.

## Transitions

- `sections` to `folded`, and back. Trigger: the fold button, or the button at the top of the rail. Moves: the column of the list goes to its new width, and the page follows, grid-template-columns 420 ms, cubic-bezier(0.22, 1, 0.36, 1). measured. The names go and show at once.
- `folded` to `narrow`, on a narrow screen. Trigger: the menu button of the page. Moves: the list comes in from the left edge, translate 420 ms, cubic-bezier(0.22, 1, 0.36, 1). measured. The page goes dim, opacity 300 ms, ease. measured.
- `narrow` to `folded`, on a narrow screen. Trigger: the close button, Escape, or a press on the dim page. Moves: the list goes out to the left edge, translate 380 ms, cubic-bezier(0.22, 1, 0.36, 1). measured. The page goes clear, opacity 300 ms, ease. measured.
- `hover-focus`. Trigger: the pointer on a link. Moves: the ground of the link goes pale, background-color 140 ms, ease. measured. Trigger: the pointer or the focus on the right edge. Moves: the thick line shows, opacity 180 ms, ease. measured.
- `sections` to `resized`. Trigger: a drag on the right edge. Moves: the width follows the pointer with no duration. 0 ms. measured.
- `sections` to `section-selected`, and back. Trigger: a click on the section. Moves: the child links show at once, and the links below them go down. No other part moves. 0 ms, none. estimated. The record of `layouts/app-frame` has no value for this change.
- A link gets the mark. Trigger: a click on a link with no child pages. Moves: the wash goes to that link at once. 0 ms, none. estimated.
- `rail-names`. Trigger: the pointer or the focus on an icon. Moves: the name shows at once. 0 ms. estimated.
- Reduced motion: the list folds, opens and closes at once.

## Hard cases

- Many sections: the list has groups, with a thin line between them. The first group has the links for each day. The second group has the sections, and a section with child pages opens in place.
- Many projects: only the middle of the list scrolls. The head and the foot do not move.
- Long name: a link keeps one line and cuts its name. The page of the link shows the full name. The name of the workspace is cut in the same way.
- No project: the group keeps its heading, so the place of the projects is clear. The button makes the first project.
- One open page: only one link has the mark. When a child page is open, the mark is on the child link and not on its section.
- Count: a count stands at the right end of its link, as a plain number. Its accessible name says what it counts. The rail does not show the count.
- Width: a drag gives a width from 220 px to 380 px. A double click on the edge gives the first width again.
- Keyboard: Tab goes from link to link in the reading order. Enter on a section with child pages opens it, and the focus stays on the section. The edge takes the focus. Arrow left and Arrow right move it by 16 px, and by 48 px with Shift. Home and End give the smallest and the largest width, and Enter gives the first width. After a fold, the focus is on the button that opens the list.
- Rail: each icon keeps its accessible name. The name shows beside the icon for the pointer and for the focus, so a person does not guess an icon.
- Narrow screen: the list is not on the page. The menu button of the page shows it over the page. The fold and the drag exist only from 1000 px. Escape, the close button and a press on the dim page return to the page, and the focus returns to the menu button.

## Notes

- The list keeps one order on each page. Only the open section and the mark change.
- A section with child pages opens in place, so a person sees the sections above and below it.
- The list has 3 slots. A product can fill each slot with a different part, or leave it out.
- A list with projects has the name of the workspace at its head and the account at its foot. Each of them is the trigger of `navigation/account-menu`. The box above the account holds the cards of the product, such as a card for news.
- The first width is 248 px. The rail is 60 px, for targets of 44 px.
- The steps of 16 px and 48 px for the arrow keys are a choice of the agent.
- The kit has a handle for the edge of a column. It keeps the width in the browser and has no largest width. This record needs a fixed range and a first width, so the edge is a local part.
- Drawn by the agent: the chevron of a section with child pages.
- The words are sample content.
- Local components: the edge that sets the width, the rail, and the label with the name of a rail icon.
