# Template settings/per-section-save: faults and changes

## Round 2: another layout for the phone

The owner saw the first redraw and chose "Change the redraw" with this note: "Use another pattern for mobile version doesn't look good on mobile". This round changes the layout below 600 px only. The first redraw is in `first-redraw/`. "Before" in `before.png` is the first redraw.

### Pattern for the phone

The phone layout is a grouped settings list with an editor sheet. Each row is one tap target. It shows the name at the left, the short value at the right and a chevron at the end. A tap opens the editor as a sheet from the bottom edge.

I read the phone records of `patterns/` and their `Platforms:` lines first.

| Record | Platforms | Use in this round |
| --- | --- | --- |
| `settings/fact-rows` | all | The row with a chevron that opens its editor. Used for the rows. |
| `navigation/bottom-sheet` | all | The sheet with a grab handle, a blurred screen behind it, a close by a press outside, by Escape or by a drag down. Used for the editors. |
| `navigation/large-title-bar` | mobile app | Not used. The page holds one title and is 1100 px tall, so a title that shrinks on scroll adds nothing. |
| `navigation/swipe-back` | mobile app | Not used. It needs one screen for each of the 12 rows, so a change takes more taps and the person loses the list. |
| `data/row-swipe-actions` | mobile app | Not used. Each row has one action, and a swipe hides it. |
| `settings/settings` | desktop app | Not used. It is a desktop window with a side list. |

Reason: the stacked rows gave 4 lines for each row, so the page was 2294 px tall and the 11 links were small. The list shows the 12 rows in 1100 px. The whole row is the tap target, so no small link remains. The sheet keeps the person on the list, and the editors stay the same 12 windows as on the laptop.

### Measures

Each measure comes from the served page, in Chromium headless, at the size in the table.

| Measure | First redraw | This round |
| --- | --- | --- |
| Page height at 390 × 844 | 2294 px | 1100 px |
| Page height at 360 × 800 | 2313 px | 1119 px |
| Link tap target at 390 × 844 | 44 px high, 42 px to 125 px wide | 55 px to 58 px high, 358 px wide (the whole row) |
| Link tap target at 360 × 800 | 44 px high | 55 px to 77 px high, 328 px wide. The row of "Date of birth" is 77 px high, because its help line breaks into 2 lines. |

Each row is at least 44 px high.

### Where each text goes on the phone

The 12 groups, rows and values stay reachable. The editor of each row is the same window as on the laptop. Below 600 px, it is a sheet.

| Text on the laptop | On the phone |
| --- | --- |
| Help line of Display name: "Other people see this name." | Moves into the editor, under its title. The words are "Other people see this.", because the title already names the name. |
| Help line of Address: "We send printed letters to this address." | Moves into the editor, under its title. |
| Help line of Emails: "Log in with any verified address." | Moves into the editor, under its title. |
| Help line of Password: "Changed 3 months ago." | Moves into the editor, under its title. |
| Help line of Workspace URL: "The address of your team's workspace." | Moves into the editor, under its title. |
| Help line of Logo: "Shows next to the workspace name." | Moves into the editor, under its title. |
| Help line of Notifications: "What we send you, and how often." | Moves into the editor, under its title. |
| Help line of Data use: "How we use data about your visits." | Moves into the editor, under its title. |
| Help line of Theme: "The colour theme of the product." | Removed on the phone. The title "Theme" says the same, and the slop scan flags the repeat. The editor shows the 3 choices. |
| Help line of Delete account: "Delete the account of sam@example.com for good." | Removed from the row. The editor has the same fact: "This deletes the account of sam@example.com for good. You cannot undo it." |
| Help lines of Legal name and Date of birth: "Support changes this value." | Stay in the row. They say why the value is a request and not a direct change. |
| Address lines: "12 Quay Road", "Northport NP4 2AB", "United Kingdom" | The row shows "12 Quay Road, Northport NP4 2AB". "United Kingdom" moves into the editor, in the field Country. |
| Emails: "sam@example.com", "sam.work@example.com" | The row shows "sam@example.com and 1 more". The editor lists both. |
| Notifications: "Email for comments and security alerts", "A summary email every week", "Desktop alerts on" | The row shows "Email, weekly summary, desktop". The editor shows each choice. |
| Link words "Edit", "Edit emails", "Request change" and "Change" | The words are not drawn. A chevron at the end of the row takes their place. Each button keeps its words as the accessible name, with the name of the row after them, such as "Request change Legal name". |
| Button "Delete account" with its trash icon | The row "Delete account" in the group "Danger zone", with a chevron. The trash icon is not drawn. The sheet asks "Delete this account?", and the filled button "Delete" stands in the sheet. |

How "Request change", "Change" and "Delete account" keep a clear meaning:

- "Request change": the row keeps the help line "Support changes this value.". The sheet has the title "Request a change to your legal name" or "Request a change to your date of birth", and its main button is "Send".
- "Change": the sheet has the title "Change password", with the fields for the present and the new password.
- "Delete account": the row has the same name as the laptop button, and it stands in the group "Danger zone". The sheet asks "Delete this account?". The row is not a filled shape, as in fault 10 of round 1.

### Changes

- Below 600 px, a row is a grid with the name at the left and the value at the right. A long value (Address, Emails, Notifications, Data use) goes on a second line under the name and shortens with an ellipsis.
- The link of a row is stretched over the whole row. It is the tap target. Its words are not drawn, and the chevron stays.
- The logo is 40 px and stands at the right.
- A dialog is a sheet below 600 px: it sits at the bottom edge, as wide as the screen, with round top corners, a grab handle and the kit blur behind it. A drag down on the handle of more than one third of the sheet closes it. Escape, a press outside and "Cancel" also close it.
- The added help lines and the grab handle carry `sketch-phone-only`. The laptop layout at 1280 × 800 is pixel for pixel the same as in round 1, in light and dark. I compared the two pictures.
- From 600 px, the layout and the dialogs are the same as in round 1. This includes 820 × 1180 and a phone in landscape at 844 × 390.

### Differences from the kit

- The kit rule says that a dialog has one look at each width: a centred window. Below 600 px, the dialogs of this page are sheets. The sheet keeps the padding of 24 px, the title of 20 px and the foot of the kit dialog. It has its own border and outline. The pattern `navigation/bottom-sheet` draws this form. If the owner does not want this difference, the phone layout can use the centred dialog again.
- The sheet has no second height and no "Close" button. The foot has "Cancel".

### Checks

- The click test (`click-test.txt`) finds 0 faults at each of the 10 sizes. It makes no request to a network address. The string `http://www.w3.org/2000/svg` in the file is the name space of the icons.
- The size check (`check-sizes.txt`) finds no overflow and no clipped element at the 10 sizes. At widths below 600 px it lists 37 overlaps. Each one is the stretched tap target over the text of its own row, as planned.
- The slop scan finds the same findings as in round 1: the labels "Edit emails", "Request change" and "Delete account", the drop zone, and the blur behind a sheet. It finds nothing new.
- I checked the pictures in `sizes/` at 360 × 800, 390 × 844, 844 × 390 and 820 × 1180, in light and dark. The sheets of Address, Notifications and Legal name are there too, at 360 × 800 and 390 × 844. The pictures of a focused row and a pressed row are in `states/`.
- A phone at 360 × 800 shows the help line of "Date of birth" on 2 lines. I keep it, because a shorter text would lose the reason for the request.

Not done: the sheet has no keyboard way to change its height, because it has one height. Swipe and drag cannot be checked on a real phone here. I tested the drag with a mouse.

## Round 1: faults and changes of the first redraw

The present template is `templates/settings/per-section-save/sketch.html`. The redraw is `per-section-save.html` in this folder. Each measure comes from the present template at 1280 × 800 px, unless the line gives another size.

### Faults

| No. | Fault of the present template | Change that removes it |
| --- | --- | --- |
| 1 | Each value stands at the right edge of a column of 880 px. The space from a name to its value is 472 px to 738 px. | Each group is a card of 720 px with 2 equal columns. The value starts 24 px after the column of its name. |
| 2 | The values are right-aligned, so their left edge is different in each row. | Each value and each link starts on one left edge. |
| 3 | The link "Edit" is a box of 44 px with its text in the centre. Its text ends about 10 px before the right edge of the values. The longer links end on that edge. | Each link starts on the left edge of its value. |
| 4 | No line separates the rows, and no frame holds a group. The rows are 56 px to 119 px high. | One drawn outline holds each group. A thin line separates the rows. Each row has the same padding of 14 px. |
| 5 | The Logo row shows no value. It shows only "Edit". | The row shows the logo as a round picture of 72 px with the name "Current logo", as the pattern says. |
| 6 | No link shows that it opens something. | A chevron stands after the words of each link, as the drawing rules say for a row that opens something. |
| 7 | The 11 links are `<a href="#">`, and the button has no action. A click changes nothing. The page has no `data-state`, so the click test finds no state. | Each link and the button opens a small kit window. The page is the one state `page`. |
| 8 | The "Best for" line promises a toast and a failed save with a retry. The page shows neither. | "Update" closes the window, and the kit toast names the change. The page keeps 96 px of room under its last row for the toast. The new "Best for" line names only what the page shows. |
| 9 | At 390 px, the name and the value stay side by side. The help line of "Delete account" breaks into 3 lines. The Notifications row alone puts its value under its name. | Below 600 px, each row is one column: the name, the help line, the value, then the link. |
| 10 | The "Delete account" button is the one filled shape of the page. So the most dangerous action is the most visible one. | The button is an outlined button. The filled button is in the window that asks "Delete this account?". |
| 11 | The title is 30 px and a group heading is 18 px. The accepted drawing of `settings/account-profile` has 24 px and 16 px. | The title is 24 px and a group heading is 16 px. |
| 12 | The password dots are text of 14 px and are hard to see. They have no name for a screen reader. | The dots are 18 px and have the name "Hidden password". |
| 13 | The markup has 52 `style` attributes that repeat the same rules. | The markup has 17 local class rules and no `style` attribute. Each group is a `dl` with the name in a `dt` and the value in a `dd`. |

### Kept parts, states and labels

The redraw keeps each of these:

- The bar with "Harbor" and the title "Settings".
- The 4 groups: Account, Preferences, Privacy and Danger zone.
- The 12 rows, each with its name, its help line and its value.
- The words of each link: "Edit", "Edit emails", "Request change" and "Change".
- The "Delete account" button with its trash icon.
- The one state of the page.

### Proposed removals

I propose to remove no part, no state and no label of the page.

I propose to remove one promise from the "Best for" line: "or the failed save with a retry". The kit toast has no "Retry" button, and a template has no recorded states. The pattern `settings/per-section-save-settings` holds the state `failed`.

### Added parts

- The logo picture and the chevrons (faults 5 and 6).
- 12 small windows, one for each row. Each window uses only kit parts.
- The toast for each save. The rows Display name, Theme and Workspace URL also show the new value.

### Decisions

- One drawing, not 2 or 3 variants. The brief names one file, and the accepted drawing of `settings/account-profile` is the reference for the layout.
- The link stands under its value, as the pattern shows it and as the owner chose for the Logo row.
- The toast words end with "(sample)", as the drawing rules and each other template do. The pattern has the same words with no "(sample)".
- The page has no tone behind the cards. Issue 301 says that the tone breaks the rule "Leave surfaces unfilled".
- The card is 720 px wide, as the settings records of the library. The card of `settings/account-profile` is 640 px wide, in a window with a list of sections.

### Differences from the pattern

The windows of the template are smaller than the windows of the pattern. The pattern keeps the full form of each window.

- Theme: the window has "Cancel" and "Update". In the pattern, a pick applies at once and the toast shows in the window.
- Logo: a click on the drop zone stands for a chosen image. The pattern has the crop step, the progress ring and "Remove".
- Emails: the window has the list and one field for a new email. The pattern has a menu for each address.
- Legal name and Date of birth: the rows keep their help line. The pattern has an info hint in its place.
- The main buttons of 3 windows have one word: "Send", "Add" and "Delete". The pattern has "Send request", "Add email" and "Delete account".

### Findings of the slop scan that stay

- The scan flags the labels "Edit emails", "Request change" and "Delete account", because each has 2 words. They are labels of the present template, so the redraw keeps them.
- The help line "Support changes this value." stands under 2 rows. Each row needs it, because it says why the link is "Request change".
- The scan flags the blur behind a kit window. The blur is a kit rule, and the redraw does not change the kit.
