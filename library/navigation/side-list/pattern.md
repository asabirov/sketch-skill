# Side list

Captured: 2026-12-02, recorded by an agent from the record of `layouts/app-frame`. The agent read no new page.
Best for: a signed-in product where a person moves between sections, child pages and groups from a list at the side of the frame.
Row opens: on the record's own page. A link of the list opens its page in the main slot of the frame.
Related: `layouts/app-frame` holds this list in its `side` slot. `navigation/top-bar` is the bar above the page. `navigation/account-menu` fills the head of the list, `navigation/product-switcher` fills the switcher, and `navigation/sidebar-bookmarks` fills the last group. The sketch draws each of the 3 as a plain box.

## States

- `sections`: a column of 248 px on a pale ground, with a thin line at its right edge. From the top it has the head, the product switcher, 3 links for each day, a thin line, the 5 links of the sections, a thin line, and the bookmarks. Each link has an icon before its name. The link of the open page has a wash and bold words. One link has a plain count at its right end. A section with child pages has a chevron at its right end. Opens on: the address of the product.
- `section-selected`: a section with child pages is open. Its child links show below it on a vertical line, and its chevron points up. The open child page has a short thick mark on that line, and the section has no wash. Opens on: a click on a section that has child pages.
- `narrow`: the list takes the full width of a phone and lies over the page. A close button stands at the right of the head. The source shows no narrow screen, so the agent drew this state. Opens on: the menu button of the frame, below 1000 px.

## Transitions

- `sections` to `section-selected`, and back. Trigger: a click on the section. Moves: the child links show at once, and the links below them go down. No other part moves. 0 ms, none. estimated. The record of `layouts/app-frame` has no value for this change.
- A link gets the mark. Trigger: a click on a link with no child pages. Moves: the wash goes to that link at once. 0 ms, none. estimated.
- `sections` to `narrow`, and back. Trigger: the menu button of the frame, or the close button. Moves: the list shows at once. 0 ms, none. estimated.

## Hard cases

- Many sections: the list has groups, with a thin line between them. The first group has the links for each day. The second group has the sections, and a section with child pages opens in place.
- Long name: a link keeps one line and cuts its name. The page of the link shows the full name.
- One open page: only one link has the mark. When a child page is open, the mark is on the child link and not on its section.
- Count: a count stands at the right end of its link, as a plain number. Its accessible name says what it counts.
- Keyboard: Tab goes from link to link in the reading order. Enter on a section with child pages opens it, and the focus stays on the section.
- Narrow screen: the list is not on the page. A menu button of the frame shows it, and the close button returns to the page.

## Notes

- The list keeps one order on each page. Only the open section and the mark change.
- A section with child pages opens in place, so a person sees the sections above and below it.
- The list has 3 slots. A product can fill each slot with a different part, or leave it out.
- Drawn by the agent: the chevron of a section with child pages, and the state `narrow`. The source has no chevron.
- The words are sample content.
