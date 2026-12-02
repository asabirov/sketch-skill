# App frame

Captured: 2026-12-01, recorded by an agent
Best for: a business suite with many sections, where a person moves between sections all day and reaches the search, the main job, the news and their account from each page.
Row opens: no rows. The frame holds links to pages, and it holds no records.
Related: these parts sit inside this frame, and the sketch draws each in its closed form. `navigation/action-menu` is the menu of the main action. `navigation/account-menu` is the menu of the head of the side list. `navigation/product-switcher` changes the product. `navigation/sidebar-bookmarks` is the last group of the side list. `navigation/global-search` opens from the search button. `notifications/updates-panel` opens from the button of the product news. `navigation/account-menu` opens from the picture of the member. `communication/assistant-dock` opens from the round button, and `communication/assistant-page` opens from the link of the assistant in the side list. `settings/settings` draws the side list of the settings.

## States

- `home`: a side list at the left and a top bar above the page. The side list is on a pale ground with a thin line at its right edge. From the top it has the head with the workspace, the product switcher with 3 toggle buttons on a pale track, 3 links for each day, a thin line, the links of the sections, a thin line, and the bookmarks. One link has a plain count at its right end. 2 toggle buttons of the switcher and the button of the product news have a small dot that says "new". The top bar has no line below it. At its left end is a search button with no outline. At its right end, in this order, are the main action with an icon and no fill, the toggle that hides the amounts, the settings button, the button of the product news and the picture of the member. A button with rounded corners for the assistant floats at the bottom right. The page is one column in the middle. Opens on: the address of the product.
- `section-open`: a section with child pages is open in the side list. Its child links show below it on a vertical line. The open child page has a short thick mark on that line, and the section has no fill. Opens on: a click on a section that has child pages.
- `settings`: the top bar and the head of the side list stay. The rest of the side list changes to a back link and the sections of the settings, in groups with a small label each. Opens on: the settings button of the top bar.
- `menu-open`: below 1000 px, the side list is not on the page. A menu button in the top bar shows it over the page, with a close button. The source pictures show no narrow screen, so the agent drew this state. The search and the main action show only their icons there, and the settings link goes into the side list. Opens on: the menu button.

## Transitions

- `home` to `section-open`, and back. Trigger: a click on the section. Moves: the child links show at once, and the links below them go down. No other part moves. 0 ms, none. estimated. The capture has no record for this change.
- `home` to `settings`, and back. Trigger: the settings button, or the back link. Moves: the side list and the page change at once. 0 ms, none. estimated. The capture has no record for this change.
- `home` to `menu-open`, and back. Trigger: the menu button, or the close button. Moves: the side list shows at once. 0 ms, none. estimated.

## Hard cases

- Many sections: the side list has 2 groups. The first group has the links for each day. The second group has the sections, and a section with child pages opens in place.
- Long workspace name: the head cuts the name with 3 dots. The menu of the head shows the full name.
- Narrow screen: the page takes the full width. The top bar keeps the search and the main action, and it goes to 2 lines when they do not fit.
- Settings: the side list of the product goes, so the person sees only the sections of the settings. The back link is at the same place as the head.

## Notes

- The main action of the product is in the top bar of each page. A person starts the most common job without a search for it.
- The side list keeps one order on each page. Only the open section and the mark change.
- The settings use the same frame and change only the side list. So the settings feel like a part of the product, and the back link returns to the work.
- Local components: `sketch-button quiet` is the search button and the main action. `sketch-dot` is the mark on 2 toggle buttons and on the button of the product news. The glyphs `prompt`, `bookmark`, `eye-off`, `transfer`, `gear` and `megaphone` are icons of the frame. The `megaphone` is the button of the product news. The source opens the product news from a bell. The sketch keeps the bell for notifications, as `notifications/updates-panel` says. The `gear` is the wheel of the settings, because the settings icon of the kit looks like a sun.
- Drawn by the agent: the state `menu-open`, and the 4 groups of the settings in the sketch's own words.
- Parts of the source that the sketch leaves out: the tip that points at the product switcher. The tip is `onboarding/coachmark-tip`.
