# Global search

Captured: 2026-12-01, recorded by an agent
Best for: a business tool with many kinds of record, where a person goes from any screen to a page or a record by its name, without the menus.
Platforms: all
Row opens: on the record's own page. The search window closes, and the page of the row shows.
Patterns: none
Related: `settings/add-ons` has a search field with a short list below it, for one catalog. This record searches the whole product in a window over the page. `layouts/app-frame` holds the top bar with the search button.

## States

- `closed`: the page of the product. The top bar has a search button with an icon and words, and it has no outline. Opens on: the address of the page, Escape in the search window, or a click outside the window.
- `search-open`: a window over the dimmed page, near the top. It has a search field, a row of kinds, a list of example searches and a foot with the keys. The empty field shows one example search, and the example changes. The row of kinds scrolls sideways. The last kind in view fades, and an arrow button at the right end of the row goes to the next kinds. Each row of the list has an icon in a round pale tile. The first row is marked and shows its action at the right. The list has a fixed height, so the window keeps its size. Opens on: a click on the search button.
- `results`: the same window with typed words. The list shows the records that have the words, in groups by kind. A click on a kind keeps only that group. The source pictures show no such state, so the agent drew it. Opens on: typed words that fit a record.
- `no-results`: the list has one line that repeats the typed words, and one line about what to change. The source pictures show no such state, so the agent drew it. Opens on: typed words that fit no record.

## Transitions

- `closed` to `search-open`. Trigger: a click on the search button. Moves: the backdrop fades in and blurs the page (animation `search-overlay-enter`). 180 ms, cubic-bezier(0.16, 1, 0.3, 1). measured.
- `closed` to `search-open`. Trigger: the same click. Moves: the window goes from clear to solid and moves a little down (animation `search-card-enter`). 180 ms, cubic-bezier(0.2, 0, 0, 1). measured duration and easing. The movement of the window is estimated, because the capture read the timing and not the frames.
- `search-open`, the focus. Trigger: the search field gets the focus. Moves: the line below the field gets darker (border-bottom-color). 160 ms, ease-out. measured.
- `search-open`, the load. Trigger: the window opens before the examples are ready. Moves: rows of grey blocks pulse (animation `search-pulse`, opacity) until the examples show. 1000 ms for each pulse, ease. measured. The sketch shows the blocks for 500 ms.
- `search-open`, the example words. Trigger: a timer, while the field is empty. Moves: the example words move up and go clear, and the next words come from below (transform and opacity). 300 ms, ease-out. measured. The time between two changes is 3 s. estimated.
- `search-open` to `results` or `no-results`, and back. Trigger: typing in the field. Moves: the list changes in place. 0 ms, none. estimated.
- `search-open`, `results` or `no-results` to `closed`. Trigger: Escape, a click outside the window, or a click on a row. Moves: the window goes at once. 0 ms, none. estimated. The capture did not record the close.

## Hard cases

- Empty field: the list shows example searches, so the window is never empty and a new person learns what the search can find.
- Many kinds: the row of kinds scrolls sideways, and the page does not scroll.
- No result: the window keeps the field, the kinds and the typed words, so the person changes one of them.
- Narrow screen: the window takes the full width and starts near the top. The foot with the keys shows only from 600 px, because a phone has no such keys.
- Reduced motion: the window, the list and the example words show at once, and the example words do not change.

## Notes

- One field searches each kind of record and each page. The kinds are a filter below the field. They are not a choice before the search.
- The example words in the empty field change every few seconds. They teach the forms of search that the product reads.
- The marked row shows what Enter does, at its right end. The foot names the keys: the arrow keys move the mark, Enter opens the row, and Ctrl with Enter opens the row in a new tab. Escape closes the window, and the foot does not name it.
- The arrow button of the row of kinds hides at the end of the row and keeps its place. The capture did not press the button, so the agent chose this behaviour.
- Local components: `sketch-button quiet` is the search button of the top bar. `sketch-disc` is the round wash below each row icon. The glyph `transfer` is the icon of the main action.
- Parts of the source that the sketch leaves out: the product's own list of kinds and the icons of the source.
