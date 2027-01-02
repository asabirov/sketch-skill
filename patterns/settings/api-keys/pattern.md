# API keys

Captured: 2027-01-01, from owner pictures
Best for: a product with an API, where a signed-in person makes a key for a script or a tool, copies it once, sees each key with its permissions, and revokes a key that is not safe.
Platforms: all
Row opens: no rows. A key has "Revoke" at the end of its row, and the row does not open.
Layer: region
Patterns: none
Related: `settings/sign-in-methods` is the page with each way to sign in. `settings/passkey-setup` is the card of the passkeys. `account/step-up-check` is the check before a risky change.

## States

The picture shows only the states `empty` and `signing-key-empty`. Each other state is drawn, and its line says so.

- `empty`: the group "Personal API keys" of the security page. It has a heading, one grey help line and one card. The card has one row: "No API keys created" at the left and "New API key" at the right.
- `create`: a small window over the page, "New API key". It has the field "Key name" and the group "Permissions" with 2 choices: "Full access", and "Only the permissions that you choose" with a list of check boxes below it. It has "Cancel" and "Create". A key has no end date. The picture shows no such state. Opens on: "New API key".
- `created`: the window "API key created". One line says "Copy the key now. It does not show again." The key is in a filled box with "Copy" at its end. "Copy" changes to "Copied". The window has "Done". The list with the new key is below the window. The picture shows no such state. Opens on: "Create".
- `list`: the card has one row for each key: the name, then the permissions, the time of creation and the most recent use in one grey line, and "Revoke" at the end. The last row has "New API key" at the right. The picture shows no such state. Opens on: "Done".
- `revoke-confirm`: a small window asks "Revoke the key Report export?". One line says that each tool with this key loses its access at once and that the person cannot undo this. It has "Cancel" and "Revoke". The picture shows no such state. Opens on: "Revoke" in a row.
- `revoked`: the row of the key is gone. An answer at the foot of the screen says "API key revoked (sample)". The picture shows no such state. Opens on: "Revoke" in the window.
- `error`: the window "New API key" with a name that a key has already. The field has a thick frame, and the line below it says "Error: You have a key with this name. Use another name." New text in the field takes the error away. The picture shows no such state. Opens on: "Create" with the name of a key of the list.
- `long-name`: a key with a long name and many permissions. The name and the grey line go to more lines, and "Revoke" keeps its place at the end of the row. The picture shows no such state.

## Transitions

No recording exists. Each value is the default of the kit, so each value is estimated.

- `empty` or `list` to `create`, `list` to `revoke-confirm`, and `signing-key-empty` to `signing-key-add`. Trigger: "New API key", "Revoke", "Add key". Moves: the window and the pale layer below it go from clear to solid, opacity 120 ms, cubic-bezier(0.23, 1, 0.32, 1). The window also moves up 8 px, translate 120 ms, the same easing. estimated.
- A window to the page. Trigger: "Cancel", Escape, or the main button. Moves: the window and the pale layer go clear, opacity 100 ms, cubic-bezier(0.4, 0, 1, 1). The window also moves down 8 px, translate 100 ms, the same easing. estimated.
- `create` to `created` or `error`. Trigger: "Create". Moves: the first window goes, and the next window shows at once. 0 ms, none. estimated.
- `revoke-confirm` to `revoked`. Trigger: "Revoke" in the window. Moves: the row goes at once. The answer at the foot goes from clear to solid, opacity 120 ms, cubic-bezier(0.23, 1, 0.32, 1). It goes clear after 4 seconds, opacity 100 ms, cubic-bezier(0.4, 0, 1, 1). estimated.
- `signing-key-add` to `signing-key-added`, and `signing-key-added` to `signing-key-empty`. Trigger: "Add", "Remove". Moves: the row changes at once. 0 ms, none. estimated.

## Hard cases

- Empty: the card has one row with the words and the button, so the person can make the first key in the place where the keys will be.
- Error: the window stays open, the field keeps the name, and the line below the field says what to change. The focus goes to the field.
- Loading: the owner chose no loading state.
- Long text: the name of a key goes to more lines. Nothing is cut, because 2 long names can differ only at the end.
- Narrow screen: "Revoke" stays at the end of the row while the row has room, and then goes under the grey line. The check boxes of the permissions go to one column. The key of `created` breaks inside its box, and "Copy" goes under it. In a card that cannot hold the empty row in one line, the button goes under the words and keeps the right edge.
- Hover: "New API key", "Revoke", "Copy", "Add key" and "Remove" get a light fill. A card and a key row do not change on hover, because the row does not open.
- Focus: each button, each field and each choice gets the focus ring of the kit.
- The key shows one time only: `created` says so above the key, and the window has no close button besides "Done".
- No end date: the owner chose keys with no end date. A key works until the person revokes it.

## Notes

- The secret shows once, in the window that the person cannot miss. The list never shows a key, only its name.
- The grey line of a row gives the 3 facts that tell if a key is safe to revoke: what it can do, how old it is, and when it was used.
- "Revoke" names the key in its window, and says that the person cannot undo it.
- "New API key" is in the card: in the only row when the card is empty, and in the last row below the keys.
- Each target is at least 44 px high.
- The look: one light tone lies behind the card. The card keeps the drawn outline of the kit, and the page colour fills it. The card is 16 px wider than the heading at each side.
- Local components: `sc_card` is the card, `sc_row` is a row, `sc_secret` is the filled box of the new key, and `sc_perms` is the list of the check boxes.
- The names of the keys, the key, the fingerprint and the times are sample content. The 5 permissions are sample content. A product puts its own permissions there.

## Variations

### `signing-key` — Signing key
File: sketch-signing-key.html

Best for: a product that signs work in the name of a person, where the person gives the product the public half of one key that they made on their computer. The product has no secret to show and no list.

Row opens: no rows. The key has "Remove" at the end of its row, and the row does not open.

#### States

- `signing-key-empty`: the group "Commit signing key". It has a heading, one grey help line and one card. The card has one row: "No signing key added" at the left and "Add key" at the right.
- `signing-key-add`: a small window, "Add signing key". It has the field "Public key", which takes more lines, and one line that says that the private half of the key stays on the computer. It has "Cancel" and "Add". The picture shows no such state. Opens on: "Add key".
- `signing-key-added`: the row shows the fingerprint of the key, its kind and the time when the person added it, and "Remove" at the end. The picture shows no such state. Opens on: "Add". "Remove" opens `signing-key-empty`.
