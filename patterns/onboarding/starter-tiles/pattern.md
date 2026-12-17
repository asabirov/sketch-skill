# Starter tiles

Captured: 2026-12-01, recorded by an agent
Best for: a page with helpers that a person can turn on, where the page offers 2 to 4 ready ways to start, each as a tile with a glyph, a name and one line that says what it does.
Platforms: all
Row opens: no rows
Patterns: none
Related: `pickers/rule-start-dialog` starts an automation from a ready-made rule inside a dialog. `pickers/option-row-cards` has full rows that choose one way to do a task. `onboarding/path-choice-cards` makes a customer choose one of 2 ways before a feature starts, and these tiles are options that each start alone. `onboarding/setup-steps-card` lists steps that a person must do. `settings/rule-list` is a page with this box.

## States

- `tiles`: one framed box above the title of the page. It has a small heading that names the aim, and 2 tiles in one row below it. Each tile is one button with a glyph at its top, a name and one line. The tiles have the same width and the same height. Opens on: the page, while no helper is on.
- `tile-setup`: a small dialog with a title, 2 sentences that say what starts, Cancel and one button that names the result. The source has the tile, but no capture shows a click on it. The sketch draws this state. Opens on: a tile.
- `tile-on`: the tile shows the word On in its top corner and keeps its size and its text. A click on it opens the dialog with Turn off in place of the start button. The source shows no tile that is on. The sketch draws this state. Opens on: the start button of the dialog.

## Transitions

- The capture read no transition for this box.

## Hard cases

- Narrow screen: the tiles are one below the other, each with the full width.
- Texts of different length: each tile takes the height of the tallest one, and each text starts at the top.
- Helper that is on: the capture does not show this case. The sketch shows the word On in the top corner of the tile, outside the flow of its text, so no part moves.
- More than 4 ways to start: use a list or a catalog. A row of tiles is for a few ways that a person reads in one look.
- Each helper on: the box has no more use, and the page starts with its title.

## Notes

- The owner calls this pattern "create from templates". Each tile is a ready start, so the person does not start from an empty form.
- The heading of the box names the aim, and each tile names one way to reach it. The person compares the ways side by side.
- A tile is one large target. Its glyph, its name and its line are one button.
- The tiles are not a choice of one. Each tile starts its own setup, and a person can do the two.
- The box is above the title, apart from the settings of the page. It is an offer, and the settings below it work without it.
- Drawn by the agent, with the reason: the states `tile-setup` and `tile-on`, with the dialog, its sentences, its buttons and the word On, because no capture shows a click on a tile and a click can change the account. An earlier sketch showed only a short message on a click. The words of the tiles are samples.
- Left out, because only the source has them: the colours of the glyphs.
