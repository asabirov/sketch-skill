# Integrations

Captured: 2026-12-01, recorded by an agent
Best for: a business product with a short, fixed set of connections to other tools, where an admin sees which are on and finds one more to connect. For a large catalog with a search, use `settings/add-ons`.
Row opens: on the record's own page. The designer chose it, because the capture did not press a row.
Related: `settings/connected-apps` lists the outside apps that use the account of one person, with the access of each app. `settings/add-ons` is a large catalog with a search and sections. This page holds about 10 connections that the product itself offers. `settings/settings` is the settings page that holds this page.

## States

- `list`: the title, then 2 parts. "Active" has 2 tabs with a line below them: the product's own integrations, and the connections of other makers. Below the tabs come one grey sentence and one row for each connection that is on: the round mark of the tool, its name, one line about what it does, the word "Connected", and a chevron at the end. "Browse all integrations" has a switch of 4 separate kinds with "All" chosen, then one row for each tool: the round mark, the name, one line about what it does, and its kind. The chosen kind has a fill, a dark frame and dark words. Each other kind has a thin outline and muted words. Opens on: the link of the settings.
- `kind-chosen`: one kind is chosen, and the list shows only the tools of that kind. Drawn by the agent, because the capture did not press a kind. Opens on: a click on a kind.
- `other-makers`: the second tab is chosen, and its part shows one sentence and the tools of other makers that have access. Drawn by the agent, because the capture did not press the tab. Opens on: a click on the second tab.
- `none-active`: each tab has one line that says that no tool is connected. The line has the height of one row. The list below is the same. Drawn by the agent, because the source pictures show no such state. Opens on: the last connection removed, or a new account.

## Transitions

- `list` to `kind-chosen`, and back. Trigger: a click on a kind. Moves: the rows of the other kinds go at once. 0 ms, none. estimated. The capture did not press a kind.
- `list` to `other-makers`, and back. Trigger: a click on a tab. Moves: the part of the tab changes at once. 0 ms, none. estimated. The capture did not press the tab.

## Hard cases

- A tool that is connected: it shows in "Active" and stays in "Browse all", so the full list does not change.
- A kind with one tool: the kind stays in the switch. The list is short on purpose.
- Long name of a tool: the name wraps to 2 lines in its column, and the row grows.
- Long line about a tool: the line wraps to 2 lines, and the kind stays at the end of the row.
- Narrow screen: the line about the tool goes below its name, and the kind goes below the line.

## Notes

- Each row says what the connection does for the person, such as "Sends each invoice to your books". It does not say what the other tool is.
- The active connections come first. An admin who comes to check a connection does not look for it in the full list.
- The switch of kinds is enough for about 10 tools. The page has no search.
- What moves: a kind changes only the rows of the list, and the list is the last part of the page. A tab moves no part, because the 2 parts of the tabs lie in one cell.
- Each control works in place in each state: the 2 tabs and the 4 kinds.
- Local components: `sketch-segmented light` is the switch of separate kinds. The sketch keeps one weight for each tab, because the bold chosen tab of the kit changes the width of the tab.
- Parts of the source that the sketch leaves out: the names and the marks of the source's partner tools.
