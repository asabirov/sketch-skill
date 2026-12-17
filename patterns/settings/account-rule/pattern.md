# Account rule

Captured: 2026-12-01, recorded by an agent
Best for: a product with a few safety rules for the whole account, where an admin sees for each rule if it is on, what it does now, and changes it with care.
Platforms: all
Row opens: no rows.
Patterns: none
Related: `settings/settings` is the settings page with the side list that holds this page. `settings/notification-settings` is a page of many small switches. A rule on this page changes what the account allows, so it has a sentence, a status and a question before it goes off. `settings/sign-in-methods` is a page of the same form for the sign-in of one person.

## States

- `active`: the title, then one block for the rule. The block has the name of the rule and a small pale badge "Active" at the far end of the same line. Below, 2 lines say what the rule does. One more line says the current choice: a grey condition, a colon and the choice in the text colour. The last line has 2 lighter buttons, "Edit" and "Disable", and a "Learn more" link with a chevron. Opens on: the link of the settings.
- `edit`: a small window with the condition, 2 choices, "Cancel" and "Save". "Save" writes the choice into the sentence of the block. The capture did not press "Edit", so the agent drew this state. A window moves no part of the page. Opens on: "Edit".
- `disable-confirm`: a small window that says what the account allows when the rule is off, with "Disable" and "Cancel". The capture did not press "Disable", so the agent drew this state. Opens on: "Disable".
- `disabled`: the badge says "Off". The line of the choice says that the rule is off and how to edit it. "Edit" is disabled, and "Enable" is at the place of "Disable" with the same width. So no part of the block moves. The source pictures show no such state, so the agent drew it. Opens on: "Disable" in the small window.

## Transitions

- `active` to `edit`, and back. Trigger: a click on "Edit", on "Save" or on "Cancel". Moves: the window shows and goes at once. 0 ms, none. estimated. The capture did not press a button.
- `active` to `disable-confirm`, then to `disabled`. Trigger: a click on "Disable". Moves: the window shows and goes at once. 0 ms, none. estimated.

## Hard cases

- More rules: each rule is its own block with the same 4 lines, one below the other.
- A rule that only the owner can change: the buttons are disabled, and one line names who can change it.
- Long text about a rule: the block keeps 2 lines, and the rest is on the page of the "Learn more" link.
- Narrow screen: the status goes below the name, and the buttons wrap.

## Notes

- The current choice is a full sentence, such as "When the review time ends, we approve the payment". An admin reads the result and does not have to work it out from a switch.
- "Disable" is a button with a question, and it is not a switch. A safety rule does not go off with one wrong click.
- The status word is at the far end of the name line, at the same place in each block. A person checks 5 rules with one look down the page.
- Local components: `sketch-button soft` is the lighter button. `sketch-badge soft` is the small pale status badge.
- In the source, "Disable" has a pale red fill. The sketch has one ink, so the button is a lighter button and the question guards it.
- Parts of the source that the sketch leaves out: the name and the text of the source's own rule.
