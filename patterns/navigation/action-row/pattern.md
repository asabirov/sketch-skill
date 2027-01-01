# Action row with a More menu

Captured: 2026-11-25, recorded by an agent. An agent added the phone states on 2026-12-31, from an owner picture.
Best for: the top of an overview page, where a person starts the most common jobs of the product without a menu.
Platforms: all
Row opens: no rows.
Patterns: none
Related: `analytics/summary-card` holds one direct action for one part of the product. `analytics/balance-card` is often the first card below this row.

## Scenarios

- Start the most common job with one click on the filled main action.
- Start a less common job from an outlined action.
- On a narrow screen, reach the actions that do not fit through More.
- Change the page, such as its cards, from the page action at the right end.

## States

- `actions`: one filled main action, 4 outlined actions with an icon each, and a page action at the right end. Opens on: the address of the page.
- `more-open`: in a narrower space, the row keeps the actions that fit. More holds the others, in the same order. Opens on: a click on More.
- `narrow`: at about 360 px, the row holds only the main action, More and the page action. Opens on: a narrow screen or a narrow column.
- `narrow-more`: More lists all 4 outlined actions. Opens on: a click on More in the `narrow` state.
- `action-started`: the action opens its own form. The sketch shows a line of text in its place. Opens on: a click on an action.
- `phone-tiles`: the form of the row on a phone. 3 tiles of the same width stand side by side, each with an icon above its name: Request, Send and More. No tile is filled. Below the tiles, one row for each longer job. A row has an icon in a small box, a bold name, one quiet line of help and a chevron at the right. The sketch draws only this part, with no page around it. Opens on: the page of an account on a phone.
- `phone-tiles-hover`: the tile Send and the first row have a wash. The source shows no hover. Opens on: the pointer on a tile or on a row.
- `phone-tiles-focus`: the tile Send and the first row have the focus outline of the kit. The source shows no focus. Opens on: Tab to a tile or to a row.
- `phone-tiles-pressed`: the tile Send and the first row have a darker fill and sit 1 px lower. The source shows no press. Opens on: a press on a tile or on a row.
- `phone-tiles-narrow`: the part is 320 px wide. The 3 tiles get narrower and keep one row. The source shows no narrow screen. Opens on: a small phone.
- `phone-tiles-long-text`: the line of help of the first row is long. It goes to 3 lines, the row gets taller, and the chevron stays at the centre of its height. The source shows no long text. Opens on: a long line of help.
- `phone-tiles-waiting`: one quiet line above the tiles says "Updating balance". The 3 tiles are pale and take no press. The rows stay in use. The source shows no such state. Opens on: a read of the balance with no answer yet.
- `phone-quick-send`: a second form of the row on a phone, for a job with a person. A small title, "Quick send", has the link "See all" at its right. Below it, one round button with a plus and the name "Add", then one round picture with the initials and the first name of each of 4 people. The sketch draws only this row. Opens on: the home page of the app on a phone.

## Transitions

- `actions` to `more-open`. Trigger: a click on More. Moves: nothing. The menu shows at once. measured.
- `actions` to `narrow`. Trigger: the width changes. Moves: nothing. The actions move into More at once. estimated.
- `phone-tiles` to `phone-tiles-hover` and to `phone-tiles-pressed`, and back. Trigger: the pointer or a press. Moves: nothing. The fill changes at once. 0 ms, none. estimated.
- `phone-tiles` to `phone-tiles-waiting`, and back. Trigger: a read of the balance starts or ends. Moves: nothing. The line shows and the tiles change at once. 0 ms, none. estimated.

## Hard cases

- Long labels: the row measures the real widths, so a long label moves more actions into More.
- One action only: the row shows no More.
- Translation: the order stays the same in More, so a person finds an action in the same place.
- Touch screen: each button has a target of 44 px.
- Narrow screen: the source shows only the main action and More at 390 px. The sketch uses the same rule at every width, not only on a phone.
- Phone app: the `phone-tiles` states. A phone app with 3 jobs of the same weight gives each job a tile, and no tile is filled. With more than 3 jobs, the third tile is More.
- A tile has its name below its icon, because 3 tiles in one row have no room for a name beside the icon. Each name is one short word.
- Slow network on a phone: the `phone-tiles-waiting` state. The tiles take no press while the balance is not current. The rows stay in use, because they need no balance.
- Empty, error and loading on a phone: the page shows `data/empty-state` or `data/loading-state` in the place of the tiles and the rows.
- People in `phone-quick-send`: the row shows at most 4 people and the button Add. The link "See all" opens the full list. With no people, the row shows only Add.

## Notes

- Only the main action is filled, so the eye finds the main job first. The main action never goes into More.
- The row moves actions into More from the end. Put the actions in the order of use.
- The page action, such as Customize, is not a job. It stays apart, at the right end.
- Left out, because only the source has them: the names of the source's own jobs and its icons.
- On a phone, the tiles hold the jobs that a person starts and finishes in one step. The rows hold the jobs that open a page of their own, so each row has a chevron.
- In `phone-quick-send`, each person is one button. Its accessible name says the job, such as "Send to Ben".
