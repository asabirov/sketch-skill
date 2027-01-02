# Changelog

## 0.60.0 — 2027-01-02

### Added

- **Active sessions.** A new pattern. A person sees each device that is signed in to the account, reads where and when it was used, and signs out one device or all other devices. It has 9 states. ([issue](https://github.com/asabirov/sketch-skill/issues/296), [PR](https://github.com/asabirov/sketch-skill/pull/312))
- **API keys.** A new pattern with 8 states for the keys of an account. A second form, for signing keys, has 3 states. ([issue](https://github.com/asabirov/sketch-skill/issues/297), [PR](https://github.com/asabirov/sketch-skill/pull/311))
- **Connected accounts.** A new pattern. A signed-in person links and removes their own account in another product. It has 8 states. ([issue](https://github.com/asabirov/sketch-skill/issues/299), [PR](https://github.com/asabirov/sketch-skill/pull/317))

### Changed

- **Settings.** A new form, `dialog`, shows the settings in a wide window, with a search and 6 states. The old states are still there. ([issue](https://github.com/asabirov/sketch-skill/issues/295), [PR](https://github.com/asabirov/sketch-skill/pull/313))
- **Passkey setup.** A new state shows an account with no passkey. The page and its windows hide their scroll bars and still scroll with the wheel, touch and the keys. The old states are still there. ([issue](https://github.com/asabirov/sketch-skill/issues/298), [PR](https://github.com/asabirov/sketch-skill/pull/314))
- **Drawing rules.** A new sketch can put a group of settings cards on one light tone. It can hide the scroll bar of an area that the wheel, touch and the keys all scroll. It can also use a wide settings window. ([issue](https://github.com/asabirov/sketch-skill/issues/295), [PR](https://github.com/asabirov/sketch-skill/pull/313))

### Fixed

- **Passkey setup.** When you close a window of the passkey setup, the focus goes back to the button that opened it. Before, the page lost the focus. ([issue](https://github.com/asabirov/sketch-skill/issues/298), [PR](https://github.com/asabirov/sketch-skill/pull/320))
- **Settings links.** A press on the section that is already open now moves the focus to the title of that section. Before, the press did nothing. ([issue](https://github.com/asabirov/sketch-skill/issues/295), [PR](https://github.com/asabirov/sketch-skill/pull/313))

## 0.57.0 — 2027-01-02

### Added

- **Action feedback.** A new pattern for a small action on a record, such as follow, save or invite. The same button shows that the action is pending, and then that it is done. It has 8 states. ([issue](https://github.com/asabirov/sketch-skill/issues/254), [PR](https://github.com/asabirov/sketch-skill/pull/276))
- **Decision stack.** A new pattern for a short queue of records. You go through the cards one at a time and give each card one of 2 answers, such as skip or shortlist. You can undo an answer. It has 8 states. ([issue](https://github.com/asabirov/sketch-skill/issues/255), [PR](https://github.com/asabirov/sketch-skill/pull/279))
- **Hold to confirm.** A new pattern for an action that needs a clear intent, such as a delete. You hold the button until it fills, and a release before the end cancels the action. It has 8 states. ([issue](https://github.com/asabirov/sketch-skill/issues/256), [PR](https://github.com/asabirov/sketch-skill/pull/277))
- **Activity island.** A new pattern that keeps one live activity in view while you do other work, such as a call, a timer or a track that plays. It has 10 states. ([issue](https://github.com/asabirov/sketch-skill/issues/258), [PR](https://github.com/asabirov/sketch-skill/pull/278))

### Changed

- **Row swipe actions.** When you swipe a row far, the first action now grows smoothly over the other actions. The pattern now also covers a device with a mouse, where a menu on the row holds the actions. It has 15 states. ([issue](https://github.com/asabirov/sketch-skill/issues/257), [PR](https://github.com/asabirov/sketch-skill/pull/280))

## 0.55.0 — 2027-01-02

### Added

- **Scatter chart.** A new pattern compares two numbers of each item, such as the risk and the return of each holding. Each item is one small dot, and each axis has its name in words. ([issue](https://github.com/asabirov/sketch-skill/issues/308), [PR](https://github.com/asabirov/sketch-skill/pull/327))

### Changed

- **Plans and billing.** A new drawing replaces the old page. It shows the plan, the payment card, the use of each limit and the invoices of one paid account on one page. You can pay a failed invoice in a small window, change the label of the card and download an invoice. It has 6 states. The old page for an account with more than one product is gone. ([issue](https://github.com/asabirov/sketch-skill/issues/309), [PR](https://github.com/asabirov/sketch-skill/pull/328))

## 0.52.0 — 2027-01-01

### Changed

- **What's new card.** Two new quiet forms with 36 states in total. In the first, the news of a big release waits at the foot of the side list as a small card with no buttons, and a click opens a window with all the news. In the second, for a product with no side list, the same card floats at the bottom left corner of the window. The old states are the same. ([issue](https://github.com/asabirov/sketch-skill/issues/302), [PR](https://github.com/asabirov/sketch-skill/pull/315))
- **Per-section save page.** A new drawing replaces the old page. Each row shows its value as text, and an Edit link opens a small window for that one value. A short message names each saved change. On a phone, you tap a row and its editor opens as a sheet from the bottom edge. ([issue](https://github.com/asabirov/sketch-skill/issues/301), [PR](https://github.com/asabirov/sketch-skill/pull/319))

## 0.49.0 — 2027-01-01

### Added

- **Checkout on one page.** A new pattern. A person buys a plan with seats and add-ons and pays by card on one page. Each change of the order changes the total in place. It has 9 states, and a second form with the summary of the order at the side has 9 states too. ([issue](https://github.com/asabirov/sketch-skill/issues/261), [PR](https://github.com/asabirov/sketch-skill/pull/287))

### Changed

- **Email code sign-up.** The pattern has a new form, `centered`, with 7 states. A person signs in with an emailed code in one centered card. The old states are the same. ([issue](https://github.com/asabirov/sketch-skill/issues/259), [PR](https://github.com/asabirov/sketch-skill/pull/285))
- **Passkey sign-in.** The pattern has a new form, `centered`, with 3 states. The sign-in is one centered card. The old states are the same. ([issue](https://github.com/asabirov/sketch-skill/issues/260), [PR](https://github.com/asabirov/sketch-skill/pull/288))
- **First steps checklist.** A new version replaces the old one. The first tasks of a workspace are in one card. One step is open at a time, a tick moves a step to a folded list, and a ring shows the progress. It has 11 states. ([issue](https://github.com/asabirov/sketch-skill/issues/262), [PR](https://github.com/asabirov/sketch-skill/pull/286))
- **Member profile.** A new version replaces the old one. The page shows a member to the team, with the activity of the week and the projects. It has 10 states. The old public page with the sign-in wall for guests is gone. ([issue](https://github.com/asabirov/sketch-skill/issues/263), [PR](https://github.com/asabirov/sketch-skill/pull/289))

## 0.48.0 — 2027-01-01

### Added

- **Code block.** A new pattern that shows the code of one file, with the changed lines marked or as plain code. You copy or download the file from the head of the block. A long line scrolls inside the block. ([issue](https://github.com/asabirov/sketch-skill/issues/267), [PR](https://github.com/asabirov/sketch-skill/pull/283))

### Changed

- **Per-section save settings.** A new form, fields in the row, with 11 states. You change a value in its row, each change saves by itself, and a short message names it. ([issue](https://github.com/asabirov/sketch-skill/issues/264), [PR](https://github.com/asabirov/sketch-skill/pull/281))
- **Loading state.** Two new states for a phone: a page that loads, and a page that could not load, with a Retry button. ([issue](https://github.com/asabirov/sketch-skill/issues/266), [PR](https://github.com/asabirov/sketch-skill/pull/282))
- **Closing call to action.** Three new forms. Centered has one offer with 2 buttons and a line of proof. Split has the offer beside a small example of the product. Banner is a band at the top of a page that a person can dismiss. ([issue](https://github.com/asabirov/sketch-skill/issues/268), [PR](https://github.com/asabirov/sketch-skill/pull/284))

### Fixed

- **Day strip.** On the first day of a month, a strip of days now stands at its last day when the page opens. Before, it could stop a little before its end. ([issue](https://github.com/asabirov/sketch-skill/issues/274), [PR](https://github.com/asabirov/sketch-skill/pull/290))

## 0.47.0 — 2026-12-31

### Changed

- **Day grid of counts.** The grid has no legend now. You see the date and the exact count of a day when you point at the day, tap it or move to it with the keyboard. Before, a tap on a touch screen showed nothing. New sketches of a day grid follow the same rule. Every other chart keeps its key. ([issue](https://github.com/asabirov/sketch-skill/issues/251), [PR](https://github.com/asabirov/sketch-skill/pull/252))

## 0.46.0 — 2026-12-28

### Added

- **Command palette.** A new pattern. A person opens the palette with Command K or Control K, types a part of a name, and runs the command with Enter. It has 6 states, with a state for no result and a state for a long name. ([issue](https://github.com/asabirov/sketch-skill/issues/234), [PR](https://github.com/asabirov/sketch-skill/pull/248))

### Changed

- **Bottom sheet.** The bottom sheet has a new form, `stack`, with 8 states. A person opens settings in levels, and each row opens a deeper sheet above the open one. In a wide window, the `two-heights` and `browse` forms keep the width of a phone. ([issue](https://github.com/asabirov/sketch-skill/issues/233), [PR](https://github.com/asabirov/sketch-skill/pull/247))
- **Action menu.** The pattern that was titled "Move money menu" is now "Action menu". Its main form now stands in the page head and has 6 states in place of 2, with hover and focus, a long label, a disabled row and a sheet on a phone. The menu now opens, moves its mark between rows and closes with the named motions of the kit. ([issue](https://github.com/asabirov/sketch-skill/issues/237), [PR](https://github.com/asabirov/sketch-skill/pull/249))

## 0.45.0 — 2026-12-27

### Added

- **Panel tabs.** A new pattern for one record or one area with a few parts of equal weight. A person changes the part with a tab and stays on the page. A More menu holds the tabs that do not fit. ([issue](https://github.com/asabirov/sketch-skill/issues/235), [PR](https://github.com/asabirov/sketch-skill/pull/239))
- **Work panel.** A new pattern for a product where a person works on one page and opens tools beside it, such as a terminal, a browser and notes, each in its own tab. A person changes the width of the panel with a drag or with the keyboard. ([issue](https://github.com/asabirov/sketch-skill/issues/232), [PR](https://github.com/asabirov/sketch-skill/pull/241))
- **App with work panel.** A new template. A side list of projects stands at the left of the page, and a work panel of tools in tabs stands at the right. Tabs for the open pages can stand at the top of the page. The page tabs, the work panel and its tabs are each optional, and the other parts fill the space. From 1000 px, both sides stand beside the page. Below 1000 px, a button opens each side over the page, one at a time. ([issue](https://github.com/asabirov/sketch-skill/issues/238), [PR](https://github.com/asabirov/sketch-skill/pull/243), [PR](https://github.com/asabirov/sketch-skill/pull/245), [PR](https://github.com/asabirov/sketch-skill/pull/246))

### Changed

- **App frame.** The side-list form of the frame now has a loading state. The side list is real, and pale blocks stand for the title and the content of the page until the page comes in. The frame also has a new optional slot for page tabs: a tab bar at the top of the page for the open pages, with a close button on each tab and a button for a new page. ([issue](https://github.com/asabirov/sketch-skill/issues/231), [PR](https://github.com/asabirov/sketch-skill/pull/240), [PR](https://github.com/asabirov/sketch-skill/pull/246))
- **Side list.** The side list now has 10 states in place of 3. A person folds the list to a rail of icons and changes its width with a drag. A folded rail scrolls, and it shows the name of the focused icon beside it. On a narrow screen, the list opens over the page. ([issue](https://github.com/asabirov/sketch-skill/issues/236), [PR](https://github.com/asabirov/sketch-skill/pull/242))

## 0.44.1 — 2026-12-27

### Fixed

- **Old pattern names.** Six old pattern names, such as `comment-sort` and `card-strips`, now open the sketch that holds that content. Before, they pointed to sketches that the library no longer has. ([issue](https://github.com/asabirov/sketch-skill/issues/228), [PR](https://github.com/asabirov/sketch-skill/pull/229))

## 0.44.0 — 2026-12-26

### Migration

1. If a sketch of yours uses the `sketch-slide-in` class, remove the class. The panel then shows with no slide. (See **Slide-in panel motion**.)

### Added

- **Update available card.** A new pattern for a desktop app. A card over the lower right corner tells a person that a new version is ready. It has 20 states. The dismissed state is its quiet form. ([issue](https://github.com/asabirov/sketch-skill/issues/225), [PR](https://github.com/asabirov/sketch-skill/pull/226))
- **Spin and pulse motions.** The kit now has a spin motion and a pulse motion for a loading mark. Eight sketches use them in place of their own copies. ([issue](https://github.com/asabirov/sketch-skill/issues/221), [PR](https://github.com/asabirov/sketch-skill/pull/224))

### Changed

- **Kit motions.** Dialogs, popovers, menus and toasts now open and close with the kit open and close motions. A motion that moves an element in or out now uses one easing curve. ([issue](https://github.com/asabirov/sketch-skill/issues/221), [PR](https://github.com/asabirov/sketch-skill/pull/224))
- **Sketch motions.** Many sketches now use the kit motions and their settings in place of their own copies. ([issue](https://github.com/asabirov/sketch-skill/issues/221), [PR](https://github.com/asabirov/sketch-skill/pull/224))

### Fixed

- **Reduced motion.** When you ask for reduced motion, the switch and the settings, first-run questions and live preview sign-up sketches no longer move. ([issue](https://github.com/asabirov/sketch-skill/issues/221), [PR](https://github.com/asabirov/sketch-skill/pull/224))
- **Hidden after a motion.** An element that a motion takes away is now hidden when the motion ends. The next motion of that element first removes the old styles. ([issue](https://github.com/asabirov/sketch-skill/issues/221), [PR](https://github.com/asabirov/sketch-skill/pull/224))

### Removed

- **Slide-in panel motion.** The kit no longer has the slide-in motion for a panel at the right edge. ([issue](https://github.com/asabirov/sketch-skill/issues/221), [PR](https://github.com/asabirov/sketch-skill/pull/224))

## 0.43.0 — 2026-12-25

### Added

- A new metric-detail pattern in the analytics category, with its states and transitions. ([#222](https://github.com/asabirov/sketch-skill/pull/222))

### Changed

- Six duplicate patterns merge into four: conversation-pane into messenger, card-strips and wide-grid into fact-cards, ranked-groups and sort-heads into leaderboard, and avatar-upload into image-upload-modal. ([#222](https://github.com/asabirov/sketch-skill/pull/222))
- Three full templates become short start pages that use kit parts only: metric-detail, notes-three-columns and per-section-save. ([#222](https://github.com/asabirov/sketch-skill/pull/222))

### Fixed

- The action menu no longer scrolls sideways at a narrow width. The actions that do not fit move into the More menu. ([#222](https://github.com/asabirov/sketch-skill/pull/222))

## 0.42.0 — 2026-12-25

### Added

- The kit loads the Geist font, also in a sketch that you save as one file. ([#223](https://github.com/asabirov/sketch-skill/pull/223))
- New kit parts: a tile, a secret, a notice, a tip, a picture choice card, a tight stack, a column that fills the screen below the bar, a main number and a number cell that aligns to the right. ([#223](https://github.com/asabirov/sketch-skill/pull/223))
- Tabs, menu items, links, row cards, choice cards and drop zones now move a little when you press them, as buttons do. ([#223](https://github.com/asabirov/sketch-skill/pull/223))
- A menu item with the keyboard focus now looks different from a menu item under the pointer. ([#223](https://github.com/asabirov/sketch-skill/pull/223))
- You can set the text and the screen reader labels of the day strip. ([#223](https://github.com/asabirov/sketch-skill/pull/223))

### Changed

- A split dialog now shows its picture and two columns from 600 px wide, not from 720 px. ([#223](https://github.com/asabirov/sketch-skill/pull/223))
- Screens, split panes and drawers now fit the visible height of the browser when its bars show or hide. ([#223](https://github.com/asabirov/sketch-skill/pull/223))
- The drawer now has the same drawn outline and stack level as the other overlays. ([#223](https://github.com/asabirov/sketch-skill/pull/223))
- Headings, numbers, gaps and text margins in templates now come from the kit, not from sizes set by hand. ([#223](https://github.com/asabirov/sketch-skill/pull/223))
- A field with an error has one look in each part of the kit. ([#223](https://github.com/asabirov/sketch-skill/pull/223))
- The kit docs describe more kit parts, icons and variables, and the gallery shows facts and reference level examples. ([#223](https://github.com/asabirov/sketch-skill/pull/223))
- The kit has new script names for the toast, the start and the glyphs. The old names still work. ([#223](https://github.com/asabirov/sketch-skill/pull/223))
- Chart bars and goal tracks now have hand-drawn uneven edges, chart rules, table rules and split dividers now draw as wavy strokes, and a reference level label now sits above the plot. ([#223](https://github.com/asabirov/sketch-skill/pull/223))

### Fixed

- The words of a pressed soft chip and the icon of a pressed soft icon button are now easy to see. ([#223](https://github.com/asabirov/sketch-skill/pull/223))
- A page that uses a glyph with no glyph table now still draws its frame, tabs and states. ([#223](https://github.com/asabirov/sketch-skill/pull/223))
- A frame no longer shows an error when a page replaces its content. ([#223](https://github.com/asabirov/sketch-skill/pull/223))
- A disabled button, chip, icon button, menu item, tab, tile or row card no longer changes when the pointer is on it. A disabled grip now has the same faded look as the other disabled controls. ([#223](https://github.com/asabirov/sketch-skill/pull/223))

## 0.41.0 — 2026-12-24

### Changed

- **What's new card.** The card has 2 more cases. It tells a person about a setting that the product already turned on, with a way to turn it off. After "Try it", the card grows in place into a window with the options of the feature, with Back and Done. ([issue](https://github.com/asabirov/sketch-skill/issues/218), [PR](https://github.com/asabirov/sketch-skill/pull/219))

## 0.40.0 — 2026-12-23

### Fixed

- **State focus.** A control that changes the state address now moves the focus into the menu or dialog that the new state opens. On the first load of a state address, the focus stays on the page. Escape closes the layer and returns the focus to its trigger. ([issue](https://github.com/asabirov/sketch-skill/issues/215), [PR](https://github.com/asabirov/sketch-skill/pull/217))

## 0.39.0 — 2026-12-23

### Changed

- **Metric detail.** The data table fills its box, and the chart and its dates scroll with the table. Each chart period is above its table column. The legend is gone, and the row names keep the line keys. Space of 64 px, with no line, separates the chart dates from the table. Export is an icon at the right end of the toolbar. Copy link, Open in report tool, the Updated line and the breadcrumb are gone. ([issue](https://github.com/asabirov/sketch-skill/issues/215), [PR](https://github.com/asabirov/sketch-skill/pull/216))
- **Chart data table.** The year line of each table header and chart date starts 2 px below the date. ([issue](https://github.com/asabirov/sketch-skill/issues/215), [PR](https://github.com/asabirov/sketch-skill/pull/216))

## 0.38.0 — 2026-12-19

### Added

- **Area start page.** A page template for the first visit to one product area. It shows independent tasks as start action cards, with a guide. ([issue](https://github.com/asabirov/sketch-skill/issues/155), [PR](https://github.com/asabirov/sketch-skill/pull/184))
- **Context menu with a preview.** A pattern for a phone list. A person keeps a finger on a row. The row lifts as a card over a dim page. A menu of the record's actions opens under the card. ([issue](https://github.com/asabirov/sketch-skill/issues/192), [PR](https://github.com/asabirov/sketch-skill/pull/205))
- **First-run questions.** Before the first screen of a reading app, a few questions ask a new person for their time and topics. A reminder card and one practice task follow. On a tablet and a wide screen, a preview of the first screen fills in beside the questions. ([issue](https://github.com/asabirov/sketch-skill/issues/188), [PR](https://github.com/asabirov/sketch-skill/pull/204))
- **Large title bar.** Each main page of a phone app shows its name in large letters at the top. The name stays in view while the person scrolls. The search is one pull away. ([issue](https://github.com/asabirov/sketch-skill/issues/193), [PR](https://github.com/asabirov/sketch-skill/pull/209))
- **Metric detail.** A page template for studying one metric over time. It has a chart, a data table, a comparison and a grouping into several lines. ([issue](https://github.com/asabirov/sketch-skill/issues/153), [PR](https://github.com/asabirov/sketch-skill/pull/210))
- **Pull to refresh.** In a phone app, the server changes a list. The person pulls the list down at its top to get the newest content. The old rows stay on the screen during the refresh. A failed refresh says so. ([issue](https://github.com/asabirov/sketch-skill/issues/190), [PR](https://github.com/asabirov/sketch-skill/pull/203))
- **Row swipe actions.** A pattern for a phone list. A person drags one row to the side and does the most frequent action on that record, without opening it. A long drag does the action in one move. A delete has an Undo. ([issue](https://github.com/asabirov/sketch-skill/issues/191), [PR](https://github.com/asabirov/sketch-skill/pull/202))
- **Streak counter.** A person starts a daily streak with a slide. The person sees the 7 days of the week and the next goal. Later the person sees if the streak is safe, at risk or lost. ([issue](https://github.com/asabirov/sketch-skill/issues/189), [PR](https://github.com/asabirov/sketch-skill/pull/204))
- **What's new card.** One time, a card over a corner of the app tells a person about a new feature, with a moving preview. The person tries the feature or puts the news off. ([issue](https://github.com/asabirov/sketch-skill/issues/186), [PR](https://github.com/asabirov/sketch-skill/pull/201))

## 0.37.0 — 2026-12-19

### Added

- **Add filter chips.** A report reader adds a grouping, a comparison or a filter in two steps, then edits or removes its chip. ([issue](https://github.com/asabirov/sketch-skill/issues/138), [PR](https://github.com/asabirov/sketch-skill/pull/160))
- **Chart data table.** A report reader checks the exact value of each chart period in a table below the chart. Each chart period sits above its table column, a hover shows a tooltip, and a click marks the period in the table. ([issue](https://github.com/asabirov/sketch-skill/issues/139), [PR](https://github.com/asabirov/sketch-skill/pull/182))
- **Compare period.** A report reader chooses an earlier period and checks its line against the current period. ([issue](https://github.com/asabirov/sketch-skill/issues/140), [PR](https://github.com/asabirov/sketch-skill/pull/161))
- **Page feedback.** People send feedback about the current page without leaving it. ([issue](https://github.com/asabirov/sketch-skill/issues/142), [PR](https://github.com/asabirov/sketch-skill/pull/170))
- **Activity timeline.** An operator checks the order of changes to one record and adds a note to it. ([issue](https://github.com/asabirov/sketch-skill/issues/143), [PR](https://github.com/asabirov/sketch-skill/pull/178))
- **Filter tabs.** People narrow a long list to one status with one click. ([issue](https://github.com/asabirov/sketch-skill/issues/144), [PR](https://github.com/asabirov/sketch-skill/pull/162))
- **Key-value editor.** An operator keeps free key and value pairs on one record. ([issue](https://github.com/asabirov/sketch-skill/issues/145), [PR](https://github.com/asabirov/sketch-skill/pull/179))
- **Line item breakdown.** An operator checks how adjustments change the net amount of one record. ([issue](https://github.com/asabirov/sketch-skill/issues/146), [PR](https://github.com/asabirov/sketch-skill/pull/176))
- **Property sidebar.** An operator reads and copies the properties of one record beside its main content. ([issue](https://github.com/asabirov/sketch-skill/issues/147), [PR](https://github.com/asabirov/sketch-skill/pull/177))

### Changed

- **Dashboard grid.** The dashboard grid pattern now has one edit mode and a card library. Each person adds, removes and reorders cards on each screen width. A card lifts when you drag it, and card settings open in a popover. ([issue](https://github.com/asabirov/sketch-skill/issues/141), [PR](https://github.com/asabirov/sketch-skill/pull/159))

### Fixed

- **Sign-in methods on a phone.** On a phone, each value of a sign-in methods row now has its own line, so the row does not wrap in an uneven way with the system font of a Mac or an iPhone. ([PR](https://github.com/asabirov/sketch-skill/pull/207))

## 0.36.0 — 2026-12-18

### Added

- **Table settings.** A table reader shows or hides columns and turns text wrapping on or off from one settings button, without leaving the table. The record links to table view menus, whose Display settings button can open this panel. ([issue](https://github.com/asabirov/sketch-skill/issues/148), [PR](https://github.com/asabirov/sketch-skill/pull/165), [PR](https://github.com/asabirov/sketch-skill/pull/174))
- **Tip carousel.** A guidance rail shows one learning tip at a time. Previous and next arrows with a position count move between the tips, and each tip can be closed. ([issue](https://github.com/asabirov/sketch-skill/issues/152), [PR](https://github.com/asabirov/sketch-skill/pull/166), [PR](https://github.com/asabirov/sketch-skill/pull/172))
- **Start action cards.** Cards let a person start independent tasks or learn about one product area. Each card has a picture, a title, a description and an action. ([issue](https://github.com/asabirov/sketch-skill/issues/151), [PR](https://github.com/asabirov/sketch-skill/pull/167))

### Changed

- **Sidebar shortcuts replaces sidebar bookmarks.** The pattern keeps the pages that each person uses often one click away. A second sketch adds a list of recent pages that a person can pin. The old name points to the new record. ([issue](https://github.com/asabirov/sketch-skill/issues/149), [PR](https://github.com/asabirov/sketch-skill/pull/168), [PR](https://github.com/asabirov/sketch-skill/pull/171))

## 0.35.0 — 2026-12-17

### Changed

- **Day strip in the audit log and the activity log.** Both patterns now share one day strip that shows every day of the log up to today, each with its label. It opens at the newest day, or at the chosen day. You move it sideways with its scrollbar, a drag scrolls, and a press-and-hold then drag chooses a range. A hollow dot marks a day with no actions. ([issue](https://github.com/asabirov/sketch-skill/issues/121), [PR](https://github.com/asabirov/sketch-skill/pull/132))
- **Table cells line up.** In kit tables, the first text line of each cell now sits on one baseline, also with two-line names and 44 px controls. Controls keep their label and icon centred, and an empty label no longer makes a row taller. ([issue](https://github.com/asabirov/sketch-skill/issues/121), [PR](https://github.com/asabirov/sketch-skill/pull/133))

### Fixed

- **Empty audit-log day.** An audit-log day with no actions now says why, and gives buttons to the nearest days that have actions. ([issue](https://github.com/asabirov/sketch-skill/issues/121), [PR](https://github.com/asabirov/sketch-skill/pull/132))

## 0.34.0 — 2026-12-17

### Added

- **Platforms of each record.** Each pattern, template and prototype now says which platforms it fits: a mobile app, a desktop app, the web or all of them. The library lists show the platforms next to each record, and the library check refuses a record with no platforms or an unknown value. ([issue](https://github.com/asabirov/sketch-skill/issues/136), [PR](https://github.com/asabirov/sketch-skill/pull/137))
- **Template proposals.** You can now propose a whole template from your capture repository, the same way as a pattern or a prototype. A template proposal waits until each pattern proposal that it lists is shipped or closed. ([issue](https://github.com/asabirov/sketch-skill/issues/134), [PR](https://github.com/asabirov/sketch-skill/pull/135))

### Fixed

- **Kit part comments and safe library scans.** Each shared part of the sketch kit has its short comment again, and the library check never reads a file outside the repository through a link. ([issue](https://github.com/asabirov/sketch-skill/issues/121), [PR](https://github.com/asabirov/sketch-skill/pull/130))

## 0.33.0 — 2026-12-16

### Migration

1. If you open a template or a prototype by its folder path, use its new path. A moved template has its old category in front of its name, such as `templates/data/board-kanban` for the old `templates/board/kanban`. The support chat prototype is now `prototypes/communication/support-chat`. `scripts/name_map.json` lists each old and new path. (See **One category list**.)

### Added

- **Attachment states in the message box.** The message box pattern shows each attached file as a compact tile while it uploads, with its progress, and shows a failed or refused file with its reason. Retry and Remove act on the failed file only, Send waits for the uploads, and the attach control is a "+" named Attach. ([issue](https://github.com/asabirov/sketch-skill/issues/122), [PR](https://github.com/asabirov/sketch-skill/pull/127))
- **Rule for where a new record goes.** The skill says when a new sketch is a prototype, a pattern or a template, and each record names the patterns it uses in one `Patterns:` line, which the library check reads. ([issue](https://github.com/asabirov/sketch-skill/issues/121), [PR](https://github.com/asabirov/sketch-skill/pull/125), [PR](https://github.com/asabirov/sketch-skill/pull/128))

### Changed

- **One category list.** Templates and prototypes now use the same 15 categories as patterns, so 25 templates and 1 prototype moved to a new folder. ([issue](https://github.com/asabirov/sketch-skill/issues/121), [PR](https://github.com/asabirov/sketch-skill/pull/123))
- **More parts in the kit.** 26 components that many sketches drew for themselves, such as the soft and quiet buttons, are now kit parts, and the sketches use the kit parts. ([issue](https://github.com/asabirov/sketch-skill/issues/121), [PR](https://github.com/asabirov/sketch-skill/pull/124))

## 0.32.0 — 2026-12-12

### Added

- **Image upload window.** You can sketch the whole upload of an image in one window: the current image with its name and Remove, a drop zone, the crop, the upload and the save. A long file name stays on one line and shows in full when you point at it. ([issue](https://github.com/asabirov/sketch-skill/issues/109), [PR](https://github.com/asabirov/sketch-skill/pull/110))
- **Logo row in per-section save.** The per-section save page and pattern have a Logo row. It shows the logo with an Edit link, and Edit opens the image upload window. A saved or removed logo shows a short message. ([issue](https://github.com/asabirov/sketch-skill/issues/109), [PR](https://github.com/asabirov/sketch-skill/pull/112))

### Changed

- **Kit dialogs.** Every kit dialog is now a centred window at each screen width, not a bottom sheet on a phone. The backdrop blurs the page and does not darken it. The rules list each dialog that may be wider, such as the 640 px global search window. On a phone, a window keeps 32 px from each side of the screen. On a 360 px screen, it keeps 24 px, and on a narrower screen less, but at least 16 px. The window height follows its content in Safari too, also in an older Safari that stretched the window to the screen height. ([issue](https://github.com/asabirov/sketch-skill/issues/109), [PR](https://github.com/asabirov/sketch-skill/pull/113), [PR](https://github.com/asabirov/sketch-skill/pull/119))

## 0.31.0 — 2026-12-09

### Added

- **Per-section save settings page.** You can start a sketch of a settings page with no Save button, where each row saves by itself and shows when it is saving, saved or failed, with a retry. The page has 4 groups of settings and shows each value as text. An Edit link opens a small window for that value, a theme picker, or one window for a group of check boxes, choices and switches that the row sums up. ([issue](https://github.com/asabirov/sketch-skill/issues/104), [PR](https://github.com/asabirov/sketch-skill/pull/105))
- **Per-section save settings pattern.** The pattern library has the same page as a pattern, with each of its states. ([issue](https://github.com/asabirov/sketch-skill/issues/104), [PR](https://github.com/asabirov/sketch-skill/pull/105))

### Fixed

- An icon next to text, such as the chevron on an Edit link, now matches the text size and sits on its centre line. An icon alone, such as a workspace icon in a rail or a tab-bar icon, keeps 20px. ([issue](https://github.com/asabirov/sketch-skill/issues/104), [PR](https://github.com/asabirov/sketch-skill/pull/105))

## 0.30.0 — 2026-12-05

### Added

- 2 onboarding patterns that split the sign-up flow from the setup flow: [`onboarding/workspace-setup-steps`](patterns/onboarding/workspace-setup-steps/sketch.html) with 6 states, the setup steps a new team does before the app (who you are, invite the team, connect tools, what you use the product for, and an optional plan offer), and [`onboarding/first-steps-checklist`](patterns/onboarding/first-steps-checklist/sketch.html) with 7 states, a sidebar card that lists the first tasks a new workspace does inside the app, each task in its own dialog with a small reward. ([#100](https://github.com/asabirov/sketch-skill/pull/100))

### Changed

- The 2 account sign-up patterns now cover only the sign-up. [`account/live-preview-signup`](patterns/account/live-preview-signup/sketch.html) keeps the workspace name, your name and the welcome email, and [`account/email-code-signup`](patterns/account/email-code-signup/sketch.html) keeps the emailed-code sign-in and the new workspace. Their onboarding steps now live in the 2 new onboarding patterns, which each pattern opens. ([#101](https://github.com/asabirov/sketch-skill/pull/101))

## 0.29.0 — 2026-12-04

### Added

- 4 file upload patterns: [`data/file-field`](patterns/data/file-field/sketch.html) with 23 states, [`profile/avatar-upload`](patterns/profile/avatar-upload/sketch.html) with 10 states, [`communication/post-editor`](patterns/communication/post-editor/sketch.html) with 12 states, and [`data/page-drop`](patterns/data/page-drop/sketch.html) with 13 states. The post editor has the variation `wysiwyg` in [`sketch-wysiwyg.html`](patterns/communication/post-editor/sketch-wysiwyg.html), with 9 states: the text shows its format as the person types, with no toolbar. Its record gives the editor dependency that it needs. The owner accepted the patterns in 7 review rounds.
- 2 prototypes that use the file upload patterns: [`prototypes/profile/profile-page`](prototypes/profile/profile-page/prototype.md), where a member edits the header image, the photo and the fields of their profile, with 18 states, and [`prototypes/data/csv-import`](prototypes/data/csv-import/prototype.md), where a person imports contacts from a file, matches the columns and fixes the rows with errors, with 11 states. Each has one side, `member.html` and `importer.html`, with its record.
- 2 communication prototypes: [`prototypes/communication/channels`](prototypes/communication/channels/prototype.md), a team chat with channels and reply threads, with 27 states, and [`prototypes/communication/discussions`](prototypes/communication/discussions/prototype.md), a discussion board with a list, a discussion page and replies, with 19 states.
- 2 patterns from the old channel thread panel: [`layouts/split-panel`](patterns/layouts/split-panel/sketch.html), a page with a side panel that opens, resizes and closes, and [`communication/thread-panel`](patterns/communication/thread-panel/sketch.html), the reply thread inside that panel.

### Changed

- The pattern [`communication/reply-tree`](patterns/communication/reply-tree/sketch.html) follows the discussions prototype: one level of replies, reaction chips and a More menu, with no votes.

### Removed

- 13 patterns that the 2 communication prototypes now cover: `communication/forum`, `communication/thread-card`, `communication/comment-row`, `communication/reply-list`, `communication/comment-thread`, `communication/comment-sort`, `communication/sticky-thread-head`, `communication/thread-closed-note`, `communication/accepted-answer`, `communication/answer-excerpt`, `communication/answered-mark`, `communication/channel-thread-panel` and `navigation/channel-threads`. The name map points each old name to its new place.

## 0.28.0 — 2026-12-04

### Added

- 4 patterns cover notifications and a loading state: [`notifications/notification-panel`](patterns/notifications/notification-panel/sketch.html), [`notifications/inbox`](patterns/notifications/inbox/sketch.html), [`notices/toast`](patterns/notices/toast/sketch.html) and [`data/loading-state`](patterns/data/loading-state/sketch.html).
- The first prototype, [`prototypes/communication/support-chat`](prototypes/communication/support-chat/prototype.md): the 2 sides of one support chat. [`agent.html`](prototypes/communication/support-chat/agent.html) has 24 states, and [`customer.html`](prototypes/communication/support-chat/customer.html) has 44 states. Each side has its record, `agent.md` and `customer.md`, and `prototype.md` names both sides and their states. The owner accepted the agent side at version 7 and the customer side at version 5.

### Changed

- The library has 3 root folders, each with `{category}/` folders: `patterns/`, `templates/` and `prototypes/`. A pattern is a part of a page, a template is one whole page, and a prototype is one whole recorded run. Each root has its index: [`docs/library.md`](docs/library.md), [`docs/templates.md`](docs/templates.md) and [`docs/prototypes.md`](docs/prototypes.md).
- The folder `library/` is now `patterns/`. Each pattern keeps its category folder and its name. The path of each moved record is in the group `paths` of `scripts/name_map.json`.
- Each template is now a folder, `templates/{category}/{name}/sketch.html`, in place of the file `templates/{category}/{name}.html`. The template categories, the names and the pictures of `docs/templates.md` do not change. The kit links of each template go up one more level.
- The review of the 156 patterns and the 36 templates moved no record from one root to another. Each pattern is a part of a page or a part with its states, and each template is one whole page. The two sign-up records `account/email-code-signup` and `account/live-preview-signup`, and `communication/forum`, draw a run of many screens, but each has transitions and a record of its states, so they stay patterns.
- `scripts/check_library.py` checks the 3 roots. It fails on a template that is not a folder with one `sketch.html`, and on a prototype that does not match its record. The check ignores the SVG namespace address that the inline kit of a page holds, and a count such as 0/0. The pull request gate runs it with `--root head/patterns`.
- The tests read the 3 roots. A new test fails when a record of any root is missing from its index. The gallery `assets/sketch-pages.html` shows the templates, the prototypes and the patterns.

- The pattern [`agents/new-agent`](patterns/agents/new-agent/sketch.html) and its 2 variations work on each screen size. Below 600 px, the form is a sheet at the bottom of the screen. From 600 px, the form is a dialog in the centre, with no grab handle. Each file is one flow: the New agent button opens the form, the choices change the preview, a name in use shows an error line, and the new agent shows above the list. Until now, each file drew a phone column at each width. The pattern moved from the category `communication` to the new category `agents`, as the owner asked.
- The pattern `communication/chat-list` has the new name [`communication/messenger`](patterns/communication/messenger/sketch.html), and one file holds the full flow of a messenger for each screen size: the list, a chat, a sent message, an answer and the way back. On a phone, the list or the chat fills the screen. From 600 px, the chat opens beside the list. The 3 variations are gone. The tab bar is removed, the filter in place is the search of the flow, and the rail of avatars is a state of the flow.
- The pattern `communication/doom-scrolling-feed` is removed, and it has no new name. The owner chose the pattern [`communication/forum`](patterns/communication/forum/sketch.html) for the posts of a product. The old name maps to `communication/forum`.
- The pattern `communication/forum-list` and its variation `rows` are now the one pattern [`communication/forum`](patterns/communication/forum/sketch.html). One file holds the full flow: the list with its sort, its tags and its search, the form of a new post, and the page of a post with reactions and comments. A new post, a comment and a reaction stay when the member goes on, and so does an unsent comment of each post until the member sends it. The Pinned badge has a pin and a word, and each field of the form stays inside the frame of the form.
- The 3 patterns `communication/assistant-page`, `communication/assistant-dock` and `communication/assistant-history` are now the one pattern [`communication/assistant`](patterns/communication/assistant/sketch.html). One file holds the full flow: the page, the past conversations and the small window show the same conversation. A question adds the message of the person with the kit motion `layout`. Then the steps of the work show, and the answer comes in word by word. The mark of the step that runs is still, because the owner removed its loop, and each step settles with the kit motion `layout`. The error state names the step that failed and has the buttons "Try again" and "Change the question". Each old name maps to the new name in `scripts/name_map.json`.
- The pattern [`layouts/focus-page`](patterns/layouts/focus-page/sketch.html) has a layout for each screen size. Below 600 px the body takes the width of the screen, and the filled button takes the free width of the foot. From 1000 px the side part of the body, such as its list of steps, stands at the left of the column. The variation `no-foot` draws the body as a short block with its own send button. Below 900 px, the variation `split-preview` shows one half, and a switch in the top line chooses Form or Preview.
- In the pattern [`data/date-range-picker`](patterns/data/date-range-picker/sketch.html), the first click sets the start and the second click sets the end. The field of the end that the next click sets has a fill, and the To field is empty until the second click. The new variation `days` has the days of 2 months, and each popover has the new state `start-set`. The line below the strip of days gives only the count, because the chip names the range. A drag on an end of the range of the strip moves that end.
- The pattern [`communication/voice-message`](patterns/communication/voice-message/sketch.html) has no rewind button. A playing player has Pause and the speed switch. The browser test checks the speed switch in each variation file.
- The pattern `analytics/cashflow-chart` has the new name [`analytics/time-chart`](patterns/analytics/time-chart/sketch.html), a chart over time. Its record has a table of the parts that a product can change, and the cash flow report is its sample. The state `money-in-only` has the new name `one-series`. The template `chart/line-over-time` is removed. It is now the variation `level-line` of this pattern, in [`sketch-level-line.html`](patterns/analytics/time-chart/sketch-level-line.html), with a tooltip for each month. `scripts/name_map.json` maps the 2 old names.
- The pattern [`data/catalog`](patterns/data/catalog/sketch.html) has no layout `base`, the layout of the source with one button for the name of the view. The layout `view-tabs` is its first layout.
- The pattern [`data/empty-state`](patterns/data/empty-state/sketch.html) has no variation `create-row`.
- The variation `with-sets` of [`data/catalog`](patterns/data/catalog/sketch.html) is removed, with its file, its test and its mentions in the pattern record and the library list. The other variations of the catalog stay. The old name `data/catalog-with-sets` still maps to `data/catalog`.
- The pattern `settings/connected-apps` is removed, with its folder, its test and its row in the library list. The patterns that named it as related now name [`settings/integrations`](patterns/settings/integrations/sketch.html) or drop the line. The old name `account/connected-apps` maps to `settings/integrations`.
- The pattern [`communication/assistant`](patterns/communication/assistant/sketch.html) uses a wide screen. From 1000 px the past conversations stay in the popover of the history button, and the column of the conversation is up to 840 px wide and centred. The owner chose this layout in place of a side list. Below 1000 px, the page does not change.
- The banner of [`onboarding/feature-banner`](patterns/onboarding/feature-banner/sketch.html) closes with a new motion: its content fades in 100 ms, then the box closes up in 300 ms and the page follows its edge.
- In the pattern [`marketing/feature-preview`](patterns/marketing/feature-preview/sketch.html), the play buttons of the variations [`steps-carousel`](patterns/marketing/feature-preview/sketch-steps-carousel.html) and [`wide-slides`](patterns/marketing/feature-preview/sketch-wide-slides.html) now play: the tour goes through its steps, and a slide shows a line of time.
- The pattern [`data/filterable-list`](patterns/data/filterable-list/sketch.html) has the new states `filtered` and `no-match`, a line with the count of the rows and a "Clear filters" button. Its record has the new section "The need and the case".
- The variation [`sheet-many`](patterns/pickers/record-picker/sketch-sheet-many.html) of `pickers/record-picker` is a sheet on a phone and a dialog in the middle of the window from 600 px.
- The menu of the variation [`workspace`](patterns/navigation/account-menu/sketch-workspace.html) of `navigation/account-menu` is a framed layer that opens below its head. Below 600 px the head is a bar above the page.
- The 3 layouts of [`settings/notification-settings`](patterns/settings/notification-settings/sketch.html) show one panel at a time in the frame of `settings/settings`: its list of sections stands at the left from 900 px, and the page of a channel takes the place of the list.
- The sheet of [`navigation/bottom-sheet`](patterns/navigation/bottom-sheet/sketch.html) holds the menu of an account. From 600 px the menu opens beside the foot of a narrow side rail.
- The sketches of `notifications/inbox`, `notifications/notification-panel` and `notices/toast` keep one list of records for all their states. Each view, filter, count and empty list is drawn from that list, and an action changes only the records. A row that moves between views, a notification that the person archives or dismisses, and a toast that the person closes stay moved in each state.
- The pattern library has 160 patterns in 15 categories (was 160), and the template library has 36 templates in 18 categories (was 37), after the merges, removals and additions of this entry.
- In the pattern [`settings/notification-settings`](patterns/settings/notification-settings/sketch.html), the list has the 2 new groups "Do not disturb" and "Hours". The group for do not disturb is one switch with an end time, and a paused channel shows "Paused until" and that time. The group for the hours is one card with a switch, a row for each day of the week, a menu of times in steps of 30 minutes, and a copy button that gives the times of one day to other days. The page of a channel has no hours group.

## 0.27.0 — 2026-12-03

### Added

- The kit has seven named motions, one per job: `open`, `close`, `dismiss`, `move-in`, `move-out`, `layout` and `push`. Each one is a CSS class `sketch-motion-<name>` and a call `sketch.motion(element, name)`, with `--sketch-motion-<name>-duration` and `--sketch-motion-<name>-easing` variables in `assets/sketch.css`. With reduced motion, each motion ends at once.

- The pattern [`analytics/day-grid-scroller`](patterns/analytics/day-grid-scroller/sketch.html) covers a day grid that scrolls sideways and opens at the newest end, with its own scrollbar that always shows, sticky weekday labels, a wheel that scrolls the grid sideways until an end, and a hint with the date and the count of a day that shows on hover and on keyboard focus. A click on a day does nothing.
- A browser test in headless Chromium checks the day grid scroller, and the library check in CI runs it. The `focused` state takes its focus only after the kit hides the other states, so the first Tab in another state goes to the grid.
- The pattern [`data/bulk-action-bar`](patterns/data/bulk-action-bar/sketch.html) covers a bar for the selected rows of a list, with one picker for each field, Duplicate, Archive, Delete and More.
- The pattern [`data/table-pager`](patterns/data/table-pager/sketch.html) covers a pager under a table, with the total, and First page, Previous page, Next page and Last page. A page change scrolls to the top of the table only when that top is above the view.
- 7 small patterns have a record, a sketch and transitions: [`navigation/side-list`](patterns/navigation/side-list/sketch.html), [`navigation/top-bar`](patterns/navigation/top-bar/sketch.html), [`layouts/focus-page`](patterns/layouts/focus-page/sketch.html), [`data/edit-dialog`](patterns/data/edit-dialog/sketch.html), [`data/form-add-rows`](patterns/data/form-add-rows/sketch.html), [`data/date-range-picker`](patterns/data/date-range-picker/sketch.html) and [`analytics/usage-meter`](patterns/analytics/usage-meter/sketch.html).
- 28 patterns with several variations split each variation into its own sketch file. The base states stay in `sketch.html`, and each other variation becomes `sketch-<variation>.html`, including the `grouped` form of `data/filterable-list` and the four chrome forms of `data/catalog`. Each file opens alone and holds only its own states, styles and scripts. The `## Variations` section of each `pattern.md` names the file of each variation, and the library check plus the variation tests keep the split in step.

### Changed

- In the pattern [`navigation/swipe-back`](patterns/navigation/swipe-back/sketch.html), the visible screens update when the window crosses the 736 px breakpoint, in each direction, and a browser test checks the resize.
- The library check reads the variations that are top-level bullets and the variations that are `###` subsections. It requires the file that each `File:` line names, even when that file has no states, and it flags a `sketch-*.html` file in a pattern with no variations.
- The library check requires a `File:` line for every recorded variation. A variation with no `File:` line fails the check, and a negative test covers the case.
- In the pattern [`navigation/site-mega-menu`](patterns/navigation/site-mega-menu/sketch-drilldown.html), the phone menu keeps its Menu, Product, Back, Close and Escape controls, and a browser test checks them.
- In the pattern [`data/filterable-list`](patterns/data/filterable-list/sketch.html), the `grouped` file keeps only its own variation. The flat states `list` and `row-hover` are gone. Back to Tasks returns to the grouped list. The Group menu offers only Kind and Area. A browser test checks the way back, and a new check finds no rendered link from a variation file to a state of another variation.
- The pattern library is restructured into 14 categories by job: 160 patterns (was 86 in 9 categories). Each old name maps to its new name in `scripts/name_map.json`. The template library has 37 templates in 18 categories (was 48 in 23), and each template now has a `Patterns` line.
- The pattern [`layouts/app-frame`](patterns/layouts/app-frame/sketch.html) has the 3 variations `side-list`, `top-bar` and `side-list-and-top-bar`, and the 3 optional slots `panel`, `foot` and `tabs`. It draws each slot as a plain box with the name of its pattern.
- The patterns [`communication/assistant-dock`](patterns/communication/assistant-dock/sketch.html) and [`communication/assistant-page`](patterns/communication/assistant-page/sketch.html) own the states from a click on an example question to the answer. The dock owns `prompt-clicked` and `answered`; the page owns `asking`, `answering` and `answer-action`, and its `empty` state draws the real questions. `Opens` lines and transition lines link the window, the page and [`communication/assistant-history`](patterns/communication/assistant-history/sketch.html).
- In the pattern [`data/table-cell-edit`](patterns/data/table-cell-edit/sketch.html), a suggested category shows as a dashed chip with a button to accept it and a button to change it.
- In the pattern [`settings/audit-log`](patterns/settings/audit-log/sketch.html), a click on the strip of days chooses one day at once, and a press and a drag choose a range of days. Shift with a click or with an arrow key also sets a range. The pattern [`data/date-range-picker`](patterns/data/date-range-picker/sketch.html) has the same model for its months and its days, square month blocks, and no line of help.
- The sketch of the pager under a table draws 5 rows of a page of 100 records, with no bar above the table.
- The pattern `profile/portfolio-profile` is removed. The owner did not want the pattern.
- 12 sketches draw their pattern with no top bar and no side list, because [`layouts/app-frame`](patterns/layouts/app-frame/sketch.html) draws the frame around a page.
- The pattern [`data/empty-state`](patterns/data/empty-state/sketch.html) uses the tabs of the kit.
- The pattern [`communication/message-box`](patterns/communication/message-box/sketch.html) shows attachments as small tiles above the text: a square image thumbnail, and a file tile with a file icon and a shortened name, such as "...13508.pdf". Each tile has a round remove button at its top-right corner. The new states `mixed-attached` and `long-name` show an image with a file, and a long file name.
- In the pattern [`communication/message-box`](patterns/communication/message-box/sketch.html), Enter adds a line and never sends. Cmd+Enter on a Mac and Ctrl+Enter on Windows and Linux send. The Send title names the shortcut.
- In the pattern [`communication/message-box`](patterns/communication/message-box/sketch.html), the image tile shows a real photo, cropped to the square, in place of the image icon. The photo has the CC0 license and is embedded in the sketch. This is the one place where a sketch shows a photo.

## 0.26.0 — 2026-11-29

### Added

- The pattern [`communication/message-box`](patterns/communication/message-box/sketch.html) covers messages, replies, attachments, long pastes, optional dictation, and send states.
- The message box and conversation pane records link to each other.

## 0.25.0 — 2026-11-27

### Changed

- The kit part `sketch-facts`: a `dt` beside a control, such as a `sketch-switch`, a button, an input or a select, is centred on that control, and a `sketch-facts-share` wrapper gives several `sketch-facts` groups one shared label column.

### Added

- The pattern `analytics/dashboard-grid`: Dashboard grid. A dashboard home where each person chooses which cards to see, their order and their size, and the same layout must hold from a phone to a wide screen.
- The pattern `analytics/breakdown-table`: Breakdown table with shares. A report that splits the money in and the money out of a range into their largest parts, with each part's share of the total.
- The pattern `analytics/written-insights`: Written insights. Any page with data where a program writes its few most useful facts in plain sentences, next to a chart, a table or a list, for a reader who does not read the data.
- The pattern `analytics/flow-chart`: Flow chart. A report that shows where the money of a period came from and where it went, in one picture.
- The pattern `analytics/cashflow-chart`: Cash flow chart. A report that shows whether each month or quarter earned or burned money, and how the money in and the money out moved.
- The pattern `analytics/report-controls`: Filter bar with range and direction. The top of a report page, where a person sets what the whole report shows: a saved view, filters, a date range and the direction of the money.
- The pattern `analytics/range-brush`: Range brush under a chart. Any chart over time where a person sets the shown range by a drag, and needs to see where that range sits in the whole time.
- The pattern `analytics/summary-card`: Summary card. A small card on an overview page that answers one question about one part of the product, such as "how much of the limit is used" or "how many bills are late", and links to the full page.
- The pattern `analytics/account-list`: Account list card. A card on an overview page that compares the money in a few accounts, pots or wallets, and opens one of them.
- The pattern `navigation/action-row`: Action row with a More menu. The top of an overview page, where a person starts the most common jobs of the product without a menu.
- The pattern `analytics/balance-card`: Balance card. A person opens a money product to see how much money the business has now, and how the total moved over a period that they choose.

## 0.24.0 — 2026-11-24

### Added

- The pattern `communication/channel-thread-panel`. A message of a channel shows a card of its thread. The thread opens in a panel at the right of the channel, and the channel keeps its place. Below 1000 px the thread takes the place of the channel, and on a phone a drag from the left edge goes back.
- The kit part `sketch-split-handle`: a handle on the line between 2 columns of a `sketch-split`. A drag, the arrow keys, Home and End change the width of a column, and a double click gives the start width. Each column keeps its `--pane-min`, and the browser keeps the width for the next visit. `references/sketch-prototypes.md` shows an example.
- The kit part `sketch-slide-in`: a panel that slides in from the right edge in 300 ms each time it shows. With reduced motion, it shows at once.

### Changed

- The kit draws the `bell` icon with a body that gets wide at its foot and a round clapper under it. Before, the clapper was a flat line under a dome, and the icon did not look like a bell. The `bell-off` and `bell-ring` icons of 7 patterns use the same body.

## 0.23.0 — 2026-11-24

### Added

- The pattern `settings/add-ons`. A start page with sections of add-ons in two columns, a search with a short list, a kind switch, a filter menu, a results page, a full list and the page of one item. A dialog for an item with settings.

## 0.22.0 — 2026-11-24

### Changed

- `settings/connected-apps` and `account/oauth-consent`: each row shows Disconnect as a direct button. A row menu is used only when a row has more than one action. The `menu` state of `settings/connected-apps` is gone.

## 0.21.0 — 2026-11-24

### Added

- The pattern `settings/settings`. The settings page fills the window in place of the work, with a column of sections at the left and one open section at the right, a search, and an account with sign out. The theme choice and the notification choices are dashed boxes that name the patterns that draw them.

### Removed

- The pattern `settings/phone-settings-page`. The owner did not like it (#30).
- The pattern `settings/settings-window`. `settings/settings-modal` covers the same part, and the patterns that named the settings window now name the settings modal.

### Changed

- The kit draws a `select` or a `button` with the class `sketch-input` at most 320px wide. Before, a dropdown filled the full line, such as the role dropdown of `settings/members-list`. A text field still fills the line.
- The kit puts an icon in a line of words on the middle of the words. Before, the icon sat too high, such as the check before "Included".

## 0.20.0 — 2026-11-23

### Added

- The pattern `settings/phone-settings-page`. A signed-in person opens Settings from their account on a phone and goes back with Back. Each row with a chevron opens its own section, each choice applies at once, and a sign-out asks once more. The sketch has an optional labelled form and a wide layout from 700 px.

### Fixed

- `README.md` and `docs/library.md` say 70 patterns. Pull requests #22 and #27 each raised the count from 68 to 69, so the count was one too low.

## 0.19.0 — 2026-11-23

### Added

- The pattern `data/document-match`. A person matches a bank transaction with an invoice, then checks each value that the product read from the invoice against the document. The document zooms to the value of each step and marks it. A value that differs from the document shows both values, with one button to use the document value. A summary and an edit screen come before the confirmation. On a phone, a bar at the foot opens the document in a drawer, and a down arrow closes it.

### Fixed

- `README.md` and `docs/library.md` say 69 patterns. Two pattern pull requests each raised the count from 67 to 68, so the count was one too low.

## 0.18.0 — 2026-11-22

### Added

- The pattern `settings/members-list`. A person who manages a shared account sees each member with a role and the last activity. The person invites a member by email or by link, decides on a request to join, edits a member, and signs a member out of one device or of all devices. Remove needs a check box. The sketch uses 3 general roles: Admin, Member and Viewer.
- 2 fills in the sketch kit. `.sketch-ground` sets one side of a split area apart. `.sketch-accent` makes the block that needs a decision stand out without a frame.
- `docs/library.md` lists each library pattern with its "Best for" line. A test fails when this list or the counts in `README.md` do not match `library/`.

## 0.17.0 — 2026-11-21

### Added

- The pattern `settings/theme-switch-preview-cards`. A reader chooses how the product looks on a page of its own, and sees a small picture of each choice first. The choice applies at once, with no Save button.
- The pattern `settings/connected-apps`. A reader sees each outside app that uses their account, with its access, the connect date and the last use. The reader disconnects one app after a confirmation. The pattern fits a phone and a desktop.

## 0.16.0 — 2026-11-21

### Added

- A Chart category for report pages. Before, the kit had only the small bars and trends of the dashboard page, with no projection and no rule for when to use them. Now there are 5 chart templates: monthly bars, a line over time, bars against a plan, a trend in each table row, and key numbers with a small trend.
- Each chart shows the current month to date and the projected months. So a reader does not take an incomplete month for a fall.
- No chart scrolls inside itself, on a phone or on a desktop. A scroll bar inside a chart hides periods and is hard to use.
- Each chart has a rule page that says when to use it and when not to, so that a designer picks the right chart.
- The charts follow real product charts that the owner chose. A dated study gives a source for each chart practice.
- Each chart gives all its values to screen readers.

## 0.15.0 — 2026-11-21

### Added

- Added the reusable pattern library and its pull request gate. The gate fails on a Source note or a web address in a library file. A name check runs in a private flow before a pattern reaches this repository.

### Changed

- Each sketch loads the kit from `assets/sketch.css` and `assets/sketch.js` instead of an inline copy.
- The kit draws the extra pattern icons. A pattern sets `window.sketchGlyphs` with the paths instead of drawing them itself.

## 0.14.0 — 2026-11-20

### Changed

- Replaced the README example with four sketches at four widths, made by `docs/render.py`.
- Added `docs/templates.md` with a picture, name and "Best for" line for each of the 43 templates.

## 0.13.0 — 2026-11-18

### Added

- First public version: the sketch kit, the template gallery, the 43 page templates and the drawing rules.
