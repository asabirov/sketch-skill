# Context menu with a preview

Captured: 2026-12-18, from public pictures
Best for: a phone app with a list of records, where each record has many actions, and a person does one of them from the list and keeps the place in the list.
Platforms: mobile app
Row opens: on the record's own page. The source shows no tap on a row. The sketch shows a toast that the record opens.
Layer: region
Patterns: none
Related: `navigation/bottom-sheet` is the sheet from the bottom edge, such as the question before a delete. `navigation/action-menu` is a menu of ways to start a task, on each page. `data/row-swipe-actions` puts the 1 or 2 most frequent actions of a row one move away, and this menu holds each action of the record.

## States

- `rest`: the list. Each row shows a name, a folder and a More button. Opens on: the page of the list.
- `pressed`: one row has a grey fill. Opens on: a finger that stays down on a row.
- `menu`: the page behind is dim and soft. The pressed row stays sharp, as a card with a border. This card is the preview. A menu with 6 items in 3 groups is under the card. The last item is Delete, in the error colour. Opens on: a press of 500 ms on a row from a finger, a click with the second button of a mouse, or a tap on the More button of the row.
- `submenu`: the menu shows a second list in the same box: a line with a Back arrow and the name "Move to", then 4 folders. A check mark shows the folder of the record. Opens on: tap on "Move to". The source shows no second list. The designer drew it.
- `long-menu`: a menu with 16 items in 4 groups. The menu is as high as the room under the card, and it scrolls in its own box. A soft edge at its foot shows that more items follow. Opens on: the same press, on a record with many actions. The source shows no menu that scrolls. The designer drew it.
- `confirm`: a sheet at the foot of the screen holds a question with the name of the record, "Delete note" and Cancel. The page stays dim. The row is not a card. Opens on: tap on Delete in the menu.

## Transitions

- `rest` to `pressed`. Trigger: the finger goes down on a row. Moves: the fill of the row comes in. background-color, 230 ms, ease-out. estimated.
- `pressed` to `menu` and to `long-menu`. Trigger: the finger stays down for 500 ms. Moves: the soft layer comes over the page with `scrim-in`. 200 ms, ease-out. The menu grows from 30% of its size, from the corner next to the card, and fades in with `menu-open`. 270 ms, cubic-bezier(0.2, 0.8, 0.2, 1). estimated: the source shows 200 to 230 ms for the layer and about 500 ms for the press. The easing is the designer's choice.
- `pressed` to `rest`. Trigger: the finger goes up before 500 ms, or it moves more than 10 px. Moves: the fill goes. estimated. The 10 px is the designer's choice.
- `menu` and `long-menu` to `submenu`, and back. Trigger: tap on "Move to". The way back is a tap on the Back line, or Escape. Moves: the new list comes in from the side and fades in with `menu-swap`. 200 ms, ease-out. estimated, the designer's choice.
- `menu` and `long-menu` to `confirm`. Trigger: tap on Delete. Moves: the menu gets small toward the card and fades with `menu-close`. 130 ms, ease-in. Then the sheet comes up with `sheet-up`. 300 ms, ease-out. estimated: the source shows 270 to 330 ms for a sheet.
- `menu`, `submenu` and `long-menu` to `rest`. Trigger: tap on an item that needs no more input, a tap outside the menu, or Escape in the first list. Moves: `menu-close`, and the soft layer fades with `scrim-out`. 230 ms, ease-in. estimated. The source shows no tap outside the menu.
- `confirm` to `rest`. Trigger: tap on Cancel, tap on "Delete note", a tap outside the sheet, or Escape. Moves: the sheet goes down with `sheet-down`. 230 ms, ease-in. The soft layer fades with `scrim-out`. estimated.

## Hard cases

- Long menu: `long-menu`. The menu never goes past the edge of the screen. It scrolls in its own box, and the page behind does not scroll.
- Second list: `submenu`. The second list takes the place of the first list. A phone has no room for a second box next to the menu.
- Row near the foot of the screen: the menu opens above the card when it has more room there.
- Scroll: a finger that moves more than 10 px before 500 ms scrolls the list, and no menu opens.
- Tap: a short tap shows a toast that the record opens. The release of a long press does not open the record.
- Delete: `confirm`. The question names the record. Cancel has the focus first.
- Keyboard: a long press has no keyboard form. Enter or Space on the More button of a row opens the same menu. Enter or Space on a row opens the record, as a tap. The Down key and the Up key move in the menu. Escape closes it. In the second list, Escape goes back to the first list. When the menu opens, its first item takes the focus. When it closes, the row takes the focus.
- Mouse: the More button of a row and a click with the second button open the same menu, so the sketch works on a laptop. A mouse drag selects the row words.
- Screen reader: the menu has the name of the record. The page behind the open menu is inert. A status line says the result, such as "Moved to Work".
- Long text: the name of a row wraps in its row, and the card gets the height of the row.
- Narrow screen: the menu is 32 px narrower than the screen, or 264 px, whichever is smaller.
- Empty, error, loading and slow network: the source shows no such state. A choice changes the row at once, and the app saves it later.
- Focus: each row and each item has a focus ring. An item under the pointer or with the focus has a grey fill.
- Reduced motion: each layer shows and goes at once. The press still takes 500 ms.

## Notes

- A long press is hidden: the row itself does not say that a press opens a menu. The More button opens the same menu for a mouse and for a person who does not know the long press. Put each action on the page of the record too.
- The card says which record the menu is for, while the rest of the page is soft. In the source, the preview is the row itself. Show a larger preview only when more content helps the choice, such as a picture.
- Put the actions that people do most first. Put the action that removes the record last, in its own group, in the error colour. The source does this.
- When an item needs one more choice, keep the person in one place. The source closes the menu and opens a sheet for a choice from 4 values. The designer drew a second list in the menu for a choice of a folder.
- Keep a menu short. When a record has more than about 8 actions, look for actions that belong on the page of the record.
- The source asks a question before a delete. Use the question when the app has no Undo for the delete.
- In the source, the page behind gets a blur and gets darker. Under a sheet, the blur goes and the dark layer stays. The sketch draws one soft layer for both.
- In the source, each item has an icon at its right, and the card has a shadow. The sketch has no item icon, and it draws the card with a border.
- The source shows the press, the menu, a sheet with a choice, and the question before a delete. The designer drew `submenu`, `long-menu` and the close by a tap outside. The owner chose `submenu` and `long-menu`.
- Each row of the source shows a More button. The owner chose to keep it in the sketch, because the rule is to add no control that the source does not show, and the source shows this one.
- Local components: the row that takes a long press, the More button, the menu with its 2 lists, and the sheet.
