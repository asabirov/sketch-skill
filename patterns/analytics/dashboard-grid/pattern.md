# Dashboard grid

Captured: 2026-11-25, recorded by an agent
Best for: a dashboard where each person adds, removes and reorders cards across screen widths.
Platforms: all
Row opens: no rows. Each card shows a title and the body of its kind. The arrow control of a card opens the detail page of that card.
Patterns: analytics/summary-card; analytics/time-chart
Related: the template `data/list-card-grid` shows records that people find by picture.

## Scenarios

- Put frequently used cards first.
- Remove a card and add it again from the library.
- Keep one card order across screen widths.
- Arrange cards with a pointer or keyboard.

## States

- `grid`: Home shows cards and Customize. Each card has a title with an info button, the body of its kind, an arrow control and the updated time. Customize opens the single edit mode. The grid has four columns from 960 pixels. Drawn.
- `tablet`: The page narrows to 820 pixels and shows two columns. Cards keep their order. Drawn.
- `phone`: The page narrows to 390 pixels and shows one column. Cards keep their order. Drawn.
- `loading`: Each card has its title and pulsing lines. The bar shows Loaded, which ends the load and opens `grid`. Opens on: the first load. Drawn.
- `error`: One sentence says that Home could not load the cards, and a Try again button follows it. Try again opens `loading`. Opens on: a failed load. Drawn.
- `auto-edit`: Cards have a light lift and settings controls. One dashed + Add button follows the last card. Opens on: Customize. Done ends edit mode. Drawn.
- `card-settings`: A card menu offers movement, Small, Medium, Large and Remove. Opens on: the settings button in edit mode. Drawn.
- `card-resized`: The first card spans the full row after Large is selected. Opens on: Large in card settings. Drawn.
- `add-dialog`: Add charts shows grouped previews, round selection buttons, search, Cancel and Apply. Each preview shows the body of its card kind, the updated time and a More details link. Opens on: + Add. Drawn.
- `add-search`: Search filters the preview cards by title. Opens on: search input. Drawn.
- `add-empty`: No charts match the search. Search remains available. Drawn.
- `card-added`: The added card has a filled circle with a check in the library. Further selection changes wait for Apply. Drawn.
- `auto-done`: Done ends edit mode and keeps the added card. No question appears on leave. Drawn.
- `detail`: A sample detail page has a Home button, which opens `grid`. Opens on: the arrow control of a card, or More details in the library. Drawn.

## Cards

- A card has one of four kinds. Its body shows that kind on the dashboard and in the library.
- A line card shows the total, the change in percent and the total of the previous period. Its chart has a line for the current period and a thin line for the previous period. A key names the two lines.
- A list card shows three rows, each with a name and a value.
- A breakdown card shows a bar for the share of the first part, and one row for each part.
- A card with no data shows a dashed box with "No data". It has no arrow control and no More details link.
- An info button follows each card title. It shows one line about the card on hover and on focus.
- The updated time is the last line of each card.
- On the dashboard, the arrow control is at the top right of the card. In edit mode, the settings button takes its place.

## Edit mode

- Customize opens the same edit mode from every dashboard state.
- Each card has a light shadow and a settings button at its top right while editing.
- Drag any part of a card except its settings button.
- Focus a card, then press Alt + Up or Alt + Down to move it. Focus follows the moved card.
- One dashed + Add button follows the last card. The whole box opens the library, with one focus ring and a pointer cursor.
- Each removal, size change and move saves at once in the current view. Done only ends edit mode.
- The sketch simulates saving. A reload restores the sample layout. A product needs its own persistence.
- Settings contain Move earlier, Move later, Small, Medium, Large and Remove. Remove stays in this menu, with no separate close control.
- The settings button appears on every card in edit mode. The original record also limited card settings to edit mode.
- Small spans one column, Medium spans two and Large spans four, limited by available columns. Each size choice applies at once.
- Card fill and shadow follow the drawn outline. The rectangular card element has no background or shadow.
- The status line announces each change to a screen reader.

## Card library

- + Add opens Add charts. The library uses three preview columns on wide screens and one column on a phone.
- Each preview has the same title, info button and body as its dashboard card.
- A round button shows an outlined circle with a plus for an unselected card. It shows a filled circle with a check for a selected card.
- The last line of a preview shows the updated time and a More details link.
- More details opens `detail` and closes the library. It discards pending selections, as Cancel does.
- Search (optional) stays above the groups. It filters titles on each input event without clearing pending selections or moving focus.
- The preview area fills the available modal body and scrolls inside it. The heading, search and footer remain visible.
- Selection changes wait for Apply. Apply saves the selected cards at once and closes the library.
- Cancel, the close control and Escape discard pending library selections. They do not cancel dashboard changes.
- Library open, close, search and settings-menu changes take 0 ms, estimated.

## Transitions

- `auto-edit`: Reorder, resizing, removal and Apply move cards into place with the kit `layout` motion, 300 ms, cubic-bezier(0, 0, 0.2, 1), estimated.
- `phone`: A change in the column count moves cards into place with the kit `layout` motion, 300 ms, cubic-bezier(0, 0, 0.2, 1), estimated.
- `loading`: Lines pulse with opacity over 1000 ms, ease, estimated.
- During a drag, the card follows the pointer. On release, it settles with the kit `layout` motion, 300 ms, cubic-bezier(0, 0, 0.2, 1), estimated.
- With reduced motion, cards move at once and loading lines remain still.

## Hard cases

- A card keeps its configured span, limited to the available columns. Its position in the order stays the same.
- The grid leaves gaps before wide cards. It does not move later cards into those gaps.
- When the last card is removed, the one + Add button remains.
- On touch screens, scroll from the gaps between cards. Near a screen edge, the page scrolls during a drag.
- The layout has no separate order for each screen width.
