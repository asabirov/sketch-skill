# Sidebar bookmarks

Captured: 2026-12-01, recorded by an agent
Best for: a tool with many pages and records, where each person keeps the few pages of their own day one click away in the side list.
Row opens: on the record's own page. A bookmark is a link to a page or to the page of one record.
Related: `layouts/app-frame` is the frame that holds this group at the end of the side list. `navigation/channel-threads` is a side list of the sections that each member sees. This group is the choice of one person. `data/empty-state` has the forms of an empty list.

## States

- `list`: the last group of the side list, on the pale ground of the side list. The group has a small label "Bookmarks" and one small button at the right end of the label. The button is a wash tile with a glyph of 3 squares and a plus sign. Each bookmark is a row with the same bookmark icon and the name of the page. A bookmark of a record shows one live value below its name. The open page has a back link above its title, and a small round bookmark button after its title. The button shows a tooltip on hover. Opens on: the address of the product.
- `learn-open`: a help window at the button of the label. From the top it has a picture, a heading and one sentence. The picture is one image, not a set of controls. In the source, it shows a page title with the bookmark button after it and the tooltip "Add bookmark". The sketch draws it as one picture box. The sentence shows the bookmark icon in a small tile inside the line. Opens on: a click on the button of the label.
- `added`: the bookmark button of the page is filled, and the page is the last row of the group. No other row and no part of the page moves. The source pictures show the button only inside the help window, so the agent drew this state. Opens on: a click on the bookmark button of a page.
- `empty`: the group has the heading and one line that says how to add a bookmark. The source pictures show no such state, so the agent drew it. Opens on: the last bookmark removed, or a new member.

## Transitions

- `list` to `learn-open`, and back. Trigger: a click on the button of the label, Escape, or a click outside the window. Moves: the window shows and goes at once. 0 ms, none. estimated. The recorder read no transition on the window at this step. It can miss a transition that is shorter than its interval.
- `list` to `added`, and back. Trigger: a click on the bookmark button of the page. Moves: the button fills, and the row shows at once. 0 ms, none. estimated. The capture did not press the button.

## Hard cases

- Many bookmarks: the group grows down, and the side list scrolls. The group has no limit, so a person keeps it short.
- Long name: the row cuts the name with 3 dots.
- A value below the name: only a bookmark of a record with one clear number shows a value. A page shows its name only.
- Narrow screen: the group is in the menu of the side list, in the same order.

## Notes

- The person adds a bookmark on the page itself, with one button next to the title. The side list is only the place where the bookmarks show.
- The help window shows a picture of the button in its real place. So a person finds the button without a tour. Nothing in the picture takes a click or a key.
- The value below a name answers the most common question about that record without a click.
- Local components: `sketch-tooltip` is the tooltip of the bookmark button. `sketch-icon-button soft` is the small round button on a wash. The glyphs are `bookmark` and `grid-plus`.
- On a narrow screen, the sketch puts the side list below the page. So a new row moves no part of the page.
- Parts of the source that the sketch leaves out: the kinds of the source's own records.
- In the source, the help window opens beside the button. In the sketch, it opens below the button, because the kit places each popover below its control.
