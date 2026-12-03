# Account page

Captured: 2026-12-01, recorded by an agent
Best for: a money product where a person opens one account to see what it holds, to get the numbers that a sender needs, and to check the last payments.
Row opens: in a pane, as `data/list-with-pane` shows. The capture opened no row, so this value is the designer's choice.
Related: `data/record-table` is the list that opens this page. `pickers/method-choice` shows the same numbers on the way to a deposit. `analytics/balance-card` shows one balance with its change. `data/list-with-pane` shows and copies the number of a card.

## States

- `page`: the name of the account as the title. The first card has the available amount in large digits, 2 buttons with an outline, 2 facts, the kind of account and the current balance, and, below a line, a quiet button to set up a transfer rule. Deposit has a plus. Transfer is a split button, and its chevron opens more ways to move money. The second card has the routing number, the account number with only its last digits, and the name and address of the bank. Each of the 3 has a copy button, and the account number has a show button. Below them are 2 quiet buttons: order a checkbook, and a menu of documents. The last part is a short table of the recent payments with a quiet View all button. Each method in the table has a glyph. Opens on: a click on an account in the list.
- `number-shown`: the account number shows all its digits, and the show button is now a hide button. The 2 captures of this state look the same as `page`, so the sketch draws it. Opens on: the show button.
- `copied`: the word Copied shows beside the routing number for 2 seconds. The capture of this state looks the same as `page`, so the sketch draws it. Opens on: a copy button.

## Transitions

- `page` to `number-shown`. Trigger: the show button. Moves: nothing. The digits show at once. estimated. The recorder read no transition for this change.
- `page` to `copied`. Trigger: a copy button. Moves: nothing. The word shows at once. estimated.

## Hard cases

- A person behind the screen: the account number stays masked until the person asks for it. The copy button copies the full number with the mask on.
- Available and current differ: the large amount is the money that the person can use now. The current balance is a smaller fact below it.
- A new account with no payment: the table part shows one sentence and the Deposit button.
- A bank address on 2 lines: the copy button copies both lines.
- Narrow screen: at 390 px the 2 cards stack, and each number keeps its copy button on the same line.

## Notes

- The page answers 3 questions in order: how much is here, how does money get here, and what happened last.
- Each number that a sender needs has its own copy button. A person does not select digits by hand.
- The 2 main actions sit beside the amount that they change.
- The table shows only the recent payments. One link opens the full list with this account as a filter.
- The page has no filled button, because no action is more important than the numbers. The 2 main actions have an outline, and each other action is a quiet button.
- New component in this sketch: `sketch-button quiet`. New glyph: `card`.
- Drawn by the agent, because the capture did not open it: the one row of the menu behind the chevron of Transfer.
- Left out, because only the source has it: the bookmark button beside the title.
