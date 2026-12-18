# Sidebar shortcuts

Captured: 2026-12-17, drawn from owner directions
Best for: a tool with many pages, where each person keeps frequently used pages one click away.
Platforms: all
Row opens: on the record's own page. Row navigation uses sample pages in the sketch.
Layer: region
Patterns: none
Contains: pinned group (optional), page context (optional).
Related: `navigation/side-list` holds product navigation. This pattern holds personal shortcuts.

## Variations

- Base: File: sketch.html. Better when the person adds each shortcut from its page and edits the saved list.
  States: `list`, `editor`, `editor-reordered`, `editor-empty`, `added`, `empty`.
- `recent`: File: sketch-recent.html. Better when the product can fill the group from the recent pages, and the person only pins what to keep.
  States: `recent-list`, `recent-pinned-list`, `recent-removed`, `recent-empty`.

## States

- `list`: saved shortcuts and an ellipsis button beside Shortcuts. Opens on: page load. Drawn from the owner direction.
- `editor`: each shortcut shows its page title, Move up, Move down and Remove. Done closes the editor. Opens on: the ellipsis button. Drawn.
- `editor-reordered`: the editor shows reordered rows. Opens on: Move up or Move down. Drawn. No picture shows this state.
- `editor-empty`: the editor has no rows and retains Done. Opens on: removal of the last row. Drawn. No picture shows this state.
- `added`: the current page is in the saved list. Opens on: Add shortcut beside the page title. Drawn. No picture shows this state.
- `empty`: the saved group has no rows and retains its editor button. Opens on: Done with no rows. Drawn. No picture shows this state.
- `recent-list`: recent pages have clock icons. A row reveals Pin and Remove on hover or keyboard focus. Opens on: page load. Drawn.
- `recent-pinned-list`: Pinned sits above Recent, with an Unpin action on each pinned row. Opens on: Pin. Drawn. No picture shows this state.
- `recent-removed`: the selected recent row is gone. Opens on: its Remove button. Drawn. No picture shows this state.
- `recent-empty`: Recent has no pages. Opens on: removal of the last recent row. Drawn. No picture shows this state.

## Transitions

- Every state change is immediate: 0 ms, no easing, estimated. `transitions.json` is empty because no element animates.
- The editor keeps a draft while order and membership change. Done applies it and returns focus to the ellipsis button.
- Escape discards the draft and returns focus to the ellipsis button. No native prompt or form submission is needed.
- A click outside the editor discards the draft, as Escape does.
- After a move, focus stays on the same move button. At the end of the list, focus goes to the other move button.
- After a removal in the editor, focus goes to Remove of the row that takes the place. With no row, focus goes to Done.
- Recent actions apply at once. Pin moves a recent page into Pinned. Unpin returns it to Recent.
- Remove deletes only its recent row. The next available row receives focus. With no recent row, the Recent heading receives focus.

## Hard cases

- The first row cannot move up. The last row cannot move down. Their unavailable buttons are disabled.
- A shortcut always uses its page title. Long page titles wrap in the side list and editor.
- A page has at most one shortcut. On a page that is a shortcut, the button beside the title is Remove shortcut.
- The status line below the page content keeps its room, so the side list does not move when a message shows.
- The editor keeps its top edge while rows are removed, so the buttons do not move under the pointer.
- On a narrow screen, editor actions sit below their page title. The dialog scrolls within the viewport.
- On a touch device, recent row actions remain visible. With a mouse, hover or keyboard focus reveals them.
- Removing every row leaves an empty state. A pinned page remains when all recent pages are removed.

## Notes

- The help picture and help window are removed. The recent variation has no settings button, manage dialog or Clear all control.
- The recent variation retains inline pinning. Its confirmed scenario sentence still applies and is unchanged.
- Both sketches use the same drawn diagonal pin on the kit's 24-unit grid, with its stroke and rounded ends.
- Group gaps are 24 px. Row gaps are 8 px, and each glyph sits 12 px from its text.
- Every row action has a 44 px target. A row link holds its glyph, so the whole row takes the click. Optional page content gives context and has no recent pin button.
- Changes last only while the sketch is open. No account data or network request is used.
