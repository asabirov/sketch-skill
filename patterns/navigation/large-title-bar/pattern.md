# Large title bar

Captured: 2026-12-18, from public pictures. An agent fixed the large title and the bar on 2027-01-01, after two owner notes and a study of 3 header forms. An agent added the state `long-title` on 2026-12-31, from an owner picture. An agent replaced the drawn search card with the window of `navigation/global-search`, and More with the sheet of `navigation/action-menu#phone-sheet`, on 2027-01-01, after a design review.
Best for: a phone app where each main page shows its name in large letters at the top, the name stays in view while the person scrolls, and the search is one pull away.
Platforms: mobile app
Row opens: on the record's own page. A result of the search closes the search and opens its page. The source shows neither. This is the designer's choice, and the sketch opens nothing.
Layer: page
Patterns: navigation/global-search; navigation/action-menu (state phone-sheet)
Related: `navigation/top-bar` is the bar of a signed-in product on each platform, with a search that always shows. `navigation/swipe-back` is the move of the Back button. The sketch shows Back as a toast, because the page has no page before it. `data/pull-to-refresh` is a pull down that loads new records. One page uses only one of the 2 pulls.

## States

- `large`: the top of the page. The bar is 52 px high and holds 3 things: Back at the left, the page icon (28 px) next to it, and More at the right. Back and More are round, with a 36 px disc and a 44 px target. The large title is 30 px. It starts 4 px under the bar, at the same left line as the list. The bar has no line. Opens on: the page. The capture shows the icon beside the title. The designer moved it into the bar, after two owner notes.
- `collapsed`: the page is scrolled, and the large title is under the bar. The name and a small arrow show in the bar, to the right of the icon. The name and the arrow are one button with the name "Page actions". A tap on it opens the sheet of More, in the same way as More. The icon stays where it was. The content fades at the lower edge of the bar. Opens on: a scroll past the large title.
- `long-title`: the top of a page with a long name. The large title wraps to 3 lines at 320, 390 and 430 px, and it ends with 3 dots after 4 lines. The page icon stays in the bar, and the words start at the left line of the list. Opens on: a page with a long name. The capture shows no long name. The owner chose the cut with 3 dots.
- `long-title-collapsed`: the page with the long name is scrolled, and the large title is under the bar. The name in the bar keeps one line and ends with 3 dots. The icon and the small arrow keep their size, and Back and More keep their 44 px. Opens on: a scroll past the large title of a page with a long name. The capture shows no long name, and the owner chose this cut.
- `pull-short`: the content is 50 px down. A circle with a small arrow shows at the top centre. A ring around the circle is half full. Opens on: a pull down of 20 px or more at the top of the page.
- `pull-ready`: the content is 110 px down. The circle is dark and shows the search icon. A release here opens the search. Opens on: a pull down of 100 px or more.
- `search`: the window of `navigation/global-search`, over a dim and blurred page. It has a search field, a row of kinds (All, Pages and Recipes), and a list of 3 examples. The empty field shows one example search, and the example changes every 3 s. The first row is marked, and it shows its action at the right. The list has a fixed height, so the window keeps its size. The window is as wide as the phone frame and starts 8 px from the top. The field takes the focus after the window opens. Opens on: the release of a pull of 100 px or more. The source card had the same job, with a list of places. The designer replaced it with the window of the library.
- `results`: the same window with typed words. The list shows the pages and the recipes that have the words in their names, in 2 groups. Each row shows the kind of its result whole, such as "Recipe", and a long name gives way with 3 dots. A click on a kind keeps only that group. The first result is marked, and Enter opens it. The last row searches in the text of each recipe. A clear mark (a cross in a filled circle) sits inside the field at the right, with a target of 44 px. Opens on: text in the search field.
- `no-result`: the list has the typed words, one line about what to change, and a button that searches in the text. The clear mark shows. Opens on: text with no match. The source shows no such state.
- `more-open`: a sheet rises from the lower edge, over a dim page. It is the sheet of `navigation/action-menu#phone-sheet`. It has a grab line, the title "Page actions", a Close button, and rows of the full width with an icon and a name: Edit recipes, Download recipes, a line, and Archive. Opens on: a tap on More, or on the name in the bar.

## Transitions

- `large` to `collapsed`, and back. Trigger: a scroll of the page. Moves: the large title moves with the content, at the same size. This move has no duration. When the large title is under the bar, the name and the small arrow fade in with the kit motion `open`, and they fade out with `close`. The icon does not move. estimated. The source shows no way back. The designer drew the same fade for it.
- `large` to `pull-short` and to `pull-ready`. Trigger: a pull down at the top of the page. Moves: the content follows the finger. The circle shows after 20 px, and its ring grows with the pull. At 100 px, the circle gets dark in one step. This move has no duration. estimated: the source shows about 20 points and about 100 points.
- `pull-ready` to `search`. Trigger: the release. Moves: the window goes from clear to solid and moves 8 px down, and the dim layer fades in with the kit motion `open`. 180 ms. The content settles back with `layout`. 300 ms. estimated: the values of `navigation/global-search`. The 300 ms is the designer's choice.
- `pull-short` to `large`. Trigger: a release before 100 px. Moves: the content settles back with the kit motion `layout`. estimated, the designer's choice. The source shows no such release.
- `search` to `results` and to `no-result`, and back. Trigger: each change of the text. Moves: none. The list changes at once.
- `results` and `no-result` to `search`. Trigger: a tap on the clear mark. Moves: none. The field empties and the list of examples shows at once. The focus stays on the field.
- `search`, `results` and `no-result` to `large`. Trigger: tap on a result, Escape, or a tap outside the window. Moves: the window goes at once. 0 ms. estimated, as in `navigation/global-search`.
- `large` to `more-open`, and back. Trigger: a tap on More or on the name in the bar, and Close, Escape or a tap on a row. Moves: the sheet rises from the lower edge, 240 ms, cubic-bezier(0.22, 1, 0.36, 1). The sheet closes at once. estimated, the values of `navigation/action-menu#phone-sheet`. The focus goes back to More.

## Hard cases

- No result: `no-result`. The window repeats the typed text, so the person sees a spelling error. It gives one next step.
- Short pull: `pull-short`. A release before 100 px opens nothing, and the content goes back.
- A pull in the middle of the page: the pull works only at the top of the page. At each other place, the same move scrolls the page.
- 2 pulls: do not put this pull on a page with a pull that loads new records.
- Short page: when the content is shorter than the screen, the page does not scroll, and the large title stays. The sketch has 24 rows, so its page scrolls at each screen height.
- Search from a scrolled page: in a product, the page keeps its place behind the window. The sketch goes back to the top.
- Phone keyboard: the window is at the top of the screen, so the keyboard does not cover the results. The sketch draws no keyboard.
- Keyboard: a pull has no keyboard form. The search opens by its address. The field takes the focus after the window opens, and the keyboard opens. Enter opens the first result. Escape closes the window, and the page takes the focus. The clear mark is in the tab order, and it empties the field and keeps the focus.
- Mouse: a mouse does not pull and selects text, and each state opens by its address. A mouse tap on the clear mark empties the field and keeps the focus.
- Screen reader: the large title is the heading of the page. The name in the bar is a button named "Page actions", and it takes no focus while the large title shows. The page icon is a mark, and a screen reader skips it. A status line says the number of results, or "No result". The page behind the open window or sheet is inert.
- Long title: the states `long-title` and `long-title-collapsed`. The large title wraps to more lines and keeps its size, so each page title has the same weight. The lines are balanced, so the last line is not one short word. After 4 lines, the title ends with 3 dots, and a screen reader reads the full name. The page icon sits in the bar, so the title never moves off the left line of the list. The name in the bar stays on one line and ends with 3 dots.
- Header spacing: the bar is 52 px high. The title starts 4 px under the bar, and the list starts 16 px under the title. The top of the list is 90 px from the top of the screen with a one-line name.
- The bar at rest is not empty: Back, the page icon and More. The icon is a mark and not a button, so it has no disc.
- Widths: the large title and the list share one left line at 320, 390 and 430 px, with a short name and with a long name.
- Scrollbar: the phone frame shows no scrollbar of the desktop. The page still scrolls by touch, wheel and keys.
- Many results: the list of the window has a fixed height, and it scrolls in its own box.
- Narrow screen: one phone frame. The bar keeps Back and More at 44 px each, and the icon and the name get the space between them.
- Wide screen: one phone frame of the same size in the centre. A border draws its sides from 600 px.
- Empty, error, loading and slow network: the source shows no such state. The search reads the names on the phone, so each letter gives its results at once.
- Hover and focus: each button, each result and the page that scrolls have a focus ring. The search field shows only its cursor on focus, and its ring only when the keyboard moves the focus. A result under the pointer has a grey fill.
- Reduced motion: the content still follows the finger. The window and the name in the bar show and go at once. The example words do not change.

## Notes

- The large title is content. It moves away with the page and does not get smaller. The page icon is in the bar, so it stays in view and the page keeps its mark. The name comes only when the large title is fully under the bar, so the name shows one time.
- The bar has no line. The content fades under it, so the bar and the page look like one surface.
- A pull is hidden: nothing on the page says that a pull opens the search. The circle with its ring teaches it during the first pull.
- The circle changes at the point where a release starts the search. The person sees the result of a release before the finger goes up.
- The search finds places, not text: pages and records by their names. The last row takes the same text to the full search. In the source, this row goes on with the search in a full page.
- The first result has a fill, because Enter opens it.
- The search window is the one of `navigation/global-search`, without its foot with keys, which shows only from 600 px in the library. The clear mark is the one addition.
- In the source, the bar holds Back and More, and the small title has an icon and a small arrow. The sketch keeps these. The icon now sits in the bar at rest, and the name comes to its right.
- In the source, the small arrow is under the circle, and the circle and the arrow get the accent colour at the point. The sketch draws the arrow in the circle and gives the circle a dark fill.
- The source shows the large title, the clear mark, the scroll up, the pull, the release after the point and the typed text. The designer drew the return of the large title, `pull-short` as a state with a release, `no-result` and the close of the window. The owner chose the pull-down search and `no-result`.
- Local components: the bar with its 2 titles, the small title button, and the mark of the pull. The search window and the sheet of More come from the library.
