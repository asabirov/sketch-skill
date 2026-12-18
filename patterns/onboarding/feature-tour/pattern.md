# Invoicing tour

Captured: 2026-12-01, recorded by an agent
Best for: a product with a feature that has several sub pages, where a new customer must see what each sub page is for and start the first record from the page itself.
Platforms: all
Row opens: no rows
Patterns: none
Related: `data/empty-state` has the forms of one empty list page, and this pattern joins the empty sub pages of one feature with a list of topics. `onboarding/feature-intro-steps` and `onboarding/feature-intro-benefits` are one intro for one feature. `navigation/sidebar-shortcuts` is the list that the bookmark button beside a title fills. The template `data/empty-with-suggestions` is an empty list with suggested first records. `data/new-item` is the flow that the first topic starts, in its variation live-preview.

## States

- `create-invoices`: the title is at the top. Below it, a list of 6 topics is on the left, and a line at the left edge marks the first one. The right side has a heading, 3 short points with a glyph each, one filled button and a picture at the right. Under a line, "Other ways to get started" has 2 columns. Each column has a glyph, a name, one sentence and a light button. Opens on: the menu item of the feature before the first invoice exists.
- `customers-empty`: the customers topic is current. The title changes to the name of the sub page, with a bookmark button after it and a light add button at the right end. The sub page has a wide picture, a heading, one sentence, a short field for the name of the first customer, and a link below the field. The catalog topic has the same parts for an item. Opens on: a click on the topic.
- `series-locked`: the topic of recurring invoices is current. The sub page has a picture of the feature with a switch and a select, a heading, one sentence, and a link that says the feature needs a subscription. Opens on: a click on the topic.

## Transitions

- The capture read no transition between the topics. Each topic shows at once.

## Hard cases

- Sub page with records: the intro of that sub page does not show. The other sub pages keep their intro until they have records.
- Feature of a paid plan: the topic stays in the list and explains itself. The link goes to the plans.
- Empty name: the link opens the form with no name. The sketch does not refuse it.
- Narrow screen: the list of topics is one line that scrolls sideways, above the open sub page, and a line below a topic marks the current one.
- Way to start that is not ready: the capture shows an error page behind the payment link button. The sketch shows a message in its place.
- Topic without a title button: the bookmark and the add button keep their room, so the title does not move between the topics.

## Notes

- Each sub page says what it is for in the place where its records will be. The customer learns the feature by going through its topics.
- The name field starts the first record with the one fact that the customer knows. The form then opens with the name in it. The Enter key does the same as the link.
- The first topic has one filled button. The other ways to start are light buttons under a line.
- A locked sub page is honest: it shows what the feature does and says that it needs a subscription, in words.
- An earlier sketch of this pattern listed 4 topics with a filled mark, had filled add buttons and outlined buttons where the source has light ones, drew the other ways as 2 rows without their glyphs and sentences, and used a button where the source has a link. Its name field used the submit event of a form. The frame that shows a sketch blocks that event, so the button did nothing. This sketch follows the source in each of these points.
- The owner asked if the patterns are used with care. The earlier record did not name `data/empty-state`, `onboarding/feature-intro-benefits` or `navigation/sidebar-shortcuts`. The "Related" line names them now, and it says what this pattern adds: the list of topics that joins the empty sub pages of one feature.
- Drawn by the agent, with the reason: the 2 topics "Get paid easily" and "Customize invoices" open a dashed box, because the capture did not open them. The picture of the recurring feature is drawn from kit parts and does not react, because it is a picture in the source. The sentences, the names and the points are samples.
- Left out, because only the source has them: the drawings of sample customers and items, and the name of the paid plan.
