# Product switcher

Captured: 2026-12-01, recorded by an agent
Best for: a suite of 2 to 4 products under one sign-in, where a person changes the product many times a day and the frame stays the same.
Row opens: no rows. The switch changes the links of the side list, and it holds no records.
Related: `layouts/app-frame` is the frame that holds this switch, below the head of the side list. `navigation/account-menu` changes the business, and this switch changes the product. `onboarding/coachmark-tip` is the tip that points at this switch after a new product comes.

## States

- `first-product`: a switch with one toggle button for each product, below the head of the side list. The switch is a pale track with no outline. The button of the open product is a raised tile in the page colour. The first button has an icon before its name. A new product has a small filled dot at the top right of its name. The links below the switch are the sections of the open product. Opens on: the address of the product, or a click on its part.
- `second-product`: the second button is the raised tile, and its dot is gone. The side list shows the sections of the second product, and the page shows its home. The head of the side list and the top bar stay. The source pictures show no such state, so the agent drew it. Opens on: a click on the second button.
- `not-set-up`: the part of a product that the business does not use yet. The side list has one link. The page says what the product does, with one filled action to start and one lighter button to read more. The source pictures show no such state, so the agent drew it. Opens on: a click on that button.

## Transitions

- Between `first-product`, `second-product` and `not-set-up`. Trigger: a click on a part, or an arrow key in the switch. Moves: the raised tile, the links and the page change at once. No button of the switch moves. 0 ms, none. estimated. The capture did not press the switch.

## Hard cases

- More than 4 products: the switch has no room in the side list. Use a menu at the head of the side list.
- Long product name: each button has a fixed share of the width, and a long name is cut with 3 dots. Keep each name to one word.
- New product: the dot shows until the person opens the product one time. The capture did not open a new product, so the agent chose this rule.
- Narrow screen: the switch stays one line at the top of the side list, with a target of 44 px for each part.

## Notes

- All products are visible at each moment, one click away. A person does not open a menu to learn that a second product exists.
- The switch changes only the links below it and the page. The business, the search and the account stay, so the suite feels like one product.
- A product that the business does not use is not hidden. Its part opens a short page with one action to start.
- Local components: `sketch-segmented soft` is the switch on a pale track. `sketch-dot` is the dot of a new product. `sketch-button soft` is the lighter button of the `not-set-up` page.
- Drawn by the agent: the sections of the second product and the page of the third product. The capture shows the switch only with the first product open.
- Parts of the source that the sketch leaves out: the names of the source's products.
