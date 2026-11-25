# Home dashboard of cards

Source: Mercury public demo, https://demo.mercury.com/dashboard, the home page.
Captured: 2026-11-25, recorded by an agent
Best for: the first page of a money product, where a person sees the state of each part of the business at a glance and starts the most common jobs.
Row opens: on the record's own page. A row of the account card is a link to the page of that account.
Related: `analytics/balance-card` is the first card, drawn here as a plain box. `analytics/cashflow-insights` is the page for a deeper look at the money in and out.

## States

- `home`: a greeting with the first name. Below it, a row of quick actions: one filled main action and 4 outlined actions, and Customize at the right end. Below them, a grid of cards. The first row holds 2 wide cards: the balance card and the account card. The next row holds 3 smaller cards. Each card has a name, at most one icon action, a more button, its key numbers, and a foot line below a thin line with a link or one action. Opens on: the address of the page.
- `row-hover`: the account row gets a ground, and a dark tooltip above it gives the money on the way in, the money on the way out and the available money of that account. The source shows it on a phone. Opens on: the pointer on an account row.
- `card-menu`: a menu below the more button of a card, with the actions of that card. Opens on: a click on the more button of a card.
- `customize`: a menu below Customize with one line for each card that a person can hide: "Hide <card>" for a shown card, and "Show <card>" for a hidden card. Opens on: a click on Customize.
- `card-hidden`: the hidden card leaves the grid, and the other cards move up to close the gap. Its line in Customize says Show. The source has a hidden card, but the agent did not hide one, because the menu item did not take the click. Opens on: Hide in Customize.
- `more-actions`: on a phone, the row of quick actions holds only the main action and More. More opens a menu with the other 4 actions. Opens on: a click on More.
- `loading`: each card is a pulsing block. The source shows no loading state on this page. The pulse comes from the cash flow page of the source. Opens on: the first load of the page. A card that Show in Customize brings back also pulses until its data is there.
- `new-business`: each card shows one line about its empty state and one action to start. The source shows no empty state. Opens on: the first visit of a new business.

## Transitions

- `home` to `row-hover`. Trigger: the pointer on an account row. Moves: nothing was recorded. The tooltip shows at once. estimated, because the tooltip was seen on a phone only.
- `home` to `card-menu`. Trigger: a click on the more button. Moves: nothing. The menu shows at once. measured.
- `home` to `customize`. Trigger: a click on Customize. Moves: nothing. The menu shows at once. measured.
- `customize` to `card-hidden`. Trigger: Hide in Customize. Moves: nothing. The card goes and the others move at once. The designer chose it. estimated.
- `card-hidden` to `loading` for one card. Trigger: Show in Customize. Moves: the card comes back as a pulsing block, then shows its numbers. The designer chose it. estimated.
- `home` to `more-actions`. Trigger: a click on More, on a phone. Moves: nothing was recorded. The menu shows at once. estimated.
- `loading` to `home`. Trigger: the data arrives. Moves: the blocks pulse (opacity) until then. 1000 ms, ease. Measured on the cash flow page of the source, estimated for this page.

## Hard cases

- Empty: drawn as the `new-business` state.
- Slow network: drawn as the `loading` state. Each card loads on its own, so a slow card does not hold the others.
- Error: not seen. A card that fails can show its error text and Try again inside its own frame, as `analytics/balance-card` does.
- Long text: a long account name wraps, and its amount stays at the right.
- Many accounts: the account card shows at most 4 to 5 rows and a link to all the accounts, with their count.
- Narrow screen: at 390 px the source shows the main action and More, and puts all the cards in one column. The sketch also hides Customize on a phone. The source has no Customize on a phone either.
- Touch screen: the source shows the account tooltip on a tap. The sketch shows it on hover and on keyboard focus.

## Notes

- The page is a set of short answers. Each card answers one question, such as "what must I pay this week", and links to the page that answers it in full.
- Each card keeps the same frame: a name, at most one direct action, a more menu, the numbers, and one foot line. Keep this frame when a product adds its own cards.
- Customize hides cards and shows them again. It does not move them. A person who does not need a part of the product hides its card.
- Only one action is filled. The other quick actions are outlined, so the eye finds the main job first.
- Left out, because only the source has them: the top bar of the product, the side menu, the panel that offers a tour of the demo, and the cards of the source's own products.
