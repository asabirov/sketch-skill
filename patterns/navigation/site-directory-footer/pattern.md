# Site directory footer

Captured: 2026-12-01, recorded by an agent
Best for: a visitor at the end of a page of a large public site finds each main page of the site in one place.
Platforms: web
Row opens: no rows. The footer holds links to pages, and it holds no records.
Patterns: none
Related: `navigation/site-mega-menu` holds the same pages in the header. `navigation/account-menu` is the menu at the foot of an app, for a signed-in member.

The footer is a grid of 8 groups, 4 in a row. Each group is a small muted label with a list of plain links below it. A rule ends the directory, and the notes of the page follow it.

## States

- `default`: the 8 groups in 2 rows of 4. The groups have 4 to 9 links, and each row of groups starts on one line. Below a rule, the label of the notes is in the first column and the notes fill the other columns. Opens on: scroll to the end of a page.

## Transitions

- The footer has no transition. `transitions.json` is empty.

## Hard cases

- Narrow screen: the source shows no phone form of the footer. The agent drew one: 2 groups in a row, and each link at least 44 px tall. The label of the notes goes above the notes.
- Long text: a long link wraps inside its column. A group with many links makes its row taller, and the next row starts below it.
- Hover and focus: a link shows an underline on hover. The source shows no hover state of the footer, so the agent drew it.
- Slow network and errors: the footer loads with the page. The source shows no loading state and no error state.

## Notes

- Keep the group label small and muted, and keep the links in plain ink with no underline.
- Keep the groups in the order of the header menu. The account links and the social links come last.
- The notes below the rule are the numbered legal notes of the source page. The sketch draws them as one named box, because their words belong to the source.
- The source shows no logo, no language switch and no store badge in the footer. The sketch adds none.
- The names of the groups, the pages and the social networks are sample content.
