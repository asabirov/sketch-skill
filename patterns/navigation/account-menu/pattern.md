# User menu

Captured: 2026-11-20, recorded by an agent
Best for: a team product where a signed-in member reaches their own account: who is signed in, their settings and the way out.
Row opens: no rows. The menu holds actions, and it holds no records.
Related: `navigation/account-menu`, the same menu at the foot of the side list, with the name and the email of the member at its head. `settings/settings`, the window that the settings row opens.

## States

- `closed`: the page of the product. The trigger of the menu is at the head of the side list. It shows a small picture, a name and a chevron. Opens on: the page load, Escape, a press outside the menu, or a click on the trigger while the menu shows.
- `menu-open`: the menu, open under the trigger and over the page. It has one row for each action. The first row opens the settings. One row has an arrow, and it opens a submenu. The sign-out row is apart from the other rows. Opens on: a click on the trigger.
- `theme-open`: the menu, with the submenu open beside its row. The submenu lists the choices, and the current choice has a check. Opens on: the pointer over the row that has the arrow. The submenu of the source lists the workspaces. The sketch lists the themes.
- `settings-open`: the page with the settings window over it. The window is a part of `settings/settings`, so the sketch draws it as a plain box with that name. Opens on: the settings row. Escape or a press outside the box opens `closed`. The capture has no frame of the settings of the source.
- `signed-out`: a page that says the member is signed out, with one button to sign in again. Opens on: the sign-out row. The source shows no such state, because the capture did not sign out.

The trigger of the source shows the picture and the name of the workspace. The sketch shows the member, because the member opens the menu from their avatar.

## Transitions

The source moves the menu with a script that writes the style in each frame, and `document.getAnimations()` returns nothing for the menu. So the agent read the style of the menu in each frame, at 120 frames in one second. Each duration has an error of about 8 ms. Each easing is the standard curve nearest to the samples. So each duration and each delay is measured, and each easing is estimated.

- `closed` to `menu-open`. Trigger: click the trigger. Moves: the menu goes from clear to solid. 35 ms, ease-out. measured duration, estimated easing.
- `closed` to `menu-open`. Trigger: the same click. Moves: the menu grows from 98% of its size to its full size, from the corner next to the trigger. 160 ms, cubic-bezier(0, 0, 0.2, 1). measured duration, estimated easing.
- `menu-open` or `theme-open` to `closed`. Trigger: press Escape, press outside the menu or click the trigger. Moves: the menu goes to 98% of its size. 20 ms, linear. measured duration, estimated easing.
- `menu-open` or `theme-open` to `closed`. Trigger: the same action. Moves: after a delay of 20 ms, the menu goes from solid to clear. 110 ms, cubic-bezier(0, 0, 0.2, 1). measured delay and duration, estimated easing. The source removes the menu about 170 ms after the action.
- `menu-open` to `theme-open`. Trigger: the pointer goes over the row that has the arrow. Moves: the submenu shows at once beside its row. 0 ms, none. measured.
- `theme-open` to `menu-open`. Trigger: the pointer goes over a different row. Moves: the submenu goes at once. 0 ms, none. measured.
- `menu-open` to `settings-open`. Trigger: click the settings row. Moves: the menu goes and the box shows at once. 0 ms, none. estimated. The capture read no transition for this step. The motion of the window belongs to `settings/settings`.
- `settings-open` to `closed`. Trigger: press Escape or press outside the box. Moves: the box goes at once. 0 ms, none. estimated.
- `menu-open` to `signed-out`. Trigger: click the sign-out row. Moves: the page changes at once. 0 ms, none. estimated. The capture did not sign out.

## Hard cases

- 390 px screen: the source hides the side list. A menu button shows the side list as a drawer over the page, and the trigger is in the drawer. So the menu needs 2 taps. The sketch keeps the trigger in the top bar, and the menu needs 1 tap.
- Drawer on a 390 px screen: the drawer goes out to the left in 360 to 445 ms. The 2 runs had few frames, so this range is not exact.
- Submenu on a 390 px screen: the submenu has no room beside its row. It shows over the rows of the menu.
- Many rows: when the member types while the menu shows, a field with the typed text shows at the top of the menu. The menu then shows only the rows that match. The sketch has 3 rows and draws no field.
- No match: the menu shows one line that says that no action matches.
- Who is signed in: the menu does not name the member. Only the submenu shows the email of the account, as a label at its top. `navigation/account-menu` names the member at the head of the menu.
- Long name: the trigger cuts a long name with an ellipsis on one line.
- Keyboard: one press of Escape closes the submenu and the menu together. The focus goes back to the trigger.
- Slow network and failed load: not seen. The menu shows no data that loads.
- Sign out: not seen. The capture did not sign out, so it is not known if the source asks the member to confirm.

## Notes

- The owner's rule for this record: a pattern is general, and a product composes it with its own parts. So the sketch keeps only the parts that each product of this kind needs. It draws no part that belongs to one source.
- The owner's rule for each part: one part has one pattern. So this record draws the menu, and `settings/settings` draws the settings window.
- The first row of the source opens its settings, as the first row of the sketch does. The source also has a row for the members and a row for its desktop app. These rows are the product's own, so the sketch draws none of them.
- The sketch has no profile row and no notification row. A product puts these parts behind the settings row, or it adds its own rows.
- The source shows the shortcut keys of a row at the right of the row. The sketch draws no shortcut keys. A product that has shortcut keys adds them.
- In the sketch, a click on the row that has the arrow and the Right Arrow key also open the submenu. The capture did not try them in the source.
- In the source, the words of a row that is a link change their colour in 150 ms, ease. The agent read this value with `document.getAnimations()`. The highlight of a row shows at once.
- The source draws a line between the groups of rows. The sketch uses space between the groups.
- Keep these parts when the look changes: one press of Escape closes all layers, the focus goes back to the trigger, and the sign-out row stays apart from the other rows.
- The sketch keeps no brand and no picture of the source. The member and all words are sample content.
- The frames of the source are not committed.

## Variations

### `member-at-foot` — Foot menu
File: sketch-member-at-foot.html

Best for: a team product where a signed-in member checks which account is signed in, then reaches their settings and the way out.

Row opens: no rows. The menu holds actions, and it holds no records.

Related: `navigation/account-menu`, the same menu at the head of the side list, with no name and no email in the menu. It also draws the signed-out page. `settings/settings`, the window that the settings row opens.

#### States

- `member-at-foot-closed`: the page of the product. The trigger of the menu is at the foot of the side list. It shows the picture and the name of the member. Opens on: the page load, Escape, a press outside the menu, or a click on the trigger while the menu shows.
- `member-at-foot-menu-open`: the menu, open above the trigger and over the page. Its head shows the name and the email of the member. Its rows are a settings row, a help row, a Theme row with an arrow, a line and the sign-out row. Each row has an icon. Opens on: a click on the trigger.
- `member-at-foot-theme-open`: the menu, with the submenu open beside the Theme row. The menu opens up, so the submenu also opens up from its row. The submenu lists the themes, and the current theme has a check. Opens on: the pointer over the Theme row. The picture of the source shows no theme row and no such state.
- `member-at-foot-settings-open`: the page with the settings window over it. The window is a part of `settings/settings`, so the sketch draws it as a plain box with that name. Opens on: the settings row. Escape or a press outside the box opens `member-at-foot-closed`. The picture of the source shows no such state.
- `member-at-foot-signed-out`: the signed-out page. It is a part of `navigation/account-menu`, so the sketch draws it as a plain box with that name. Opens on: the sign-out row. The picture of the source shows no such state.

#### Transitions

The capture is one still picture, so the agent read no transition from the source. Each value is an estimate: the sketch plays the values of `navigation/account-menu`.
- `member-at-foot-closed` to `member-at-foot-menu-open`. Trigger: click the trigger. Moves: the menu goes from clear to solid. 35 ms, ease-out. estimated.
- `member-at-foot-closed` to `member-at-foot-menu-open`. Trigger: the same click. Moves: the menu grows from 98% of its size to its full size, from the corner next to the trigger. 160 ms, cubic-bezier(0, 0, 0.2, 1). estimated.
- `member-at-foot-menu-open` or `member-at-foot-theme-open` to `member-at-foot-closed`. Trigger: press Escape, press outside the menu or click the trigger. Moves: the menu goes to 98% of its size. 20 ms, linear. estimated.
- `member-at-foot-menu-open` or `member-at-foot-theme-open` to `member-at-foot-closed`. Trigger: the same action. Moves: after a delay of 20 ms, the menu goes from solid to clear. 110 ms, cubic-bezier(0, 0, 0.2, 1). estimated.
- `member-at-foot-menu-open` to `member-at-foot-theme-open`. Trigger: the pointer goes over the Theme row. Moves: the submenu shows at once beside its row. 0 ms, none. estimated.
- `member-at-foot-theme-open` to `member-at-foot-menu-open`. Trigger: the pointer goes over a different row. Moves: the submenu goes at once. 0 ms, none. estimated.
- `member-at-foot-menu-open` to `member-at-foot-settings-open`. Trigger: click the settings row. Moves: the menu goes and the box shows at once. 0 ms, none. estimated. The motion of the window belongs to `settings/settings`.
- `member-at-foot-settings-open` to `member-at-foot-closed`. Trigger: press Escape or press outside the box. Moves: the box goes at once. 0 ms, none. estimated.
- `member-at-foot-menu-open` to `member-at-foot-signed-out`. Trigger: click the sign-out row. Moves: the page changes at once. 0 ms, none. estimated.

#### Hard Cases

The picture of the source is 1280 px wide. So each case below 1000 px is the designer's choice, and the source does not show it.
- Below 1000 px: the side list is a tab bar. The trigger is the last tab of the tab bar, with the picture above the first name.
- Submenu from 600 to 999 px: the menu is at the right edge of the screen, so the submenu has no room at the right. It shows at the left of the menu.
- Submenu below 600 px: the submenu has no room beside its row. It shows over the rows of the menu.
- Long name: not seen. The sketch cuts a long name on the trigger with an ellipsis on one line. In the head of the menu, a long name or a long email goes to the next line.
- Keyboard: not seen. In the sketch, one press of Escape closes the submenu and the menu together, and the focus goes back to the trigger.
- Slow network and failed load: not seen. The menu shows no data that loads.
- Sign out: not seen. It is not known if the source asks the member to confirm.

#### Notes

- The owner's rule for this record: a pattern is general, and a product composes it with its own parts. So the sketch keeps only the parts that each product of this kind needs. A product adds its own rows between the head and the Theme row.
- The owner's rule for each part: one part has one pattern. So this record draws the menu. `settings/settings` draws the settings window, and `navigation/account-menu` draws the signed-out page. The profile and the notification settings are behind the settings row.
- The menu of the source also has a dashboard row, an invite row and an upgrade row, and its help row opens a submenu. An icon button stands beside its trigger. These parts are the product's own, so the sketch draws none of them.
- The picture of the source shows no theme row. The owner asked for a theme choice, and then for a submenu as in `navigation/account-menu`. The sketch puts the Theme row before the line.
- The coordinator of this capture read the entry of the menu in the source with `document.getAnimations()`: 2 animations, 120 ms, linear. The agent of this record did not read this value, so `transitions.json` does not have it.
- In the sketch, a click on the Theme row and the Right Arrow key also open the submenu.
- Keep these parts when the look changes: the head of the menu names the member, one press of Escape closes all layers, the focus goes back to the trigger, and the sign-out row stays apart from the other rows.
- The sketch keeps no brand and no picture of the source. The member and all words are sample content.
- The picture of the source is not committed.

### `workspace` — Workspace menu
File: sketch-workspace.html

Best for: a business tool where one person can work for more than one business. The menu says which business is open, leads to its settings, adds or links a different business, and signs the person out.

Row opens: no rows. The menu holds links and actions, and it holds no records.

Related: `navigation/account-menu` is the menu of the member: the profile, the theme and the way out. This record is the menu of the business. `layouts/app-frame` holds the head of the side list that opens this menu. `onboarding/referral-page` is the page that the link with the reward badge opens.

#### States

- `workspace-closed`: the head of the side list shows a square picture with the first letter of the business and its name. A chevron shows at the right end on hover and on keyboard focus. The chevron has its own room, so the name does not move. Opens on: the address of the product, Escape, or a click outside the menu.
- `workspace-menu-open`: a menu below the head, over the side list and the page. The head has a wash and a chevron that points up. The first block of the menu is on a pale ground. It repeats the picture at a larger size and the full name, with the plan of the business below the name. Then come 5 links to the settings of the business. The last of the 5 is the referral page, with a badge after its name. The badge has a gift glyph and the reward. Then come a group with "Add a business" and "Link a business", and the last group with Help and Sign out. A thin line is between two groups. Opens on: a click on the head.
- `workspace-signed-out`: the page after Sign out. It is a part of `navigation/account-menu`, so the sketch draws it as a plain box with that name. Opens on: Sign out.

#### Transitions

- `workspace-closed` to `workspace-menu-open`, and back. Trigger: a click on the head, Escape, or a click outside the menu. Moves: the menu shows and goes at once. 0 ms, none. estimated. The recorder read no transition on the menu at this step. It can miss a transition that is shorter than its interval.
- `workspace-menu-open` to `workspace-signed-out`. Trigger: a click on Sign out. Moves: the page changes at once. 0 ms, none. estimated.

#### Hard Cases

- Long name: the head cuts the name with 3 dots. The menu shows the full name on up to 2 lines.
- One business only: the group with "Add a business" and "Link a business" stays, because it is the only way to a second business.
- Narrow screen: below 600 px the side list is not beside the page. Its head is a bar above the page, and the menu below it takes the width of the screen. The menu scrolls when it is taller than the screen.
- Member without rights: a link to a part of the settings that the member cannot open does not show.

#### Notes

- The first block answers "where am I" before each action: the name and the plan of the open business.
- The settings links are the short way to the 4 parts of the settings that people open most. The fifth link sells the referral reward at the place where a person looks at the business. The first link opens the full settings.
- Sign out is the last row, after Help, with a line above the group. So a person does not hit it by mistake.
- Local components: the glyph `gift` in the reward badge.
- The owner found that this variation did not look good. The cause was an error in the sketch: the menu had no frame and no ground, it showed in the state `workspace-closed` too, and its rows lay over the side list. Now the menu is a framed layer that opens below the head, and the closed state shows no menu. On a phone, the page has its full width.
- Drawn by the agent: the `workspace-signed-out` state. The capture did not sign out, because that ends the session.
- Parts of the source that the sketch leaves out: the names of the source's own settings pages.

### `in-top-bar` — Account menu in a top bar
File: sketch-in-top-bar.html

Best for: a signed-in product whose frame has no side list. A bare avatar button at the right end of the top bar opens the menu of the member. For the owner to confirm.

Row opens: no rows. The menu holds actions, and it holds no records.

Related: `navigation/account-menu` is the same menu at the head of the side list, with a name and a chevron on the trigger. `settings/settings` is the window that the settings row opens.

#### States

- `in-top-bar-closed`: the page with a top bar. At the right end of the bar, a bare avatar button shows the picture of the member, with no name and no chevron. Opens on: the page load, Escape, a press outside the menu, or a click on the trigger while the menu shows.
- `in-top-bar-menu-open`: the menu, open below the trigger and over the page. It has one row for each action. The first row opens the settings. One row has an arrow, and it opens a submenu. The sign-out row is apart from the other rows. Opens on: a click on the trigger.
- `in-top-bar-theme-open`: the menu, with the submenu open beside its row. The submenu lists the choices, and the current choice has a check. Opens on: the pointer over the row that has the arrow.
- `in-top-bar-settings-open`: the page with the settings window over it. The window is a part of `settings/settings`, so the sketch draws it as a plain box with that name. Opens on: the settings row.
- `in-top-bar-signed-out`: the page that says the member is signed out, with one button to sign in again. Opens on: the sign-out row. The source shows no such state, because the capture did not sign out.

#### Transitions

The top bar of the source shows a bare avatar button, but the capture read no transition for it. Each value is an estimate: the sketch plays the values of `navigation/account-menu`.
- `in-top-bar-closed` to `in-top-bar-menu-open`. Trigger: click the trigger. Moves: the menu goes from clear to solid. 35 ms, ease-out. estimated.
- `in-top-bar-closed` to `in-top-bar-menu-open`. Trigger: the same click. Moves: the menu grows from 98% of its size to its full size, from the corner next to the trigger. 160 ms, cubic-bezier(0, 0, 0.2, 1). estimated.
- `in-top-bar-menu-open` or `in-top-bar-theme-open` to `in-top-bar-closed`. Trigger: press Escape, press outside the menu or click the trigger. Moves: the menu goes to 98% of its size. 20 ms, linear. estimated.
- `in-top-bar-menu-open` or `in-top-bar-theme-open` to `in-top-bar-closed`. Trigger: the same action. Moves: after a delay of 20 ms, the menu goes from solid to clear. 110 ms, cubic-bezier(0, 0, 0.2, 1). estimated.
- `in-top-bar-menu-open` to `in-top-bar-theme-open`. Trigger: the pointer goes over the row that has the arrow. Moves: the submenu shows at once beside its row. 0 ms, none. estimated.
- `in-top-bar-theme-open` to `in-top-bar-menu-open`. Trigger: the pointer goes over a different row. Moves: the submenu goes at once. 0 ms, none. estimated.
- `in-top-bar-menu-open` to `in-top-bar-settings-open`. Trigger: click the settings row. Moves: the menu goes and the box shows at once. 0 ms, none. estimated. The motion of the window belongs to `settings/settings`.
- `in-top-bar-settings-open` to `in-top-bar-closed`. Trigger: press Escape or press outside the box. Moves: the box goes at once. 0 ms, none. estimated.
- `in-top-bar-menu-open` to `in-top-bar-signed-out`. Trigger: click the sign-out row. Moves: the page changes at once. 0 ms, none. estimated.

#### Hard Cases

- 390 px screen: the bare avatar button stays at the right end of the bar. The menu is as wide as the screen allows, and it scrolls when it is taller than the screen.
- Submenu on a 390 px screen: the submenu has no room beside its row. It shows over the rows of the menu.
- Long name: the trigger shows no name, so a long name is not cut. The menu does not name the member. Only the submenu shows the email of the account.
- Keyboard: one press of Escape closes the submenu and the menu together. The focus goes back to the trigger.
- Sign out: not seen. The capture did not sign out.

#### Notes

- The trigger is a bare avatar, because the top bar has no room for a name and a chevron. The menu below it is the same menu as in `navigation/account-menu`.
- Keep these parts when the look changes: one press of Escape closes all layers, the focus goes back to the trigger, and the sign-out row stays apart from the other rows.
- The sketch keeps no brand and no picture of the source. The member and all words are sample content.
- This variation takes the rows of the menu from the base. It changes only the trigger and its place.
