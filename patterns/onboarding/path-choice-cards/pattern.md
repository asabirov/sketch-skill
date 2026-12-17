# Path choice cards

Captured: 2026-12-01, recorded by an agent
Best for: a product that can do one job in 2 different ways, where a customer must choose one way before the feature starts, such as a built-in tool or a connection to a tool that they already use.
Platforms: all
Row opens: no rows
Patterns: none
Related: the template `pricing/plans` compares paid plans in columns. `onboarding/feature-intro-steps` starts a feature that has one way. `settings/integrations` manages the connections after this choice.

## States

- `choice`: one centred column. It has a question as the headline, one sentence, and 2 cards side by side. Each card has a picture, a name with a badge at the end of its line that says for whom it is best, a list of 3 short facts with dots, and its own 2 actions. The first card has the only filled button, and a quiet button that opens help in a new tab. The second card has a quiet button, and a plain button with a chevron for a way without a connection. Under the cards, a short question and one link help a customer who cannot choose. Opens on: the menu item of a feature that is not set up.

## Transitions

- The capture read no transition on this page.

## Hard cases

- Customer who cannot choose: the link under the cards opens a comparison. The capture did not open it, and the sketch does not draw it.
- Customer without the right to set up the feature: the sketch does not draw it. Say the reason in the place of the actions.
- Second way without a connection: the second card has a plain second action, such as a file upload.
- Narrow screen: the cards go one under the other, with the recommended card first.
- Facts of different length: the actions of both cards stay on one line at the foot of the cards.

## Notes

- The headline is the question that the customer answers. The page has no other job.
- The "Best for" line of each card names a kind of customer. A customer finds their own case and does not compare features.
- Both cards have the same parts in the same order, so the 3 facts compare line by line.
- Only one card has the filled button. The product recommends a way and still shows the other way in full.
- Local components: `sketch-button soft` is the lighter button of each card. `sketch-button quiet` is the button for the file upload.
- Drawn by the agent: the narrow layout, because the capture has no narrow screen.
- Left out, because only the source has them: the screen pictures in the cards, the names of the accounting tools, and the product name of the built-in books.
