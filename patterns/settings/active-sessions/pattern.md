# Active sessions

Captured: 2027-01-01, from owner pictures
Best for: a product with an account, where a signed-in person sees each device that is signed in, reads where and when it was used, and signs one device or all other devices out.
Platforms: all
Row opens: in place. The row shows the IP address, the day of the sign-in and "Revoke" under itself. The row of this device does not open. The picture shows no row that opens, so this value is the designer's choice.
Layer: region
Patterns: none
Related: `settings/sign-in-methods` is the page with each way to sign in. `settings/passkey-setup` and `settings/api-keys` are the other groups of the same page. `account/step-up-check` is the check before a risky change.

## States

The picture shows only the first state. Each other state is drawn, and its line says so.

- `one-session`: the group "Sessions" of the security page. It has a heading, one grey help line and one card. The card has the row of this device: an icon in a small tile, the name of the browser and the device, a dot with "Current session", and the place. The row has no control, because a person does not sign this device out here.
- `many-sessions`: a second card is below the first. It has one row: the count of the other sessions, "Revoke all" and "Show all". The picture shows no second session. Opens on: "Show less".
- `session-details`: the second card lists each other session below the count row: an icon in a tile, the name, the place and the time of the most recent use, and an arrow at the end. The first row is open. It shows the IP address, the day of the sign-in and "Revoke" under itself. "Show all" is now "Show less". The picture shows no such state. Opens on: "Show all". A click on a row opens or closes that row.
- `revoke-confirm`: a small window over the page asks "Revoke this session?". One line says that the device is signed out at once. It has "Cancel" and "Revoke". The picture shows no such state. Opens on: "Revoke" in an open row.
- `revoked`: the row of the session is gone, and the count is one less. An answer at the foot of the screen says "Session revoked (sample)". The picture shows no such state. Opens on: "Revoke" in the window.
- `revoke-all-confirm`: a small window asks "Revoke all other sessions?". One line gives the count of the devices and says that this device stays signed in. It has "Cancel" and "Revoke all". The picture shows no such state. Opens on: "Revoke all".
- `all-revoked`: only the card of this device stays. An answer at the foot says "All other sessions revoked (sample)". The picture shows no such state. Opens on: "Revoke all" in the window.
- `error`: the product did not revoke the session. The row stays and stays open. In the place of "Revoke" it has one line, "Error: The session was not revoked.", and "Try again". The picture shows no such state. Opens on: a failed answer of the server to "Revoke" in the window. The sketch opens it only by its address.
- `long-name`: a long browser name and a long place. Each goes to more lines inside its row, and the icon tile and the arrow keep their places. A long IP address breaks inside its line. The picture shows no such state.

## Transitions

No recording exists. Each value is the default of the kit, so each value is estimated.

- `many-sessions` to `session-details`, and back. Trigger: "Show all", "Show less". Moves: the list shows and goes at once. 0 ms, none. estimated.
- A closed row to an open row in `session-details`, and back. Trigger: a click or Enter on the row. Moves: the arrow of the row turns half a turn, rotate 100 ms, cubic-bezier(0.35, 0, 0.5, 1). The details show at once. estimated.
- `session-details` to `revoke-confirm`, and `many-sessions` to `revoke-all-confirm`. Trigger: "Revoke", "Revoke all". Moves: the window and the pale layer below it go from clear to solid, opacity 120 ms, cubic-bezier(0.23, 1, 0.32, 1). The window also moves up 8 px, translate 120 ms, the same easing. estimated.
- `revoke-confirm` or `revoke-all-confirm` to the page. Trigger: "Cancel", Escape, or the main button. Moves: the window and the pale layer go clear, opacity 100 ms, cubic-bezier(0.4, 0, 1, 1). The window also moves down 8 px, translate 100 ms, the same easing. estimated.
- `revoke-confirm` to `revoked`, and `revoke-all-confirm` to `all-revoked`. Trigger: the main button of the window. Moves: the row or the card goes at once. The answer at the foot goes from clear to solid, opacity 120 ms, cubic-bezier(0.23, 1, 0.32, 1). It goes clear after 4 seconds, opacity 100 ms, cubic-bezier(0.4, 0, 1, 1). estimated.

## Hard cases

- Empty: the list is never empty, because the device that shows the page is signed in. With no other session, the second card is not there.
- Error: the row of the session stays, with one line and "Try again". The product removes no row before the server says that the session is revoked.
- Loading: the owner chose no loading state. The group shows when the page has its data.
- Long text: the name and the place go to more lines. Nothing is cut, because the person needs the full name to know the device.
- Narrow screen: at 390 px the count takes 2 lines, and its 2 buttons stay beside it. Below that, the buttons go under the count. The place and the time of use go under each other when one line cannot hold them. The details of an open row start at the left edge of the card.
- Hover: a session row gets a light fill. "Revoke all", "Show all", "Revoke" and "Try again" get a light fill. A card does not change on hover.
- Focus: a session row and each button get the focus ring of the kit. The ring of a row is inside the row, so the card does not cut it.
- Keyboard: the Tab key goes through "Revoke all", "Show all" and each row. Enter or Space opens a row. In a window, Escape is "Cancel", and the focus goes back to the button that opened the window.
- Slow network: the picture and the sketch show no such state.

## Notes

- The current session has its own card and no control. A person cannot revoke the session that they use by mistake.
- The count row says how many other devices are signed in before the person opens the list. "Revoke all" is there for a person who does not know a device and wants all of them out at once.
- The window of "Revoke all" gives the count of the devices and says that this device stays. The person knows the result before they confirm.
- Each "Revoke" asks first. A session that is revoked by mistake costs the person a new sign-in on that device.
- Each target is at least 44 px high: a session row is 64 px, and each button is 44 px.
- The look: one light tone lies behind the cards. Each card keeps the drawn outline of the kit, and the page colour fills it. The card is 16 px wider than the heading at each side, so the text of a row is in line with the heading.
- Parts that the picture has and that a person can ask about: the dot before "Current session" and the point between "Current session" and the place. The record keeps both. The icon in a small tile tells the kind of the device.
- Local components: `sc_card` is the card, `sc_row` is a row, `sc_tile` is the tile of an icon, and `sc_open` is a row that opens. The glyphs `window`, `tablet` and `phone` are the icons of the device kinds.
- The names of the devices, the places, the times and the IP addresses are sample content. The IP addresses are from the ranges for documents.
