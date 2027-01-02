# Plans & billing

Captured: 2026-12-31
Best for: an admin of a paid account who checks the plan, the payment card, the use of the period against the plan limits and the invoices on one page, and pays a failed invoice.
Platforms: all
Row opens: no rows. An invoice row has a download button, and a failed invoice also has Pay now.
Patterns: none
Related: `settings/settings` is the settings page that holds this page. `analytics/usage-meter` shows one limit with its parts.

## Scenarios

- See the plan, its price and the date of the next payment.
- See how near each limit of the plan is.
- Pay an invoice whose payment failed.
- Download an invoice.
- Change the label of the payment card.

## States

- `overview`: one column with one left edge and one right edge. A title row has "Billing" at the left and the name of the account at the right. Four sections follow, each below a thin line. Each section starts with its name at the left and one fact at the right. "Current plan" shows "Billed monthly" at the right, the name of the plan and its price for a month on one row, then the date of the next payment and the limits of the plan in one line. Upgrade, the one filled button of the page, is on the right edge below the price, with clear space between the price and the button. "Payment method" shows the card as a small picture on a pale ground with its label, the name of the company, the last 4 digits and the end date. Next to the picture are the words "Card ending 7719" and "Expires 04/28", and Update, a button with a pale ground. "Usage this period" shows the dates of the period at the right and 3 limits in 3 equal columns. Each limit has its name, the used number of the limit, a thin bar, and one line such as "80% used, 3 seats left". The limit at 91% has a Near limit badge. "Invoices" shows the name of the billing contact at the right and a table of 4 rows. The table has 5 columns that line up in every row: the date, the name with one line of detail, the amount at the right, the status, and the buttons at the right edge. A small header row names the first 4 columns. A status is Paid, Failed or Due, and each one has an icon and a word. The failed row says "Card declined by the bank" and has a Pay now button next to its download button. The due row says "Bank transfer, due Sep 27". Opens on: the address of the page.
- `empty`: an account on the free plan with no use. The plan is "Free" at "$0", with "No renewal date" and "Free forever". The payment section has a pale block, "No card on file", the words "Add a card to pay invoices" and an Add card button. Each limit shows 0, an empty bar and "Nothing used yet". The invoices section says "No invoices yet. The first invoice appears after the first charge." Opens on: a new account.
- `error`: the title stays. A pale block says "Billing could not load" and "Nothing was charged or changed.", with a Try again button. Opens on: a failed load.
- `narrow`: the page in a column of 390 px, with the same order. The price goes below the name of the plan, and Upgrade goes below the limits line. The 3 limits stand one below the other. The invoice table becomes rows of 3 lines: the name and the amount, then the date, the status and the download button, then Pay now on a failed row. The header row of the table is not drawn. Opens on: a narrow column.
- `focus`: the focus outline is on one control, Upgrade, the first Tab stop. No other control shows an outline. The order of the Tab key is Upgrade, Update, then Pay now and the download button of each row. Opens on: the Tab key.
- `payment-edit`: a form replaces the card in the payment section. It has one field, "Card label", with the value "Business", and the buttons Save and Cancel. The other sections stay. Opens on: Update.

## Transitions

Each value is estimated.

- `overview` to the payment dialog. Trigger: Pay now. Moves: a dialog, "Review payment", opens above the page with the kit motion of a dialog: it fades in and rises 8 px (opacity and position), 120 ms, cubic-bezier(0.23, 1, 0.32, 1). estimated. It repeats the invoice, the amount and the card, and it has Cancel and a confirm button. The focus starts on Cancel.
- The payment dialog to `overview`. Trigger: the confirm button or Cancel. Moves: the dialog fades out and goes down 8 px (opacity and position), 100 ms, cubic-bezier(0.4, 0, 1, 1). estimated. After the confirm button, the status of the row becomes Paid at once, its detail says "Paid with the card ending 7719", and Pay now goes. A toast confirms the amount.
- `overview` to `payment-edit`. Trigger: Update. Moves: nothing. The form shows at once in the place of the card, and the focus goes to the field.
- `payment-edit` to `overview`. Trigger: Save or Cancel. Moves: nothing. The card shows at once with the label, and the focus goes back to Update. Save shows a toast.
- `error` to `overview`. Trigger: Try again. Moves: grey blocks in the shape of the 4 sections pulse (opacity) over 1000 ms, ease-in-out. The sketch holds the load for 1200 ms. Then the page shows, and the focus goes to Upgrade. estimated.
- A download. Trigger: the download button of a row. Moves: nothing. A toast names the invoice.
- With reduced motion, the loading blocks do not pulse and the dialog opens at once.

## Hard cases

- Two failed invoices: each row has its own Pay now. The dialog names one invoice, so the person pays them one at a time.
- A payment that fails again: keep the row as Failed, and say the reason of the bank in the detail line. Do not close the dialog on a failure.
- A limit above 100%: the bar is full, the line says the amount above the limit, and the badge says "Over limit".
- No card and a due invoice: the payment section shows Add card, and Pay now opens the same form before the dialog.
- A long invoice name: the name wraps, and the amount, the status and the buttons keep their columns.
- A long plan name or a long company name wraps inside its column and does not move the price or Upgrade.
- Narrow screen: the card picture keeps its size, and the words and Update go below it. The invoice header row is hidden, and each row shows its amount, its status and its date with no column header.
- No colour: the status differs by its icon and its word. Failed is the one dark badge.
- Keyboard: the dialog keeps the focus inside it, and Escape closes it without a payment.
- Many invoices: show the latest 4 to 6 rows, and add one link to the full list below them.

## Notes

- The page answers 4 questions in the order of an admin: what do we pay, with what, how much do we use, and what was charged.
- One left edge and one right edge hold every part. A thin line and the space above the name of each section separate the sections, and the invoice columns use one column list for the header and for each row, so the numbers and the badges line up.
- The order is the order of the reader: the title, then the plan, the card, the use and the invoices. Each section name is the same size and weight, so no section competes with another one.
- Upgrade is the one filled button of the page. Update, Add card, Pay now and Cancel of the payment dialog use the kit soft style with no outline, and the download buttons have no frame, so they do not compete with it.
- The failed invoice is the one thing that needs an act, so its badge is the darkest mark of the list.
- The card picture is on a pale ground, not a dark fill, so it is not the heaviest part of the page. It is a help for recognition. The words next to it carry the same facts for a screen reader.
- The sketch changes only the label of the card. A product puts the form of its payment provider in the same place.
- [Company] and [Person] are placeholders. The plan, the amounts and the dates are sample content.
