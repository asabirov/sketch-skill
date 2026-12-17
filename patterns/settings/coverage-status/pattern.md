# Coverage status

Captured: 2026-12-01, recorded by an agent
Best for: a product that keeps the money of a customer under a protection limit, where the customer checks how much of the balance is protected and what to do with the part above the limit.
Platforms: all
Row opens: no rows.
Patterns: none
Related: `analytics/balance-card` shows the balance and its change over time. This page shows the balance against one limit. `settings/settings` is the settings page that holds this page.

## States

- `covered`: the title, then one status row, one box, a short part about the protection and the legal text. The status row has an icon in a pale square tile and 2 words, such as "All set", at the left. At the right it has 3 short facts side by side, each with a label above its value and a thin rule between 2 facts: the limit of the protection, the balance of the accounts in short form, and the status of the second kind of protection. The box has 2 columns. The left column has a small label, one sentence in larger letters that says that the accounts are protected up to the limit, and one more line in grey. A star after the sentence leads to the legal text. The right column has a small label, the balance in large digits, and a small pale badge below it with the words "Up to" and the limit. Below the box, between 2 thin rules, a short part says what the protection is, with a "Learn more" link. The page ends with the legal text in small letters. Opens on: the link of the settings.
- `over-limit`: the status row has a warning icon and "Above the limit". The sentence gives the amount above the limit, the badge says that this amount is not protected, and one lighter button offers a way to protect it. The source pictures show no such state, so the agent drew it. Opens on: a balance above the limit.

## Transitions

The page has no transition between its states. The balance of the account decides the state.

## Hard cases

- Balance of zero: the balance says 0.00, and the sentence and the badge still give the limit.
- More than one account: the balance is the sum, and one line names the count of the accounts.
- A protection that the customer does not have: its fact in the head says "Not active" with a link to start it.
- Narrow screen: the 3 facts go below the status, and the balance with its badge goes below the sentence.
- Legal text: it stays at the end of the page in small letters. One star after the sentence of the box leads to it.

## Notes

- The page answers one question, "is my money safe?", with 2 words in the status row and one sentence in the box. The legal detail is on the same page, and it is not in the way.
- The balance is next to the limit. A person does not need a second page to do the comparison.
- The 3 facts in the status row are the summary for a person who comes again.
- Local components: `sketch-badge soft` is the pale badge below the balance. `sketch-button soft` is the lighter button of `over-limit`. The glyph `shield-check` is the icon of the status.
- The balance decides the state, so the page has no control that changes it. Open each state with its address.
- Parts of the source that the sketch leaves out: the name of the source's protection product, the names of its partner banks and its legal text.
