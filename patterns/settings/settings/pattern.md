# Settings

Captured: 2026-11-23, recorded by an agent from the public source code of the desktop app
Best for: a desktop work app with many groups of settings, where a person leaves the work for a time to find, change and check settings, then goes back to the work.
Platforms: desktop app
Row opens: no rows. The page holds settings, and it holds no records.
Layer: page
Patterns: settings/notification-settings; settings/theme-switch-preview-cards
Related: this record replaces the whole window.

## States

Each state that the capture does not show is drawn, and its line says so.

- `general`: the settings page fills the window, in place of the work page. A column at the left, 280 px wide, has a "Back to app" button at the top, a search field below it, and the list of sections in named groups. Each section is a row with an icon and a name. The row of the open section has a fill and bold words. A bar at the top of the right side has the name of the open section and a close button. Below the bar, the right side shows only the open section: its title, one line about it, and its settings in groups. The title of a group is above the group, outside its outline. Each setting is a row, with a line between 2 rows: its name and one line about it at the left, and its control at the right. The right side is at most 784 px wide, in the middle of the space. Opens on: the page load, or the General row. In a product, the settings button of the app and Cmd+, open this page. The work page of the app is not a part of this record, so "Back to app", the close button and Escape show a note in the sketch. The search field has the focus when the page opens.
- `general-more`: the "More options" row at the foot of a group is open in place, and it shows 2 more settings under it, with an indent. Its arrow turns from right to down. Opens on: the "More options" row. The source has such rows in many sections.
- `appearance`: the Appearance section. Its Theme group is a dashed box that names `settings/theme-switch-preview-cards`, because that record draws the theme choice. The Text group has the UI zoom and the font size. A change takes effect at once, with no save button. Opens on: the Appearance row. The source has a choice of 3 theme words here.
- `account`: the Account section, for a person who is signed in. A group shows the avatar, the name and the email of the person, a "Signed in" word, and a "Sign out" button at the right. A second group lists what the account includes. Opens on: the Account row.
- `sign-out-confirm`: a confirmation over the settings page asks "Sign out?", with the buttons Cancel and Sign out. Cancel has the focus. Opens on: the "Sign out" button.
- `signed-out`: the Account section for a person who is not signed in. The group says "Not signed in", with one line about what the account gives, and a "Sign in" button at the right. Opens on: the Sign out button of the confirmation.
- `search-results`: the left column shows the settings that have the words of the search field, in place of the groups of sections. Each result shows the name of the setting and its place, such as "Interface / Appearance". The first result has a fill, so Enter opens it. The arrow keys move the fill. The right side keeps the open section. Opens on: words in the search field that a setting has.
- `search-empty`: the left column shows one line, which says that no setting has the words. The right side shows a dashed box with the same words. Opens on: words in the search field that no setting has.
- `sections`: below 600 px, the left column fills the screen. Opens on: the "Sections" button in the bar of a section, on a phone. The source shows no such state, because its window is at least 600 px wide. From 600 px, this state shows the same page as `general`.

## Transitions

The capture has no recording, so each value is estimated. The page itself has no transition: it replaces the work page at once.

- The work page of the app to `general`, and back. Trigger: the settings button or Cmd+,, and "Back to app", the close button or Escape. Moves: one page replaces the other at once. 0 ms, none. estimated. The sketch has no work page, so it shows a note in place of the way back.
- One section to a different section, such as `general` to `appearance`. Trigger: click the row of the section. Moves: the fill of the section row changes, background-color 100 ms, cubic-bezier(0.35, 0, 0.5, 1). The right side changes at once. estimated.
- `general` to `general-more`, and back. Trigger: click the "More options" row. Moves: the arrow of the row turns 90 degrees, transform 100 ms, cubic-bezier(0.35, 0, 0.5, 1). The 2 settings show at once. estimated.
- `account` to `sign-out-confirm`. Trigger: click "Sign out". Moves: the confirmation goes from clear to solid and grows from 95% of its size to its full size, animation 120 ms, cubic-bezier(0.23, 1, 0.32, 1). The page below it goes pale, animation 120 ms, cubic-bezier(0.23, 1, 0.32, 1). estimated.
- `sign-out-confirm` to `account` or `signed-out`. Trigger: Cancel, Escape, or the Sign out button. Moves: the confirmation goes clear and goes to 95% of its size, animation 100 ms, cubic-bezier(0.4, 0, 1, 1). The pale layer goes clear, animation 100 ms, cubic-bezier(0.4, 0, 1, 1). estimated.
- A section to `search-results` or `search-empty`. Trigger: type in the search field. Moves: the left column changes at once. The fill of a result changes, background-color 100 ms, cubic-bezier(0.35, 0, 0.5, 1). estimated.
- `search-results` to the section of a result. Trigger: click the result or press Enter. Moves: the right side shows the section at once, and the search field keeps its words. estimated.
- `search-results` or `search-empty` to the section that was open. Trigger: clear the search field, or press Escape in it. Moves: the groups of sections show again at once. 0 ms, none. estimated.

## Hard cases

- Escape with words in the search field: the first Escape clears the words, and it does not close the settings. A second Escape closes the settings. Seen in the source.
- A change that is not saved: some settings have their own save step. When the person leaves the settings before that step, the source asks to keep or discard the change. The sketch has no such setting, because each of its changes takes effect at once.
- Many sections: the source lists about 40 sections in 8 groups, and a group for the projects of the person. The left column scrolls on its own, and the right side keeps its place. The left column shows no scroll bar, and the foot of the screen cuts the rows that go on below it. The sketch has 6 sections in 3 groups.
- Many settings in one section: the right side scrolls on its own, below the bar. The bar keeps its place, so the close button stays in view. Seen in the source. The source keeps the content in place with a stable gutter when the scroll bar comes and goes. The sketch shows no scroll bar on the right side, and the foot of the screen cuts the content that goes on below it.
- A narrow window, 600 to 999 px: the left column keeps its 280 px, and the right side gets narrow. In a few sections of the source, the title gets smaller and its line goes under the title, across the full width. The sketch does this in each section. The source window is at least 600 px wide.
- Below 600 px: the source has no such window. The sketch shows the open section in the full width. A "Sections" button in the bar opens the `sections` state, and a click on a section row opens that section. A control that is wider than a switch goes under the name of its setting. This is the designer's choice.
- Long name of a section or a setting: the name in the left column is cut with an ellipsis. On the right side, the name goes to a second line, and the control keeps its place.
- Keyboard: the Tab key goes from "Back to app" to the search field, then to the sections, then to the close button and the settings. In the search field, the up and down arrows move the fill in the results, and Enter opens the result with the fill.
- Sign out: the source asks before it signs out. Not signed in, the section shows a sign-in button in place of the account.
- Slow network and failed load: the source shows "Checking account status" while it reads the account. The sketch draws no such state.

## Notes

- This record replaces the whole window, so the settings get the full height and width. Keep the "Back to app" button at the top of the left column, and the close button at the top of the right side. Each one goes back to the work.
- The bar of the right side and the top of the left column have the same height, so their bottom lines meet in one line.
- Only the open section shows on the right side. The page does not scroll through all sections.
- The source has parts that only that app needs: a setup checklist row at the top of the left column, a list of the projects of the person, a choice of the computer that the settings apply to, badges on some section rows, and an app icon choice. The sketch leaves them out.
- The confirmation has the animation `enter` on entry and `exit` on exit. Its pale layer has the animation `sketch-motion-open` on entry and `sketch-motion-close` on exit, so `compare` tells the 2 apart.
- The 6 sections and their settings are sample content. A product puts its own sections in its own groups.
- The owner's rule for each part: one part has one pattern. So this record draws no theme choice and no notification choices. Each is a dashed box with the name of the pattern that draws it.

## Variations

### `dialog` — Settings in a window
File: sketch-dialog.html

Best for: a work app where a person changes one setting and goes back to the work at once, so the settings open in a window over the work page and the work stays in view.

Row opens: no rows. The window holds settings, and it holds no records.

Related: the base states of this record replace the whole window. This variation keeps the work page below the window.

#### States

The picture of the owner, of 2027-01-01, shows only the state `dialog`. Each other state is drawn, and its line says so.

- `dialog`: a window over the work page, with a pale layer on the page. The window has 2 sides, and a drawn line parts them. The navigation side at the left has a search field and the section rows in named groups. Each row has an icon and a name, and one row has a "Beta" mark. The row of the open section has a fill and bold words. The content side shows only the open section: its title, then its groups. Each group has a heading, one grey help line and a card. The card is 16 px wider than the text at each side. A close button is at the top right of the window. Opens on: the settings button of the app. The close button or Escape shows the work page again.
- `dialog-search-results`: the search field has the letters "acc". The navigation side shows only the rows whose name has these letters, below the name of their group. The content side keeps the open section. The picture shows no such state. Opens on: letters in the search field that a row has.
- `dialog-search-empty`: the search field has the word "invoice". The navigation side shows one line, which says that no setting has the word. The content side keeps the open section. The picture shows no such state. Opens on: letters in the search field that no row has.
- `dialog-narrow-sections`: a window below 600 px shows one side at a time. This state shows the navigation side, with the title "Settings" above the search field. A tap on a row shows its section, with a "Settings" back button above the title. The picture shows no such state. Opens on: the "Settings" back button of a section in a narrow window.
- `dialog-row-focus`: the focus of the keyboard is on the row "Profile". The row has the focus ring inside its edge, and the row of the open section keeps its fill. The picture shows no such state. Opens on: the Tab key.
- `dialog-long-name`: 2 rows have a long name. Each name is cut with an ellipsis on one line, the "Beta" mark keeps its place, and the full name shows as a tip. The picture shows no such state.

#### Transitions

No recording exists. Each value is the default of the kit, so each value is estimated. In `transitions.json`, each entry of this variation has the label `dialog`, because the work page and a section are no states of this record.

- The work page to `dialog`. Trigger: the settings button of the app. Moves: the window and the pale layer below it go from clear to solid, opacity 120 ms, cubic-bezier(0.23, 1, 0.32, 1). The window also moves up 8 px, translate 120 ms, the same easing. estimated.
- `dialog` to the work page. Trigger: the close button or Escape. Moves: the window and the pale layer go clear, opacity 100 ms, cubic-bezier(0.4, 0, 1, 1). The window also moves down 8 px, translate 100 ms, the same easing. estimated.
- One section to a different section. Trigger: click the row of the section. Moves: the fill of the 2 rows changes, background-color 100 ms, cubic-bezier(0.35, 0, 0.5, 1). The content side changes at once. estimated.
- `dialog` to `dialog-search-results` or `dialog-search-empty`, and back. Trigger: type in the search field, or clear it. Moves: the rows change at once. 0 ms, none. estimated.
- `dialog-narrow-sections` to a section, and back. Trigger: a tap on a row, and the "Settings" back button. Moves: one side replaces the other at once. 0 ms, none. estimated.

#### Hard Cases

- Hover: a section row gets a light fill, and the row of the open section gets a darker fill. The search field gets a light fill. The close button gets a light fill. A card does not change on hover.
- Focus: a section row has the focus ring inside its edge, so the scroll area of the side does not cut the ring. The search field and the close button have the focus ring of the kit.
- Keyboard: the Tab key goes from the search field to the section rows, then to the controls of the open section, then to the close button. Escape closes the window, and the focus goes back to the settings button.
- Many sections: the navigation side scrolls on its own, and it starts with the row of the open section in view. With 12 rows of 44 px, it scrolls in a window that is lower than 768 px, and in a narrow window of 800 px. The list starts at the top of a group name or of a row, so no part is cut at its top. The navigation side shows no scroll bar. The foot of the window cuts the rows that go on below it, and the upper half of the row after the open row is in view.
- Long section: the content side scrolls on its own, and the close button keeps its place. The content side shows no scroll bar. While the section is longer than the window, the edge cuts the content that goes on below it.
- Long name of a section: the name is cut with an ellipsis on one line, and the full name is the tip of the row. The title on the content side shows the full name on more lines.
- Narrow screen: the window keeps a margin of 16 px or more at each side. Below 600 px of its own width, it shows one side at a time.
- Empty search: one line repeats the typed word, so the person sees what the product looked for.
- Loading and error: the picture and the sketch show no such state.

#### Notes

- The work page stays in view below the pale layer, so the person knows that one click goes back to the work.
- The navigation side and the content side are apart: a drawn line parts them, and each side scrolls on its own.
- Each target is at least 44 px high: a section row, the search field, the close button and the back button.
- The look: one light tone fills the window, behind the cards and on the navigation side. The window keeps the drawn outline and the backdrop of the kit. A card keeps its drawn outline, and the page colour fills it.
- The window is wider than the dialog of the kit. It is at most 1040 px wide and 800 px high, and it has no padding.
- The picture has parts that only that product needs: the names of its groups and sections. The 12 sections in 4 groups are sample content, and the "Beta" mark is a part that a product can leave out.
- In the sketch, each section other than the first shows its title and a card with plain lines, because this variation draws the window and not each section.
- Local components: `sc_window` is the window, `sc_side` is the navigation side, `sc_link` is a section row, and `sc_card` is a card. The glyphs `brush`, `notice`, `flask`, `review`, `laptop`, `cursor`, `globe`, `chip`, `person_lock` and `window` are the icons of the rows and of the session.
