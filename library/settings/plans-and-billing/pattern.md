# Plans & billing

Captured: 2026-12-01, recorded by an agent
Best for: a product family where one account can pay for more than one product, and an admin checks which plans are active, what each costs, and which other product can start.
Row opens: on the record's own page. The capture did not click Manage, so this value is the designer's reading of its arrow.
Related: the template `pricing/plans` compares the plans of one product before a purchase. `settings/settings` is the settings page that holds this page. `settings/connected-apps` lists outside apps with their state.

## States

- `plans`: one framed list under the title "Plans & Billing". The head of the list says "You have 1 active plan", with the round mark of the active product after the words. Each row is one product and has 2 lines. Line 1 has the round mark, the name with its state, one line of words below the name, and the price of a month at the top right. Line 2 has the action at the bottom right. The active product has an Active badge, the name of its plan and a soft Manage button with an arrow. The other product has the end date of the free time and a "Learn more" link at the bottom left, and a filled Start free trial button. Opens on: the plans item of the settings.
- `trial-started`: the second product has a Trial badge, and Manage in place of Start free trial. The source shows no trial. The sketch draws this state, so that the trial button does something. Opens on: Start free trial.

## Transitions

- The capture read no transition on this page.

## Hard cases

- No paid plan: the head says so, and each row has an action that starts a plan.
- Trial that ends soon: the sketch does not draw it. Put the end date in the row, in words.
- Payment that failed: the sketch does not draw it. Put the state in the row of the product, with the action that fixes it.
- Narrow screen: the price stays at the top right, and line 2 takes the full width of the row.
- Many products: the list gets one row for each. The head keeps the count of active plans.

## Notes

- One row for each product answers 3 questions: is it on, what does it cost, and what can I do.
- The head gives the count in a sentence. The admin does not count badges.
- The price and the action are both on the right, one above the other. The eye goes down one edge to compare the prices and to find the action.
- A product that is not active sits in the same list as the active one, with its price and its offer. It is not an advertisement in another place.
- The free time has an end date in words, so the cost after the trial is clear before the click.
- The price has small cents and a small "/mo", as in the source.
- An earlier sketch of this pattern had a line below the list about the day of billing and the account that pays. No capture shows that line. The agent that drew the sketch made it up, and it is removed. The same sketch wrote "and" in the title. The source writes "&", and the title has it again.
- Drawn by the agent, with the reason: the state `trial-started`, because the source shows no trial. The names of the products, the line below each name, the prices and the date are samples.
- Left out, because only the source has them: the marks and colours of the products, and a second line of tabs of the settings.
