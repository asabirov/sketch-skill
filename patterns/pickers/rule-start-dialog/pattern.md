# Transfer rule dialog

Captured: 2026-12-01, recorded by an agent
Best for: a product where a person sets an automation, and can start it from a ready-made rule, from an empty form, or from a sentence in their own words.
Row opens: no rows.
Patterns: none
Related: `data/record-table` has the Create rule button that opens this dialog. `data/new-item` moves money one time, in its variation form. `data/filter-bar` also takes a request in plain words. The template `settings/option-form` is a general form of options.

## States

- `dialog`: a dialog over the accounts page. It has a title and one line of controls that wraps: 4 toggle buttons with a ready-made rule each, then a quiet button with a pencil for a custom rule. Each toggle button has an outline and a glyph in a small box before its words. Below the word "or" between 2 lines, a text field asks for the rule in the person's own words. Its label starts with a glyph, and a counter below it shows the used and the allowed characters, such as 0/1000 characters. The foot has Cancel and Generate rule at the right. Generate rule is off. Opens on: Create rule on the accounts page.
- `kind-chosen`: one toggle button is pressed. It has a wash and a thick frame, and its size does not change. Generate rule is on. The source capture did not click a toggle button, so the source result of a click is not known. The sketch draws this state, because a toggle with no pressed state is a broken control. Opens on: a click on a toggle button. A second click releases it.
- `described`: the text field has a sentence, the counter shows its length, and Generate rule is on. The source shows only the empty field. The sketch draws this state. Opens on: typed text.

## Transitions

- The accounts page to `dialog`. Trigger: a click on Create rule. Moves: nothing. The dialog shows at once. measured. The recorder read no transition on the dialog.
- `dialog` to `kind-chosen`. Trigger: a click on a toggle button. Moves: nothing. The wash and the frame show at once. estimated.
- `dialog` to `described`. Trigger: typed text. Moves: nothing. The button changes at once. estimated.

## Hard cases

- A sentence that the product cannot turn into a rule: the source does not show it. A product keeps the text, says what is not clear, and offers the custom form.
- A generated rule: the person must see the rule as a form and confirm it before it moves money. The dialog only makes a draft.
- A long sentence: the counter shows the used and the allowed characters.
- Narrow screen: at 390 px the 4 toggle buttons and the quiet button are one column, and the dialog takes the width of the screen.
- Keyboard: the focus starts on the first ready-made rule. Escape closes the dialog.

## Notes

- 3 ways to start sit in one dialog, in order of effort: choose a rule, build a rule, or describe a rule.
- Each ready-made rule is a few words about the result, so a person does not need to know the fields of a rule.
- Generate rule stays off until a rule is chosen or the field has text. The button says what it makes.
- The custom rule is a quiet button in the same line as the toggle buttons. It is a way out of the list, so it has less weight than the list.
- The counter is one short line, such as 75/1000 characters. It needs no sentence.
- New components in this sketch: `sketch-toggle`, `sketch-button quiet` and `sketch-counter`. New glyphs: `distribute`, `redirect`, `recurring`, `scale` and `sparkle`.
