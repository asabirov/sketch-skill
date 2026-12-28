# Command palette

Captured: 2026-12-25, recorded by an agent
Best for: a tool with many commands, where a person runs a command from the keyboard by its name, without the menus.
Platforms: all
Layer: region
Row opens: no rows. A row runs its command, and the palette closes.
Patterns: none
Related: `navigation/global-search` finds the records and the pages of a product. This palette runs commands. `navigation/action-menu` holds the few actions of one record.

## States

- `closed`: the page of the product, with one button that opens the palette. After a command, one status line below the button names the command that ran. Opens on: the address of the page, Escape with an empty field, the close button, a click outside the palette, or a command that ran.
- `open`: a window of 480 px over the page, near the top. The page behind it is dim. The search row is 54 px high on a pale ground. From the left it has a search icon, the field with the words "Search project commands", a close button that reads "Esc", and the keys that open the palette. Below the row, a list shows each command in groups, and each group has a small grey heading. A row has an icon, the name, a grey note on the same line, and the keys of the command at the right. The list scrolls inside the palette. One pale mark lies on the first row. Opens on: a click on the button of the page, or Command K or Control K.
- `results`: the field holds typed words, and a clear button shows before the close button. The list shows only the commands that have the words in their name or note. The typed letters are bold with a line below them in each name. A group with no command does not show. The mark lies on the first row. Opens on: typing words that fit a command.
- `no-result`: the list is empty. In its place, a search icon, the bold line "No results for" with the typed words in quotes, and the grey line "Try a different word or clear the search." stand in the centre. A status line says "No results" to a screen reader. Opens on: typing words that fit no command.
- `long-text`: 2 commands with long names. Each name goes to 2 lines and the row grows. The note goes to its own line and stays on one line, cut with 3 dots. The keys stay at the right, in the centre of the row. The field scrolls its long words sideways. Drawn by the agent. Opens on: typing the start of a long command.
- `hover-focus`: the mark lies on the row below the pointer, and not on the first row. The close button has the focus outline of the kit. Drawn by the agent. Opens on: the pointer on a row, and Tab from the field.

## Transitions

- `closed` to `open`. Trigger: a click on the button of the page, or Command K or Control K. Moves: the palette fades in with the kit motion `open`, 120 ms, cubic-bezier(0.23, 1, 0.32, 1). estimated.
- The search row in `open`. Trigger: the field gets the focus. Moves: the ground of the row goes from clear to pale, background-color 140 ms, cubic-bezier(0.22, 1, 0.36, 1). measured.
- `open` to `results`, and each change of the typed words. Trigger: typing. Moves: the rows change at once. The frame of the list follows the new height of the list with the kit motion `layout`, height 300 ms, cubic-bezier(0, 0, 0.2, 1). estimated.
- `results` to `no-result`. Trigger: typing words that fit no command. Moves: the message goes from clear to solid, opacity 180 ms, cubic-bezier(0.16, 1, 0.3, 1). measured. Back to `results`, the rows show at once.
- The mark in each open state. Trigger: the pointer moves to a different row. Moves: the mark glides to that row with the kit motion `layout`, transform 300 ms, cubic-bezier(0, 0, 0.2, 1). estimated. Its fade uses the kit motion `open`, 120 ms. For an arrow key the mark jumps, 0 ms.
- Each open state to `closed`. Trigger: Escape with an empty field, the close button, or a command that ran. Moves: the palette fades out with the kit motion `close`, 100 ms, cubic-bezier(0.4, 0, 1, 1). estimated. A click outside the palette closes it at once.
- Reduced motion: the palette shows and closes at once, the frame of the list takes its new height at once, and the mark jumps.

## Hard cases

- Keyboard: the focus stays in the field while the palette is open. Arrow down and Arrow up move the mark, and they go around at the ends. Home and End go to the first and the last row. Enter runs the row with the mark. The field tells a screen reader which row has the mark.
- Escape has 2 steps. With typed words, it clears the words. With an empty field, it closes the palette, and the focus returns to the page.
- First row: the mark lies on the first row after each change of the typed words, so Enter always runs the best row.
- Count: a status line says the number of rows, or "No results", after each change.
- Long name: the name goes to more lines, and the note keeps one line.
- Narrow screen: below 480 px a row shows only its icon and its name, and the keys of the palette do not show. Below 420 px the close button is an icon.
- Many commands: the list scrolls inside the palette. The search row stays in place.
- Match: the typed letters have 2 marks, bold and a line, so they do not depend on colour.

## Notes

- The palette holds commands, and not records. A product that also finds records uses `navigation/global-search`.
- The palette stands in the dialog of the kit.
- The rows are 44 px high.
- The sketch has one ink, so it marks the typed letters with bold and a line.
- The words are sample content.
