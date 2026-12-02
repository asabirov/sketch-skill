# Top bar

Captured: 2026-12-02, recorded by an agent from the record of `layouts/app-frame`. The agent read no new page.
Best for: a signed-in product where a person reaches the search, the main action, the news and the account from a bar at the top of the frame.
Row opens: no rows. Each button of the bar opens a panel below it.
Related: `layouts/app-frame` holds this bar in its `top` slot. `navigation/side-list` is the list beside the page. `navigation/global-search` fills the panel of the search, `navigation/action-menu` fills the menu of the main action, `notifications/updates-panel` fills the panel of the news, and `navigation/account-menu` fills the menu of the account. The sketch draws each of the 4 as a plain box.

## States

- `panel-closed`: one bar across the top of the frame, with a line below it. At its left end is the search button with an icon and the words "Search for anything". At its right end, in this order, are the main action with an icon and its name, the button of the product news, and the picture of the member. Below 1000 px, a menu button for the side list is the first part of the bar. Opens on: each page of the product.
- `panel-open`: the panel of the product news is open below its button, and the button has a fill. The panel lies over the page, and no part moves. Each other button opens its own panel in the same way. Opens on: a click on the search, the main action, the news or the account.
- `with-sections`: the bar also has the name of the product and 4 section links, before the search. The link of the open section has a wash and bold words. Below 1000 px, a Menu button takes the place of the links, and it shows them below the bar. The source shows no such bar, so the agent drew this state for a frame with no side list. Opens on: each page of a product whose frame has no side list.

## Transitions

- `panel-closed` to `panel-open`, and back. Trigger: a click on a button of the bar, a click outside the panel, or Escape. Moves: the panel shows and goes at once, and the button gets and loses its fill. 0 ms, none. estimated. The record of `layouts/app-frame` has no value for this change.
- One panel to a different panel. Trigger: a click on a different button of the bar. Moves: the open panel goes, and the new panel shows at once. 0 ms, none. estimated.
- In `with-sections`, below 1000 px. Trigger: a click on Menu. Moves: the section links show below the bar at once, and the page goes down. 0 ms, none. estimated.

## Hard cases

- One panel at a time: a click on a second button closes the first panel.
- Narrow screen: below 600 px the search and the main action show only their icons. Each keeps its words as its accessible name.
- More than 5 sections: the bar has no room for them. Use a frame with a side list.
- Long name of the main action: the button keeps one line, and the bar goes to 2 lines.
- Keyboard: Tab goes through the bar from left to right. Enter opens a panel, and the focus goes into it. Escape closes the panel and gives the focus back to its button.
- News that the person did not read: the kit has no mark for it yet. The accessible name of the button says it, such as "Product news, 2 new".

## Notes

- The main action of the product is in the bar of each page. A person starts the most common job without a search for it.
- The search stands at the left end, and the 3 other parts stand at the right end. So the bar keeps its order when the page changes.
- Each button names what it opens, and the panel belongs to a different pattern. A product can fill a slot with a different part, or leave it out.
- Kit controls in the place of the source's own: the search and the main action are kit buttons with an outline. The source draws them with no outline. The bell is the kit icon for the news. The source uses a glyph of its own.
- Parts of the source that the sketch leaves out: the toggle that hides the amounts, the settings button, and the dot that says "new".
- The words are sample content.
