# API navigation

Captured: 2026-12-01, recorded by an agent
Best for: a developer finds one endpoint in an API reference with 100 endpoints or more, by group or by name.
Row opens: on the record's own page. A link opens the page of its endpoint, and the list stays beside it.
Related: `navigation/channel-threads` is a side list with groups that fold, in a chat product. `docs/api-endpoint-reference` is the page that a link opens. `docs/api-code-examples` is the column of code beside that page.

The side list of an API reference. A filter field is above groups of endpoints that open in place. Each endpoint shows its method.

## States

- `default`: the list is at the start of the page. A filter field is at its top, with a search icon before the text and a key hint after it. A small label names each API. The first API has 14 groups, and each group is one row with its name and a chevron at the end, with a rule above it. The second API has 2 endpoints with no group. Opens on: the API reference.
- `group-open`: one group is open. Its chevron points up, and its endpoints are below its row, a small step in. An endpoint is its name at the start and its method at the end. A long name takes 2 lines. The endpoint of the open page has a wash, and its method is filled. The last row of the group is a second group with its own chevron. More than one group can be open. Opens on: the row of a group.
- `filtered`: the field holds text. A clear button is in the place of the key hint. The list shows only the endpoints whose name has the text. Each group with such an endpoint is open, and the other groups are not in the list. Opens on: text in the filter field.
- `empty`: no endpoint has the text, and the list says "No results". The source shows no such state. The agent drew it, because a filter that works can find nothing.
- `sidebar-hidden`: the list is not on the page, and the page takes its room. A small panel button at the top of the page shows the list again. Opens on: the panel button of the list. The pictures show the panel button of the page, and they do not show the control that hides the list. The agent drew the same button at the end of the first label.

## Transitions

- Group closed to open. Trigger: click on the row of the group. Moves: the endpoints come down from the row. grid-template-rows: 300 ms, cubic-bezier(0.16, 1, 0.3, 1). measured.
- The chevron of the row turns over 150 ms, cubic-bezier(0.16, 1, 0.3, 1). measured.
- Filter. Trigger: text in the field, or the clear button. Moves: each group opens and closes with the values of the first line. measured.
- List shown to hidden. Trigger: the panel button. Moves: the list gets narrow until it is gone, and the page gets wide. flex-basis: 300 ms, cubic-bezier(0.16, 1, 0.3, 1). measured.

## Hard cases

- Layout: an open group moves the rows below it down. This is the job of the list. The filter field and the page beside the list do not move.
- No layout shift in the filter: the clear button takes the place of the key hint, and the 2 have one width.
- Clear: the picture after the clear button shows each group closed, also a group that was open before the filter.
- Long name: the name of an endpoint wraps to 2 lines, and the method stays at the top end of the row.
- Many groups: the source has 27 groups in the first API. The list scrolls with the page in the sketch. The pictures do not show if the list of the source scrolls alone.
- Narrow screen: the list is above the page, at the full width. The panel button hides it and shows it at once. The agent drew this, because the capture has no phone picture of this page.
- Keyboard: each group row is a button with `aria-expanded`. A closed group takes no focus. The Command key or the Control key with the slash key puts the focus in the filter.
- Methods: the source gives each method its own colour. The sketch has one ink, so the word alone names the method.
- Reduced motion: a group opens at once, and the list hides at once.
- Slow network and errors: the list comes with the page. The picture of the page while it loads shows the group rows with no chevrons. The source shows no error state.

## Notes

- Keep the method at the end of each endpoint row. A developer reads the name first and checks the method second.
- Keep the group rows as the kit class `sketch-disclosure`. One row opens the part below it in place.
- Let the filter open the groups. A developer who types a name does not know its group.
- Use the hidden list for a narrow window, where the code column needs the room.
- The header of the docs is not a part of this pattern. It is `docs/docs-header`.
- The sketch has 2 parts that the kit lacks: `sketch-input-group` with a `sketch-addon` before and after the field, and `sketch-icon-button quiet`. It adds the glyph `panel`. The method is the `sketch-badge` of the kit at a small size.
- The words, the names and the code are sample content.
