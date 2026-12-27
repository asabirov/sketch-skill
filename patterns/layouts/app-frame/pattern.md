# App frame

Captured: 2026-12-01, recorded by an agent. An agent added the state `side-list-frame-loading` on 2026-12-25 and the slot `page-tabs` on 2026-12-27.
Best for: a signed-in product with sections, where a person moves between the sections all day and each page keeps the same frame.
Platforms: all
Layer: page
Row opens: no rows. The frame holds links to pages, and it holds no records.
Patterns: communication/assistant; navigation/account-menu; navigation/product-switcher; navigation/side-list; navigation/sidebar-shortcuts; navigation/top-bar
Related: `layouts/work-panel` is the panel with its own strip of tabs, the same kit part as the tab bar of the slot page-tabs. `layouts/focus-page` is the page of one task, which leaves this frame. `settings/settings` is the page that the frame opens for the settings.

## Slots

- `main`: one region of the product. Each frame has it.
- `side`: `navigation/side-list`. From 1000 px it is a column of 248 px at the left. Below 1000 px it is not on the page, and a menu button shows it over the page.
- `top`: `navigation/top-bar`. One line above the page.
- `page-tabs` (optional): a tab bar at the top of the page column, above the top bar, for the open pages. Each tab has a close button. A plus button after the tabs opens a new page. The strip of tabs is the kit part `sketch-strip`, which `layouts/work-panel` uses too, so both tab bars look and act the same. Each close button is 44 px wide and 44 px high. The strip scrolls sideways and does not wrap. The plus button stays in view. A link that opens a page with no tab shows that page in the open tab. In the states `panel-closed` and `panel-open`, the sketch draws a plain box with the name of the slot. In the states `section-selected`, `menu-open` and `frame-loading`, it draws the real strip. Use it when a person keeps more than one page open and moves between them, such as documents, records or projects. Do not use it when a person works on one page at a time, or when the side list already holds all the pages. On a phone, 5 or more open pages are slow to use in a strip. Give such a product the side list or the slot `tabs`.
- `panel` (optional): a panel at the right edge, such as an assistant or the details of a record. `communication/assistant` or one region fills it. From 1000 px it is a column of 320 px beside the page. Below 1000 px it lies over the page.
- `foot` (optional): a line at the foot of the window, such as a status. The sketch draws a plain box. It scrolls with the page.
- `tabs` (optional): a tab bar at the bottom edge of a phone screen, for 3 to 5 sections. It takes the place of the side list below 600 px. The menu button stays for a product with more than 5 sections.

The sketch draws a slot as a plain box with its name. In a state that goes across 2 slots, the sketch draws the real parts. The function `set_slots` of the sketch turns each optional slot on or off, and the address can name the slots, such as `?slots=page-tabs,foot`. With no such value, the 4 slots are on. A slot that is off is not on the page, so the other parts fill its space with no gap, no empty box and no broken line. The slot `page-tabs` is the tab bar of the open pages, and the slot `tabs` is the tab bar of a phone. They are 2 slots.

From 1000 px, the head of the side list, the page tabs and the head of the panel are one line of 61 px, with one pale line below it. When the page tabs are off, the top bar takes that line. Each part keeps its height when its neighbours change.

## States

- `side-list-and-top-bar-panel-closed`: the frame at rest. The side list, the top bar and the page are plain boxes with their names. The foot is at the end of the page. A button of the page opens the panel. Below 1000 px, the side list is not on the page, and a menu button stands before the box of the top bar. On a phone, the tab bar is at the bottom edge. Opens on: the address of the product, or the close button of the panel.
- `side-list-and-top-bar-panel-open`: the panel is a column at the right, from the top of the window to its bottom. It has a title, a close button and a plain box. The page is narrower. Below 1000 px, the panel lies over the page, and on a phone it takes the full width. Opens on: the button of the page.
- `side-list-and-top-bar-section-selected`: the side list is real. One link has the mark, and the title of the page names the same section. A child page has a short thick mark on the vertical line of its section, and the tab of its section has the mark too. The page below the title is a plain box. Opens on: a click on a link of the side list or on a tab.
- `side-list-and-top-bar-menu-open`: below 1000 px, the side list lies over the page with a close button in its head. On a phone it takes the full width. From 1000 px, this state is the same as `side-list-and-top-bar-section-selected`. Drawn by the agent. Opens on: the menu button.
- `side-list-panel-closed`: the same frame with no top bar. The page starts at the top of the window. Below 1000 px, a short line with the menu button and the name of the product stands above the page. Opens on: the address of the product, or the close button of the panel.
- `side-list-panel-open`: the panel beside the page, as in `side-list-and-top-bar-panel-open`. Opens on: the button of the page.
- `side-list-section-selected`: the real side list with the mark, and the title of the page. Opens on: a click on a link of the side list or on a tab.
- `side-list-menu-open`: below 1000 px, the side list lies over the page. Opens on: the menu button of the short line.
- `side-list-frame-loading`: the frame is whole before the page comes. The side list is real and has its mark. Pale blocks stand in the place of the title and the content of the page: one short thick block, lines, and one large block. The foot and the tab bar are in their places. Drawn by the agent. Opens on: the address of the product on a slow network.
- `top-bar-panel-closed`: the frame with no side list. The top bar is a plain box, and the page takes the full width of the window. Opens on: the address of the product, or the close button of the panel.
- `top-bar-panel-open`: the panel beside the page, as in `side-list-and-top-bar-panel-open`. Opens on: the button of the page.
- `top-bar-section-selected`: the top bar is real at its left end. It has the name of the product and 4 sections as links, and one link has the mark. The other parts of the bar are a plain box. The title of the page names the section. Opens on: a click on a section of the bar or on a tab.
- `top-bar-menu-open`: below 1000 px, a Menu button of the bar shows the 4 sections as a list below the bar, and the page goes down. From 1000 px, this state is the same as `top-bar-section-selected`. Opens on: the Menu button.

## Transitions

- `panel-closed` to `panel-open` of each variation, and back. Trigger: the button of the page, or the close button of the panel. Moves: the panel shows at once, and the page gets narrower at once. The focus goes to the close button, and back to the button of the page. 0 ms, none. estimated. A motion for it needs a round of its own.
- `section-selected` of each variation. Trigger: a click on a link of the side list, of the top bar or of the tab bar. Moves: the mark and the title of the page change at once. 0 ms, none. estimated.
- `side-list-frame-loading` to `side-list-section-selected`. Trigger: a click on a link of the side list or of the tab bar, which brings the content of the page. Moves: the title and the page take the place of the pale blocks at once. 0 ms, none. estimated.
- `section-selected` to `menu-open` of each variation, and back. Trigger: the menu button, the close button, or a click on a link of the open list. Moves: the side list shows at once. 0 ms, none. estimated.

## Hard cases

- Many sections: `navigation/side-list` has groups, and a section with child pages opens in place. The tab bar shows only 3 to 5 sections, and the menu button shows the other sections.
- Narrow screen: the page takes the full width. The side list and the panel lie over the page, one at a time.
- Panel: the button of the page goes when the panel is open, so it does not lie on the panel.
- Page tabs: below 1000 px the strip scrolls sideways and does not wrap. A strip with more tabs than it has room for fades at the end that hides tabs. A tab keeps the width of a name that fits, and a longer name ends with 3 dots at 168 px. The open tab is always in view.
- Page tabs and the side list: a click on a link of the side list shows the page in its tab, or in the open tab when it has none. The mark of the side list and the open tab name the same page.
- Keyboard, the strip: Arrow left and Arrow right move the focus along the tabs, Home and End go to the first and the last tab, Enter opens the tab, and Delete closes it, as in `layouts/work-panel`.
- Foot and a short page: the foot stays at the bottom edge of the window, because the page takes the free height.
- No optional slot: the frame is only the side list, the top bar and the page. With `?slots=` the sketch shows this frame.
- Slow network: the frame does not wait for the page. Each link of the side list and of the tab bar works while the page loads, and the pale blocks do not move.
- Keyboard: the menu button, the button of the page and each close button are links to a state, so Enter works on each. After a change, the focus is on the control that reverses it.

## Variations

- `side-list-and-top-bar`: a list beside the page and a bar above it. Use it when a suite has many sections, and the search and the main action must be on each page. States: `side-list-and-top-bar-panel-closed`, `side-list-and-top-bar-panel-open`, `side-list-and-top-bar-section-selected`, `side-list-and-top-bar-menu-open`. File: sketch.html.
- `side-list`: only the list. Use it when a tool has up to 10 sections and no action that each page needs. States: `side-list-panel-closed`, `side-list-panel-open`, `side-list-section-selected`, `side-list-menu-open`, `side-list-frame-loading`. File: sketch-side-list.html.
- `top-bar`: only the bar, with the sections in it. Use it when a product has up to 5 sections, and each page needs the full width. States: `top-bar-panel-closed`, `top-bar-panel-open`, `top-bar-section-selected`, `top-bar-menu-open`. File: sketch-top-bar.html.

The 3 scenario sentences are for the owner to confirm.

## Notes

- The frame keeps one order on each page. Only the mark, the title and the page change.
- The slot contract: a part in `main` and in `side` has the state `section-selected`. A part in `side` also has `narrow`. A part in `top` and in `panel` has `panel-open` and `panel-closed`.
- The settings leave the frame. The frame opens `settings/settings`, which has its own side list.
- The tab bar of a phone is a kit `sketch-nav` with the layout of the phone tab bar of the kit shell.
- The page tabs are the kit part `sketch-strip`, as in `layouts/work-panel`: a tab is from 128 px to 168 px wide, the close button shows on the open tab and below the pointer, and the plus button is outside the strip. The kit script sizes the tabs and moves the focus with the keys. The sketch gives it only the selection of a page.
- Drawn by the agent: the slot `page-tabs`, with the rule that a page with no tab opens in the open tab, and the line of 61 px that the heads share.
- Drawn by the agent: the states `menu-open`, the state `side-list-frame-loading`, the panel with its title and close button, and the button "Open the panel".
- The pale blocks of `side-list-frame-loading` are the kit `sketch-skeleton`. Only the variation `side-list` has this state.
- The parts of the first sketch of this frame are now in `navigation/side-list` and `navigation/top-bar`.
