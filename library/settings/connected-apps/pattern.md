# Connected apps

Captured: 2026-11-21, from the signed-in web app, recorded by an agent in a browser
Best for: a signed-in reader sees each outside app that uses their account, with its access, the connect date and the last use, and disconnects one app after a confirmation. For a short list of the clients of a workspace inside a settings window, use `account/oauth-consent`.
Row opens: on the record's own page. The app name opens a page with the access of the app. The source opens such a page from the name.
Related: `account/oauth-consent`, the consent page that adds an app to this list, and a short list of clients in a settings window. `settings/settings`, the window form of settings. `navigation/account-menu`, the menu that opens the account pages. `settings/add-ons` is a catalog of add-ons with a page for each. The catalog that Add app opens here keeps the connect step in this pattern.

## States

The agent recorded the list of the reader's own apps, the page of a connected app, the page of an app that is not connected, and each menu of these pages. The source puts Disconnect in a row menu with one item. The owner chose a direct button, so the sketch has no row menu. The owner then asked for a general form. So the sketch keeps the layout of the source and only the parts that each product with connected apps needs. Notes lists the parts of the source that the sketch leaves out.

- `list`: the title, a bar with a search and Add app, and one row for each connected app. Each row has the app picture at the top left, the name with a verified mark, a line of what the app can do, and a line with the maker, the connect date and the last use. A Disconnect button is at the right of each row. Opens on: Connected apps in the side list. The source shows the bar, the picture, the name, the mark, the maker and a More button. The access line, the connect date and the last use are drawn, because the issue asks for them and the source shows none of them in the row. The Disconnect button is drawn in place of the More button.
- `loading`: the title and the bar stay, and the search is off. 3 rows of grey blocks stand in the place of the list. Opens on: the load of the page. The source shows grey blocks while a page loads.
- `no-match`: the search holds a word, no row shows, and one line says that no connected app matches. Opens on: a word in the search that no row has.
- `confirm`: a confirmation over the list names the app and says what stops. It has Disconnect and Cancel, and the focus starts on Cancel. Opens on: Disconnect in a row, or Disconnect on the app page. The agent did not choose Disconnect in the source, because it would disconnect the owner's real app. So the confirmation is drawn.
- `disconnecting`: the confirmation stays open. Its first button says "Disconnecting…", and the 2 buttons are off. Escape does nothing. Opens on: Disconnect in the confirmation. The source shows no such state.
- `disconnect-error`: the confirmation stays open. One line with a warning icon, directly above the buttons, says that the disconnect did not work and that the app is still connected. The buttons are Try again and Cancel, and the focus starts on Try again. Opens on: a disconnect that fails. The source shows no such state.
- `disconnected`: the list without the app, and a toast that names it. Opens on: the end of the wait. The source shows no such state.
- `empty`: one line says that no app uses the account, and that an app shows after a connect. The search goes, because there is nothing to search. Add app stays. Opens on: the disconnect of the last app. The source shows no empty list.
- `catalog`: a back link to the list, the title "Add an app", a search, and one row for each app that the reader can add, in 2 columns on a wide screen. A row has the app picture, the name with a verified mark, one line of what the app does, and the maker. An app of an unchecked maker has a Community badge. A row has no button. Opens on: Add app. The name of a row opens the connect step of the app.
- `catalog-no-match`: the search holds a word, no row shows, and one line says that no app matches. Opens on: a word in the search that no row has.
- `connect`: the connect step of one app. A back link to the catalog, then a head with the picture, the name, the maker and one line of what the app does. Below it, the list of what the app can do, and a box that says the account will be connected, with Connect and Cancel. The facts column has the developer and where the app sends data. Opens on: the name of a row in the catalog. The page is the page of a connected app, but the box has Connect in place of Disconnect.
- `connecting`: the connect step stays. The Connect button says "Connecting…", and both buttons are off. Opens on: Connect. The source shows no such state.
- `connect-error`: the connect step stays. One line with a warning icon, above the box, says that the connect did not work and that the app was not added. The buttons are Try again and Cancel. Opens on: a connect that fails. The source shows no such state.
- `connected`: the page of the new app, which is the page of `app`, with the Connected badge, the access list and the box with Disconnect, and a toast that names the app. The back link "Connected apps" shows the list with the new row. No other pattern of the library draws a config page for an app, so the page of `app` is that page. Opens on: the end of the wait. The source shows no such state.
- `app`: the page of one connected app. A head has the picture, the name, the maker with a short description and a Connected badge, with a line below. On the left are the description, the list of what the app can do, and a box that says the account is connected, with Disconnect. On the right is a column of facts: developer with a Verified badge, where the app sends data, the connect date and the last use. Opens on: the app name. The source shows the head, the description, the box with Disconnect and the facts column. The access list, the connect date and the last use are drawn.

A click on a control keeps the apps of the visit, so each Disconnect and Connect button works, and the last disconnect gives `empty`. A state that opens from its address starts from the 3 sample apps again. The sketch cannot fail, so `disconnect-error` and `connect-error` open only from their addresses.

## Transitions

The agent read each transition in the signed-in browser. It started a recorder of `document.getAnimations()` before each click. The capture script was not used, because the page needs the owner's sign-in. `transitions.json` has one record, for the grey blocks of `loading`. Each other change that the sketch keeps shows at once.

- `list` search. Trigger: typing in the search. Moves: the rows that do not match go. 0 ms, none. measured on the URL filter of the source.
- `loading` to `list`. Trigger: the list arrives. Moves: the grey blocks fade in and out (opacity) while the page loads. 2000 ms, linear, each block 90 ms after the block before. measured. The rows then show at once. With reduced motion, the blocks stay still.
- `list` to `confirm`. Trigger: a click on Disconnect in the row. Moves: the confirmation opens. 0 ms, none. estimated.
- `confirm` to `list`. Trigger: Cancel, Escape, or a click outside the confirmation. Moves: the confirmation closes, and the focus goes to the Disconnect button of the row. 0 ms, none. estimated.
- `confirm` to `disconnecting`. Trigger: a click on Disconnect in the confirmation. Moves: the words of the button change at once. 0 ms, none. estimated. The sketch waits 900 ms.
- `disconnecting` to `disconnected`, or to `empty` after the last app. Trigger: the disconnect ends. Moves: the confirmation closes, the row goes, and the toast shows. 0 ms, none. estimated.
- `disconnecting` to `disconnect-error`. Trigger: the disconnect fails. Moves: the error line shows above the buttons at once. 0 ms, none. estimated.
- `disconnect-error` to `disconnecting`. Trigger: Try again.
- `list` to `catalog`, and back. Trigger: Add app, and the back link. Moves: the page content. 0 ms, none. estimated. The focus goes to the title.
- `catalog` to `connect`, and back. Trigger: a click on the name of a row, and Cancel or the back link. Moves: the page content. 0 ms, none. estimated. The focus goes to the title.
- `connect` to `connecting`. Trigger: a click on Connect. Moves: the words of the button change at once. 0 ms, none. estimated. The sketch waits 1200 ms.
- `connecting` to `connected`. Trigger: the connect ends. Moves: the page of the new app shows, and the toast shows. 0 ms, none. estimated.
- `connecting` to `connect-error`. Trigger: the connect fails. Moves: the error line shows above the box at once. 0 ms, none. estimated.
- `connect-error` to `connecting`. Trigger: Try again.
- `list` to `app`, and back. Trigger: a click on the app name, or on the back link. Moves: the page content. 0 ms, none. measured. While the page loads, the source shows grey blocks that fade in and out in 2000 ms, linear, with 90 ms between blocks. The sketch draws the load of the list in `loading`. It draws no load of an app page.

## Hard cases

- No undo: a disconnect ends the access at once. The app must be connected again. So each disconnect needs a confirmation, and the confirmation names the app and its access.
- Two ways to disconnect: the button in the row and the box on the app page. Each one opens the same confirmation.
- Never used: an app that is connected but not used shows "Never used" in place of a last use.
- Maker: an app of a company and an app of a person both show a maker. A verified mark shows only for a checked maker. A reader decides on trust from this line.
- Failed disconnect: the `disconnect-error` state. The row stays, and the confirmation says that the app is still connected, with Try again.
- Failed connect: the `connect-error` state. The connect step stays, and one line says that the app was not added, with Try again.
- A second click during a wait: the buttons are off in `disconnecting` and in `connecting`, so one click starts one action.
- No match: the `no-match` state.
- Facts line: each fact is its own part. On a narrow screen a line breaks between facts, never inside one.
- Keyboard: Tab goes to the app name, then to Disconnect. Escape closes the confirmation, and the focus goes back to the Disconnect button. After a page change, the focus goes to the title.
- Screen reader: each Disconnect button has the app name in its label, such as "Disconnect Notes Sync". The verified mark has the label "Verified".
- Narrow screen: at 390 px the facts of a row wrap below the name. A long app name wraps, and the Disconnect button goes below the facts. On the app page, the badge goes below the name, and the facts column goes below the box. Each state fits at 320 px. The agent recorded only a wide window, so the phone width is drawn.
- Long list: not seen. The list scrolls with the page, and the search makes it short.
- Slow network: the `loading` state stays until the list arrives. The wait state stays until the answer arrives.

## Notes

- The 3 facts that the reader needs before a disconnect are the access, the connect date and the last use. The source shows the access only on the page of an app. The sketch puts a short line of what the app can do on each row, so that a reader can decide from the list.
- The owner said that the pattern missed states. So the sketch has each step of a disconnect: the question, the wait, the error and the result. It also has the load of the list and a search with no match.
- The error line is the local component `apps_alert`. It stands directly above the button that tries again. The badge, the account box and the error line have square corners, as the owner asked.
- The owner asked that Add app opens a catalog of apps, and that each step of the add flow works in this pattern: choose the app, see what it can do, connect it, and see it in the list. The failed connect has the same error line as the failed disconnect, with Try again. `settings/add-ons` keeps the page of an add-on with its own connect step for a product that sells add-ons.
- A row with one action shows that action as a direct button. Use a row menu only when a row has more than one action.
- Keep these parts when the look changes: the Disconnect button of each row, the maker line with the verified mark, a confirmation that names the app, a page of each app with its access facts, and a connect step that asks before it adds an app.
- Left out to make the pattern general: the catalog sections around the list, the kind filter (all, connectors, skills), the filter menu (verified, community), the items of the Add menu, the group of included skills, the connector box with its address, tools and menu, the More menu of the app page, the related apps, the share button, the category, the listed date and the developer links. A product with more than one kind of app can add a kind filter above the list.
- Measured motions of the parts that are left out, as a proposal for a product that keeps them: a group opens in 200 ms, cubic-bezier(0.165, 0.84, 0.44, 1), and its arrow turns in 60 ms, cubic-bezier(0.4, 0, 0.2, 1). The chosen mark of the kind filter slides in 200 ms, cubic-bezier(0.32, 0.72, 0, 1).
- The sketch keeps no brand, no colour and no picture of the source. All words are sample content.
- The pictures of the source are not committed.
- The sketch draws the page alone. `layouts/app-frame` draws the frame around a page.
