# Large title bar

Captured: 2026-12-18, from public pictures. An agent added the state `long-title` on 2026-12-31, from an owner picture.
Best for: a phone app where each main page shows its name in large letters at the top, the name stays in view while the person scrolls, and the search is one pull away.
Platforms: mobile app
Row opens: on the record's own page. A result of the search closes the search and opens its page. The source shows neither. This is the designer's choice, and the sketch opens nothing.
Layer: page
Patterns: none
Related: `navigation/top-bar` is the bar of a signed-in product on each platform, with a search that always shows. `navigation/global-search` is the search window itself, with its groups and its keys. `data/pull-to-refresh` is a pull down that loads new records. One page uses only one of the 2 pulls.

## States

- `large`: the top of the page. A large title with an icon starts the content, at the left. The bar above holds only Back and More. The bar has no line. Opens on: the page.
- `collapsed`: the page is scrolled, and the large title is under the bar. A small title shows at the centre of the bar. The content fades at the lower edge of the bar. Opens on: a scroll past the large title.
- `long-title`: the page has a long name, and it is scrolled. The small title in the bar keeps one line and ends with 3 dots. Its icon and its small arrow keep their place, and Back and More keep their 44 px. The source shows no long name, and the owner chose this cut. Opens on: a scroll past the large title of a page with a long name.
- `pull-short`: the content is 50 px down. A circle with a small arrow shows at the top centre. A ring around the circle is half full. Opens on: a pull down of 20 px or more at the top of the page.
- `pull-ready`: the content is 110 px down. The circle is dark and shows the search icon. A release here opens the search. Opens on: a pull down of 100 px or more.
- `search`: a card at the top of the screen, over a dim page. The card holds the search field, a Close button and a "Recent" list of 4 places. The current page has a check at the right. A quiet hint line closes the card under the list. The field takes the focus after the card opens. Opens on: the release of a pull of 100 px or more.
- `results`: the card shows each place that has the typed text in its name. Each result names its kind. The first result has a fill. The last row searches in the text of each record. A clear mark (a cross in a filled circle) sits inside the field at the right. Opens on: text in the search field.
- `no-result`: the card says that no place has the typed text in its name. It says what to do, and it has a button that searches in the text. A clear mark (a cross in a filled circle) sits inside the field at the right. Opens on: text with no match. The source shows no such state. The designer drew it.

## Transitions

- `large` to `collapsed`, and back. Trigger: a scroll of the page. Moves: the large title moves with the content, at the same size. This move has no duration. When the large title is under the bar, the small title fades in with the kit motion `open`, and it fades out with `close`. estimated. The source shows no way back. The designer drew the same fade for it.
- `large` to `pull-short` and to `pull-ready`. Trigger: a pull down at the top of the page. Moves: the content follows the finger. The circle shows after 20 px, and its ring grows with the pull. At 100 px, the circle gets dark in one step. This move has no duration. estimated: the source shows about 20 points and about 100 points.
- `pull-ready` to `search`. Trigger: the release. Moves: the card fades in with the kit motion `open`. 120 ms. The dim layer comes with `open`. 120 ms. The content settles back with `layout`. 300 ms. estimated: the source shows 130 to 170 ms for the card. The 300 ms is the designer's choice.
- `pull-short` to `large`. Trigger: a release before 100 px. Moves: the content settles back with the kit motion `layout`. estimated, the designer's choice. The source shows no such release.
- `search` to `results` and to `no-result`, and back. Trigger: each change of the text. Moves: none. The list changes at once.
- `results` and `no-result` to `search`. Trigger: a tap on the clear mark. Moves: none. The field empties and the Recent list shows at once. The focus stays on the field.
- `search`, `results` and `no-result` to `large`. Trigger: tap on Close, a tap outside the card, Escape, or tap on a result. Moves: the card fades out with the kit motion `close`. 100 ms. The dim layer fades with `close`. 100 ms. estimated, the designer's choice. The source shows no close.

## Hard cases

- No result: `no-result`. The card repeats the typed text, so the person sees a spelling error. It gives one next step.
- Short pull: `pull-short`. A release before 100 px opens nothing, and the content goes back.
- A pull in the middle of the page: the pull works only at the top of the page. At each other place, the same move scrolls the page.
- 2 pulls: do not put this pull on a page with a pull that loads new records.
- Short page: when the content is shorter than the screen, the page does not scroll, and the large title stays. The sketch has 24 rows, so its page scrolls at each screen height.
- Search from a scrolled page: in a product, the page keeps its place behind the card. The sketch goes back to the top.
- Phone keyboard: the card is at the top of the screen, so the keyboard does not cover the results. The sketch draws no keyboard.
- Keyboard: a pull has no keyboard form. The search opens by its address. The field takes the focus after the card opens, and the keyboard opens. Enter opens the first result. Escape closes the card, and the page takes the focus. The clear mark is in the tab order, and it empties the field and keeps the focus.
- Mouse: a mouse does not pull and selects text, and each state opens by its address. A mouse tap on the clear mark empties the field and keeps the focus.
- Screen reader: the large title is the heading of the page. The small title is a copy for the eye, and a screen reader does not read it. A status line says the number of results, or "No result". The page behind the open card is inert.
- Long title: the `long-title` state. The large title wraps to more lines. The small title stays on one line and ends with 3 dots.
- Many results: the card is at most as high as the page, and it scrolls in its own box.
- Narrow screen: one phone frame. The bar keeps Back and More at 44 px each, and the small title gets the space between them.
- Wide screen: one phone frame of the same size in the centre. A border draws its sides from 600 px.
- Empty, error, loading and slow network: the source shows no such state. The search reads the names on the phone, so each letter gives its results at once.
- Hover and focus: each button, each result and the page that scrolls have a focus ring. The search field shows only its cursor on focus, and its ring only when the keyboard moves the focus. A result under the pointer has a grey fill.
- Reduced motion: the content still follows the finger. The card and the small title show and go at once.

## Notes

- The large title is content. It moves away with the page and does not get smaller. The small title comes only when the large title is fully under the bar, so the name shows one time.
- The bar has no line. The content fades under it, so the bar and the page look like one surface.
- A pull is hidden: nothing on the page says that a pull opens the search. The circle with its ring teaches it during the first pull.
- The circle changes at the point where a release starts the search. The person sees the result of a release before the finger goes up.
- The search finds places, not text: pages and records by their names. The last row takes the same text to the full search. In the source, this row goes on with the search in a full page.
- The first result has a fill, because Enter opens it.
- In the source, the bar holds Back and More, and the small title has an icon and a small arrow. The sketch keeps these.
- In the source, the small arrow is under the circle, and the circle and the arrow get the accent colour at the point. The sketch draws the arrow in the circle and gives the circle a dark fill.
- The source shows the large title, the check on the current page, the hint line, the clear mark, the scroll up, the pull, the release after the point and the typed text. The designer drew the return of the large title, `pull-short` as a state with a release, `no-result` and the close of the card. The owner chose the pull-down search and `no-result`.
- Local components: the bar with its 2 titles, the mark of the pull, and the search card.
