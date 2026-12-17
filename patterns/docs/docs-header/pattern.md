# Docs header

Captured: 2026-12-01, recorded by an agent
Best for: a developer reads the docs of an API and moves between the kinds of docs and between the versions of the API.
Platforms: web
Row opens: no rows. The header holds links and buttons, and it holds no records.
Patterns: docs/api-code-examples; docs/api-endpoint-reference; docs/api-navigation
Related: `navigation/site-mega-menu` is the header of a public site, with panels. `navigation/global-search` is a search that opens from a button in the frame of an app. `settings/theme-switch-preview-cards` is the choice of the theme in the settings of an app. `data/catalog` is a row of tabs that changes records in place.

The header of a docs site in 2 rows. Row 1 has the name and the links that leave the docs. Row 2 has the version, the sections of the docs and the search.

## States

- `default`: the header has 2 rows, and one rule below it at the full width of the page. Row 1 has the mark and the name at the start, 3 plain links after the name, and one icon button for the theme at the end. Row 2 starts with a button that has the version and a chevron. After it are 4 links to the sections of the docs, each with an icon before its name. The link of the open section has a line below it, and the line sits on the rule of the header. In the source this link also has the accent colour. At the end of row 2, a button in the form of a small search field has a search icon, the word "Search" and the key hint "⌘K". The 3 parts of the page are below the header. Opens on: a link to the docs.

## Transitions

- The capture measured no transition between 2 states of the header. `transitions.json` is empty.
- At the load of the page, the capture measured one animation of the theme icon: its rays, 1000 ms after a delay of 300 ms, ease, measured. It belongs to the icon of the source, so the sketch does not play it.

## Hard cases

- Versions: the capture did not open the version button. The sketch shows a toast that names the list of the versions.
- Search: the capture has no picture of the open search. The picture of that step shows the page with no search panel. The sketch shows a toast that names the search. The keys Command and K, or Control and K, show the same toast.
- Theme: the capture has no picture of the dark look. The sketch shows a toast. The sketch itself follows the theme of the system.
- Scroll: in the picture of the page after a scroll, the header is out of view. So the header moves with the page and does not stay at the top.
- Wide screen: on a screen of about 2200 px, the 2 rows keep a width of about 1400 px in the middle of the page, and the rule goes on to the 2 edges. Estimated from one picture.
- Narrow screen: the 3 links go below the name. The sections scroll sideways in their row. The search button shows only its icon. The agent drew this, because the capture has no phone picture of this page.
- Many sections: when the sections are wider than their room, the row of the sections scrolls sideways and no other part moves. The source shows no such case. The agent drew it.
- Sign-in: the source shows no sign-in link and no account in the header. The sketch adds none.
- Slow network and errors: the header loads with the page. The source shows no loading state and no error state.

## Notes

- Keep the links that leave the docs in row 1 and the sections of the docs in row 2. The reader then knows which row stays inside the docs.
- Keep the version before the sections, because the version applies to each section.
- Each section link opens its own page. So the sections are links in the form of tabs, and the sketch does not use `sketch-tabs`.
- The search control is a button, because it opens the search and takes no text itself. Keep the key hint on it.
- The sketch has 4 parts that the kit lacks: `sketch-nav-tabs`, `sketch-button quiet`, `sketch-button small` and `sketch-icon-button quiet`. It adds the glyphs `sun`, `book`, `flask`, `code` and `megaphone`.
- The logo of the source, its name and its words are not in the sketch. The words, the names and the code are sample content.
