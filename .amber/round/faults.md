# Template settings/per-section-save: faults and changes

The present template is `templates/settings/per-section-save/sketch.html`. The redraw is `per-section-save.html` in this folder. Each measure comes from the present template at 1280 × 800 px, unless the line gives another size.

## Faults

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

## Kept parts, states and labels

The redraw keeps each of these:

- The bar with "Harbor" and the title "Settings".
- The 4 groups: Account, Preferences, Privacy and Danger zone.
- The 12 rows, each with its name, its help line and its value.
- The words of each link: "Edit", "Edit emails", "Request change" and "Change".
- The "Delete account" button with its trash icon.
- The one state of the page.

## Proposed removals

I propose to remove no part, no state and no label of the page.

I propose to remove one promise from the "Best for" line: "or the failed save with a retry". The kit toast has no "Retry" button, and a template has no recorded states. The pattern `settings/per-section-save-settings` holds the state `failed`.

## Added parts

- The logo picture and the chevrons (faults 5 and 6).
- 12 small windows, one for each row. Each window uses only kit parts.
- The toast for each save. The rows Display name, Theme and Workspace URL also show the new value.

## Decisions

- One drawing, not 2 or 3 variants. The brief names one file, and the accepted drawing of `settings/account-profile` is the reference for the layout.
- The link stands under its value, as the pattern shows it and as the owner chose for the Logo row.
- The toast words end with "(sample)", as the drawing rules and each other template do. The pattern has the same words with no "(sample)".
- The page has no tone behind the cards. Issue 301 says that the tone breaks the rule "Leave surfaces unfilled".
- The card is 720 px wide, as the settings records of the library. The card of `settings/account-profile` is 640 px wide, in a window with a list of sections.

## Differences from the pattern

The windows of the template are smaller than the windows of the pattern. The pattern keeps the full form of each window.

- Theme: the window has "Cancel" and "Update". In the pattern, a pick applies at once and the toast shows in the window.
- Logo: a click on the drop zone stands for a chosen image. The pattern has the crop step, the progress ring and "Remove".
- Emails: the window has the list and one field for a new email. The pattern has a menu for each address.
- Legal name and Date of birth: the rows keep their help line. The pattern has an info hint in its place.
- The main buttons of 3 windows have one word: "Send", "Add" and "Delete". The pattern has "Send request", "Add email" and "Delete account".

## Findings of the slop scan that stay

- The scan flags the labels "Edit emails", "Request change" and "Delete account", because each has 2 words. They are labels of the present template, so the redraw keeps them.
- The help line "Support changes this value." stands under 2 rows. Each row needs it, because it says why the link is "Request change".
- The scan flags the blur behind a kit window. The blur is a kit rule, and the redraw does not change the kit.
