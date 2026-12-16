# Add funds methods

Captured: 2026-12-01, recorded by an agent
Best for: a money product where a person brings money in from outside, and must choose between a few ways that differ in speed and effort.
Row opens: no rows. A method row is a link to the screen of that method.
Patterns: none
Related: `pickers/option-row-cards` is the row card alone, in each of its forms. `navigation/action-menu` has the Deposit row that opens this page. `data/record-page` shows the same account numbers on the page of one account. The template `pricing/plans` compares choices in columns.

## States

- `methods`: a full page with a close button and no navigation. The first method is open as a card: its name with a badge, its arrival time, the account that receives the money, and the routing number and the account number. Each number is in a field with a copy button inside the field, after a line. Below them are a filled download button for the instructions and a quiet button for more details. The 4 other methods are row cards. Each has a glyph in a round wash, a name and a chevron. The first has a badge. The first 2 have an arrival time, and the last 2 have a name only. Opens on: Deposit in the menu of the top bar.
- `copied`: the copy button of the routing number shows a check mark for 2 seconds, and no part moves. A status line for a screen reader says Copied. The source has the copy buttons, but the capture did not click one. The sketch draws this state. Opens on: a click on a copy button.

## Transitions

- `methods` to `copied`. Trigger: a click on a copy button. Moves: nothing. The check mark shows at once. estimated. The capture has no record for this change.

## Hard cases

- More than one account: the account field of the open card changes the 2 numbers below it.
- A masked number: the account number shows only its last digits. The copy button copies the full number.
- A method that the account cannot use: the source does not show it. A product keeps the row and says why it is off.
- A person who needs the numbers on paper: the download button gives a document with the full instructions.
- Narrow screen: at 390 px the 2 number fields stack.

## Notes

- The fastest method is open, with all that a sender needs. A person who wants it does not click.
- Each closed row says how long the method takes, so the rows compare on one fact.
- 2 badges answer the 2 common questions: which method is the fastest, and which do most people use.
- The copy buttons sit in the fields. A person does not select digits by hand.
- The card has one filled button and one quiet button, so the download is the main act.
- New components in this sketch: `sketch-button quiet`, `sketch-disc`, `sketch-row-card` and `sketch-input-group` with `sketch-addon`. New glyphs: `transfer`, `check-paper` and `sign`.
- Left out, because only the source has them: the product mark with the company name, and the assistant button.
