# Connected accounts

Captured: 2027-01-01, from owner pictures
Best for: a product with an account, where a signed-in person links their own account in another product, such as a code host or a calendar, and sees and removes each link.
Platforms: all
Row opens: no rows. Each product has one card with one control, and the card does not open.
Layer: region
Patterns: none
Related: `settings/integrations` is for an admin who turns on a connection for the whole company. This pattern is for one person who links their own account to another product. `settings/settings` is the window or the page around this group. `settings/active-sessions`, `settings/passkey-setup` and `settings/api-keys` are the groups of the security page of the same account.

## States

The picture shows only the first state. Each other state is drawn, and its line says so.

- `none-connected`: the group "Connected accounts". It has a heading and one grey help line. Below them, each product has its own card with one row: an icon in a small tile, the name of the product, one grey line that says what the link does, and "Connect" with an arrow at the end. The arrow says that the button opens a new window. The sketch has 4 products.
- `connecting`: the other product is open in a new window, which the sketch draws with a dashed outline. The window asks "Allow the app to use your account?" and has "Cancel" and "Allow". The page behind the window has the pale layer of the kit. The row of the product waits: the grey line is now a dot and "Waiting for your answer in the new window", and the button is "Cancel". This state is drawn. The picture shows no such state. Opens on: "Connect". A click on the page or Escape puts the window away, and the row waits on.
- `connected`: the row shows "Connected as" and the name of the linked account in the place of the grey line, and the button is "Disconnect". An answer at the foot of the screen says "Code host connected (sample)". This state is drawn. The picture shows no such state. Opens on: "Allow" in the window of the other product.
- `disconnect-confirm`: a small window over the page asks "Disconnect Code host?". One line says that the app stops the sync with this account, and that the person can connect it again. It has "Cancel" and "Disconnect". This state is drawn. The picture shows no such state. Opens on: "Disconnect".
- `disconnected`: the row is as in `none-connected`, with the grey line and "Connect". An answer at the foot says "Code host disconnected (sample)". This state is drawn. The picture shows no such state. Opens on: "Disconnect" in the window.
- `error`: the connection failed. The row keeps its grey line and has no button at the end. One line is under the row, "Error: Code host was not connected.", with "Try again" at its end. This state is drawn. The picture shows no such state. Opens on: a failed answer of the other product or of the server. The sketch opens it only by its address. "Try again" opens `connecting`.
- `mixed`: 2 rows are connected and 2 rows are not. A connected row and a row that is not connected differ in 2 places: the grey line and the button. This state is drawn. The picture shows no such state.
- `long-name`: a long product name and a long account name. Each goes to more lines inside its row. The icon tile and the button keep their places. This state is drawn. The picture shows no such state.

## Transitions

No recording exists. Each value is the default of the kit, so each value is estimated.

- `none-connected` or `error` to `connecting`, and `connected` to `disconnect-confirm`. Trigger: "Connect", "Try again", "Disconnect". Moves: the window goes from clear to solid, opacity 120 ms, cubic-bezier(0.23, 1, 0.32, 1). The window also moves up 8 px, translate 120 ms, the same easing. The window of `disconnect-confirm` has a pale layer below it, which shows with the window. The row changes at once. estimated.
- A window to the page. Trigger: "Cancel", Escape, or the main button. Moves: the window and its pale layer go clear, opacity 100 ms, cubic-bezier(0.4, 0, 1, 1). The window also moves down 8 px, translate 100 ms, the same easing. estimated.
- `connecting` to `connected`, and `disconnect-confirm` to `disconnected`. Trigger: "Allow", "Disconnect" in the window. Moves: the row changes at once. The answer at the foot goes from clear to solid, opacity 120 ms, cubic-bezier(0.23, 1, 0.32, 1). It goes clear after 4 seconds, opacity 100 ms, cubic-bezier(0.4, 0, 1, 1). estimated.
- `connecting` to `none-connected`. Trigger: "Cancel" in the row. Moves: the row changes at once. 0 ms, none. estimated.
- The dot of a waiting row thins to 40% and comes back, the kit loop `sketch-pulse`, 1000 ms, ease-in-out, again and again. With reduced motion it does not move. estimated.

## Hard cases

- Empty: `none-connected` is the empty state. Each product keeps its card, so the person sees what they can connect.
- Error: the line is under the row of the product that failed, and the other rows do not change. "Try again" opens the window of the other product again.
- Loading: the owner chose no loading state. The waiting row of `connecting` is not a loading state: it waits for the person, not for the server.
- Long text: the name of a product and the name of an account go to more lines. Nothing is cut, because 2 account names can differ only at the end.
- Narrow screen: the button stays at the end of the row while the row has room. On a phone it goes under the grey line and keeps the right edge. "Try again" does the same under the error line.
- Hover: "Connect", "Cancel", "Disconnect" and "Try again" get a light fill. A card does not change on hover, because it does not open.
- Focus: each button gets the focus ring of the kit. When a window closes, the focus goes to the button that the row shows now.
- The person closes the other window with no answer: the row waits on, and "Cancel" in the row ends the wait.
- The person answers "Cancel" in the other window: the row goes back to "Connect", with no error line.

## Notes

- One person links their own account. The link changes nothing for the other people of the company, so the row needs no admin right and no page of its own.
- Each product has its own card, as in the picture. The cards do not share one outline, because the products have nothing in common but this list.
- The row shows each state one time: the grey line and the button change, and the row has no badge.
- The name of the linked account is in the row, so a person with 2 accounts in the other product sees which one is linked.
- "Disconnect" asks first, because the sync stops at once. "Connect" does not ask, because the other product asks.
- The button of each row names its product for a screen reader, such as "Connect Code host".
- Each target is at least 44 px high.
- The look: one light tone lies behind the cards. Each card keeps the drawn outline of the kit, and the page colour fills it. A card is 16 px wider than the heading at each side.
- Local components: `sc_card` is the card, `sc_row` is the row, `sc_tile` is the tile of the icon, and `sc_problem` is the error line. The window of the other product is the kit window `system`, with the pale layer of the kit below it.
- The 4 products, their icons, the grey lines and the account names are sample content. A product puts its own list there.
