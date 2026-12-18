# Accounts table

Captured: 2026-12-01, recorded by an agent
Best for: a money product where a business has a few accounts, and a person checks the balance of each, moves money between them, and sets rules that move money on a schedule.
Platforms: all
Row opens: on the record's own page, as `data/record-page` shows.
Patterns: none
Related: `analytics/account-list` is the short list of accounts on an overview page. `data/new-item` is the form behind Transfer funds, in its variation form. `pickers/rule-start-dialog` is the dialog behind Create rule. `analytics/usage-overview` is the page of a credit line. `pickers/option-row-cards` has the same icon in a round wash.

## States

- `accounts`: the title with 2 buttons. Transfer funds is a quiet button with a glyph, and Add account has an outline and a chevron. A banner offers to link an account at another bank. It has a filled button, a No thanks button and a picture. 3 tabs divide the page: the accounts at this product, the linked accounts, and the transfer rules. The first tab has the sum of the available money with an information mark, and a table. Each row has the account with its kind and last digits, its balance, and its transfer rule or a quiet Create rule button. The head of the balance column is at the right, above the amounts. The last row of the table creates an account: a plus in a round wash, then the words. Opens on: the accounts item of the main menu.
- `add-menu-open`: a menu below Add account, with no line between its rows. The first row creates an account at this product. 3 rows link an account: an account of this product, an account at another bank and a credit account. Opens on: a click on Add account.
- `banner-closed`: the banner is gone, and the tabs and the table move up by the height of the banner. The source has the No thanks button, but the capture did not click it. The sketch draws this state. Opens on: No thanks.

## Transitions

- `accounts` to `add-menu-open`. Trigger: a click on Add account. Moves: the chevron of the button turns 180 degrees (transform). 200 ms, cubic-bezier(0.35, 0, 0.25, 1). measured. The menu shows at once.
- `accounts` to `banner-closed`. Trigger: No thanks. Moves: the banner goes at once, and the parts below it move up. estimated.

## Hard cases

- One account only: the table has one row and the row that creates an account. The sum is the balance of that account.
- An account with a rule: the cell names the rule and its schedule in 2 short lines. A click opens the rule.
- An account with no rule: the cell is a Create rule button, so the empty cell is also the way to fill it.
- A balance of zero: the row stays, with the amount in digits.
- Narrow screen: at 390 px each account is 2 lines, and the rule cell goes below the name.

## Notes

- The kit makes the chosen tab bold, and then the next tabs move. This sketch keeps one weight for each tab and makes the other tabs muted, so no tab moves.
- The sum sits above the table, so the first answer is "how much do we have", and the table says where it is.
- The rules have their own column in the table of accounts. A person sees which accounts fill or empty on their own.
- The last row of the table creates an account, in the place where the new account will show.
- Add account holds 2 jobs: a new account here, or a link to an account in another place.
- The page has 3 weights of button. The one filled button is in the banner. Add account and No thanks have an outline. Transfer funds, Create rule and each rule are quiet buttons with no outline.
- Drawn by the agent: the text behind the information mark. The source shows the mark, but the capture did not open it. A mark with no answer is a broken control.
- New components in this sketch: `sketch-button quiet` and `sketch-disc`. New glyphs: `transfer`, `repeat` and `bank`.
- Left out, because only the source has it: the bookmark button beside the title. `navigation/sidebar-shortcuts` holds that part. The picture of the banner is a plain box.

## Variations

### `recipients` — Parties to pay again
File: sketch-recipients.html

Best for: a business that pays the same parties again and again, where a person keeps the list of those parties, sees who got how much, and collects the tax documents of each party.

Row opens: on the record's own page. The capture opened no row, so this value is the designer's choice.

Related: `data/new-item` is the form behind Create recipient, in its variation form. `pickers/record-picker` chooses one recipient for a payment. `settings/members-list` lists the people of a workspace.

#### States

- `recipients-list`: the title with a split button, Create recipient. The split button has an outline, and it is not filled. A notice on a wash has an info mark, a bold count of the duplicate recipients, one sentence, a filled Merge duplicates button and a close button. Below it, a light switch has 3 choices: All, Has tax docs and Needs tax docs. After a short line, an icon button opens more filters. A quiet Export all button is at the right. The table has a check box, the name with initials, the total paid with an info button in its head, the date of the last payment with an arrow in its head, a status, the tax documents, the agreements, and 2 icon actions: see the payments, and pay. A cell with no document holds a small round plus button. A cell with a document holds a document glyph with a check mark. The table is sorted by the last payment. Opens on: the recipients item of the payments menu.
- `recipients-needs-docs`: the third choice is on, and the table shows only the recipients with no tax documents. The source has the choice, but the capture did not click it. The sketch draws this state. Opens on: a click on the choice.
- `recipients-notice-closed`: the notice is gone, and the parts below it move up by the height of the notice. The source has the close button, but the capture did not click it. The sketch draws this state. Opens on: the close button of the notice.

#### Transitions

- `recipients-list` to `recipients-needs-docs`. Trigger: a click on the choice. Moves: nothing. The rows change at once. estimated. The capture has no record for this change.
- `recipients-list` to `recipients-notice-closed`. Trigger: the close button. Moves: the parts below the notice. The notice goes at once. estimated.

#### Hard cases

- 2 records for one party: the notice gives the count and one button that merges them. The person does not search for the pairs.
- No recipient fits the filter: the table shows one sentence and a button that clears the filter. The agent drew this case. The source capture does not show it.
- A long name: the name wraps, and the amounts keep their column.
- Narrow screen: at 390 px each recipient is 3 lines: the name with the total, the 2 document cells with a label each, and the 2 actions. The agent drew this layout. The source capture is only of a wide screen.

#### Notes

- Each column has a set width, so the columns stay in place when the switch changes the rows.
- The row has the 2 most common next steps: see the payments of the recipient, and pay again.
- An empty document cell is a button. A person adds the document in the cell, with no trip to the page of the recipient. The round plus button is light, so 2 columns of them do not compete with the names.
- The tax documents have their own column and their own filter. At the end of the year, one click gives the list of the recipients to chase.
- The total paid sits beside the name, so the list also answers "who gets most of our money".
- The split button keeps the common action, create, one click away. The less common actions sit behind the chevron.
- New components in this sketch: `sketch-segmented light`, `sketch-icon-button soft` and `sketch-button quiet`. New glyphs: `list`, `arrow-down`, `filter-lines` and `document-check`.
- The status column is empty in the capture, so the sketch keeps its head and draws no status.
- The words are general: the agreements column stands for a column of one kind of agreement in the source.

