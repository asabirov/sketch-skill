# App frame

Captured: 2026-12-01, recorded by an agent. The foot: 2026-12-02, recorded by an agent from a public page, signed out.
Best for: a signed-in product with sections, where a person moves between the sections all day and each page keeps the same frame.
Row opens: no rows. The frame holds links to pages, and it holds no records.
Related: `navigation/side-list` fills the `side` slot, and `navigation/top-bar` fills the `top` slot. `communication/assistant-dock` can fill the `panel` slot. `layouts/task-page` is the page of one task, which leaves this frame. `settings/settings` is the page that the frame opens for the settings.

## Slots

- `main`: one region of the product. Each frame has it.
- `side`: `navigation/side-list`. From 1000 px it is a column of 248 px at the left. Below 1000 px it is not on the page, and a menu button shows it over the page.
- `top`: `navigation/top-bar`. One line above the page.
- `panel` (optional): a panel at the right edge, such as an assistant or the details of a record. `communication/assistant-dock` or one region fills it. From 1000 px it is a column of 320 px beside the page. Below 1000 px it lies over the page.
- `float` (optional): a round button at the bottom right that opens the panel. It needs the slot `panel`. With no float button, a control of the product opens the panel, and the sketch shows a button in the page for it.
- `foot` (optional): a line at the end of the page, with a logo, a company line and 8 links. It scrolls with the page.
- `tabs` (optional): a tab bar at the bottom edge of a phone screen, for 3 to 5 sections. It takes the place of the side list below 600 px. The menu button stays for a product with more than 5 sections.

The sketch draws a slot as a plain box with its name. In a state that goes across 2 slots, the sketch draws the real parts. The function `set_slots` of the sketch turns each optional slot on or off, and the address can name the slots, such as `?slots=foot,tabs`. With no such value, the 4 slots are on.

## States

- `side-list-and-top-bar-panel-closed`: the frame at rest. The side list, the top bar and the page are plain boxes with their names. The foot is at the end of the page. The round button floats at the bottom right. Below 1000 px, the side list is not on the page, and a menu button stands before the box of the top bar. On a phone, the tab bar is at the bottom edge, and the round button stands above it. Opens on: the address of the product, or the close button of the panel.
- `side-list-and-top-bar-panel-open`: the panel is a column at the right, from the top of the window to its bottom. It has a title, a close button and a plain box. The page is narrower, and the round button is gone. Below 1000 px, the panel lies over the page, and on a phone it takes the full width. Opens on: the round button.
- `side-list-and-top-bar-section-selected`: the side list is real. One link has the mark, and the title of the page names the same section. A child page has a short thick mark on the vertical line of its section, and the tab of its section has the mark too. The page below the title is a plain box. Opens on: a click on a link of the side list or on a tab.
- `side-list-and-top-bar-menu-open`: below 1000 px, the side list lies over the page with a close button in its head. On a phone it takes the full width. From 1000 px, this state is the same as `side-list-and-top-bar-section-selected`. The source pictures show no narrow screen, so the agent drew this state. Opens on: the menu button.
- `side-list-panel-closed`: the same frame with no top bar. The page starts at the top of the window. Below 1000 px, a short line with the menu button and the name of the product stands above the page. Opens on: the address of the product, or the close button of the panel.
- `side-list-panel-open`: the panel beside the page, as in `side-list-and-top-bar-panel-open`. Opens on: the round button.
- `side-list-section-selected`: the real side list with the mark, and the title of the page. Opens on: a click on a link of the side list or on a tab.
- `side-list-menu-open`: below 1000 px, the side list lies over the page. Opens on: the menu button of the short line.
- `top-bar-panel-closed`: the frame with no side list. The top bar is a plain box, and the page takes the full width of the window. Opens on: the address of the product, or the close button of the panel.
- `top-bar-panel-open`: the panel beside the page, as in `side-list-and-top-bar-panel-open`. Opens on: the round button.
- `top-bar-section-selected`: the top bar is real at its left end. It has the name of the product and 4 sections as links, and one link has the mark. The other parts of the bar are a plain box. The title of the page names the section. Opens on: a click on a section of the bar or on a tab.
- `top-bar-menu-open`: below 1000 px, a Menu button of the bar shows the 4 sections as a list below the bar, and the page goes down. From 1000 px, this state is the same as `top-bar-section-selected`. Opens on: the Menu button.

## Transitions

- `panel-closed` to `panel-open` of each variation, and back. Trigger: the round button, or the close button of the panel. Moves: the panel shows at once, and the page gets narrower at once. The focus goes to the close button, and back to the round button. 0 ms, none. estimated. No source has this panel. A motion for it needs a round of its own.
- `section-selected` of each variation. Trigger: a click on a link of the side list, of the top bar or of the tab bar. Moves: the mark and the title of the page change at once. 0 ms, none. estimated. The capture has no record for this change.
- `section-selected` to `menu-open` of each variation, and back. Trigger: the menu button, the close button, or a click on a link of the open list. Moves: the side list shows at once. 0 ms, none. estimated.
- Each state. Trigger: the pointer on a link of the foot. Moves: the link gets a line below it and a darker colour at once. 0 ms, none. measured.

## Hard cases

- Many sections: `navigation/side-list` has groups, and a section with child pages opens in place. The tab bar shows only 3 to 5 sections, and the menu button shows the other sections.
- Narrow screen: the page takes the full width. The side list and the panel lie over the page, one at a time.
- Panel and float button: the round button goes when the panel is open, so it does not lie on the panel.
- Tab bar and float button: on a phone, the round button stands above the tab bar.
- Foot in a narrow column: below 800 px of column width, the links come first, centred on 2 or 3 lines, and the logo with the company line stands centred below them. The source changes at 1012 px of window width.
- Foot and a short page: the foot stays at the bottom edge of the window, because the page takes the free height.
- No optional slot: the frame is only the side list, the top bar and the page.
- Keyboard: the menu button, the round button and each close button are links to a state, so Enter works on each. After a change, the focus is on the control that reverses it.

## Variations

- `side-list-and-top-bar`: a list beside the page and a bar above it. Use it when a suite has many sections, and the search and the main action must be on each page. States: `side-list-and-top-bar-panel-closed`, `side-list-and-top-bar-panel-open`, `side-list-and-top-bar-section-selected`, `side-list-and-top-bar-menu-open`.
- `side-list`: only the list. Use it when a tool has up to 10 sections and no action that each page needs. States: `side-list-panel-closed`, `side-list-panel-open`, `side-list-section-selected`, `side-list-menu-open`.
- `top-bar`: only the bar, with the sections in it. Use it when a product has up to 5 sections, and each page needs the full width. States: `top-bar-panel-closed`, `top-bar-panel-open`, `top-bar-section-selected`, `top-bar-menu-open`.

The 3 scenario sentences are for the owner to confirm.

## Notes

- The frame keeps one order on each page. Only the mark, the title and the page change.
- The slot contract: a part in `main` and in `side` has the state `section-selected`. A part in `side` also has `narrow`. A part in `top` and in `panel` has `panel-open` and `panel-closed`.
- The settings leave the frame. The frame opens `settings/settings`, which has its own side list.
- The foot comes from a public page. In the source, each item is small muted text, one logo stands before the company line, and the last item opens the cookie choices. The sketch gives each link a target of 44 px. The company name and the year are sample content.
- The tab bar is a kit `sketch-nav` with the layout of the phone tab bar of the kit shell. The round button is a kit icon button with a frame.
- Drawn by the agent: the states `menu-open`, the panel with its title and close button, and the button "Open the panel" for a frame with no float button.
- The parts of the first sketch of this frame are now in `navigation/side-list` and `navigation/top-bar`.
