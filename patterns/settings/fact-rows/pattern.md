# Editable facts

Captured: 2026-12-01, recorded by an agent
Best for: a business product where an admin checks the facts of the company or of their own profile, and changes one fact at a time. Some facts are fixed after the sign-up.
Platforms: all
Row opens: in a small window over the page. The "Edit" link of a row opens it. The agent chose it, because the capture did not press a link. Each link has a chevron after its word, and that says that the link opens a new view.
Patterns: none
Related: `settings/settings` is the settings page with the side list that holds this page. `profile/member-profile` is the page of a member that other people read. This page is for the person who owns the facts.

## States

- `view`: a head with the mark and the name of the company. Below it, one row for each fact. A row has the label and one help line at the left, and the value at the right. A fact that the person can change has an "Edit" link with a chevron below its value. A fact with no value has an "Add" link with a chevron. A fixed fact has an info mark after its label and no link. The info mark shows a tooltip on hover and on keyboard focus. A secret number shows as dots. The logo row shows a picture tile above its "Add" link. Opens on: the profile link of the settings.
- `edit`: a small window over the page holds the field of one row, "Cancel" and "Save". No row moves. Drawn by the agent, because the capture did not press a link. Opens on: the "Edit" link of a row.
- `saved`: the window is closed, the row shows the new value, and a short message says "Saved". Drawn by the agent, because the source pictures show no such state. Opens on: "Save" with a valid value.
- `error`: the window stays open with one line below the field that says what is wrong. The line has its room in each state, so the buttons do not move. Drawn by the agent, because the source pictures show no such state. Opens on: "Save" with an empty value.

## Transitions

- `view` to `edit`, and back. Trigger: a click on "Edit", on "Cancel", or Escape. Moves: the small window shows and goes at once. 0 ms, none. estimated. The capture did not press a link.
- `edit` to `saved` or `error`. Trigger: a click on "Save", or Enter. Moves: the window closes and the value changes at once, or the error line shows at once. 0 ms, none. estimated.

## Hard cases

- Fixed fact: a legal name or a tax number has no link. The tooltip of the info mark says who can change it.
- Secret fact: a tax number shows as dots, and the page has no control that shows it.
- No value: the row has an "Add" link in the place of the value, so the row keeps its height.
- Long value: an address takes 3 lines, and the link stays below the last line.
- Narrow screen: the value and its link go below the label and the help line.
- Two rows open: only one window is open at one time, because the window covers each other link.
- Member profile: the same rows show the facts of one person. A role badge, such as "Admin", comes after the name in the head.

## Notes

- Each fact is saved alone. The page has no "Save all" button, so a person cannot lose 5 changes with one error.
- The help line below a label says where the fact shows, such as on an invoice. It is the reason to keep the fact correct.
- The link is a word below the value, and it is not an icon in the row. A page with 12 facts stays quiet.
- No state moves a row. The field opens in a window, and the error line has its room.
- Local components: `sketch-tooltip` is the tooltip of an info mark. The kit has no tooltip.
- Parts of the source that the sketch leaves out: the rows that belong to the source's own trade, and the second page with the facts of a member, which has the same rows.
