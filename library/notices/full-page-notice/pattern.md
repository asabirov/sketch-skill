# Full-page notice

Captured: 2026-12-01, recorded by an agent
Best for: a product that changes something that each account must act on before a date, such as a move to a new provider. After the sign-in, one page with only the notice stands before the product. It gives the date, what the tool does, what happens without it, and one action to start.
Row opens: no rows
Related: `onboarding/setup-steps-card` is the card on the home page that follows the work after the start. `onboarding/feature-intro-steps` and `onboarding/feature-intro-benefits` present a feature that a person can ignore, and this notice is about a change with a date. `onboarding/explainer-dialog` explains one rule in a dialog over its page. `notices/inline-notice` gives one fact on the page that it is about, and the page works without it. `notifications/updates-panel` lists news that asks for no action. `layouts/app-frame` holds the logo and the workspace switcher.

## States

- `notice`: the page has no side list and no top bar. Only the logo and the workspace switcher stand at the top left. One card is in the middle of the page. The card has a title, one muted line about what is done, and a heading with the date and the name of the tool. Below the heading, 3 lines each have a small icon and one thing that the tool does. Then one sentence says when to start. A box with a wash and a warning icon says what happens without the tool, and on which date. "Close" with no outline and the filled "Get started" are at the right end. Opens on: the sign-in, or the address of the product, while the change is not done.
- `closed`: the home page of the product, with its side list and its top bar. A card at its top shows the steps of the change. Opens on: "Close".
- `started`: the first step of the tool. Drawn by the agent as a plain box, because the capture did not use "Get started". The source shows no such state. Opens on: "Get started".

## Transitions

- `notice` to `closed`. Trigger: "Close". Moves: the home page takes the place of the notice at once. 0 ms, none. estimated. The record of this step has only the load mark of the new page, and no motion of the notice.
- `notice` to `started`. Trigger: "Get started". Moves: not known. In the sketch the page changes at once. 0 ms, none. estimated. Drawn by the agent.

## Hard cases

- The person closes the notice: the product opens, and nothing is lost. The home page keeps a card about the change, so the person finds the way back.
- The notice after "Close": not known. The capture does not show if the notice comes back at the next sign-in.
- The date is past: not known. The source shows the notice only before its date.
- More than one workspace: the workspace switcher stays on the page. So a person can go to a workspace that needs no action.
- Long text: the card grows down and the page scrolls. The 2 buttons stay at the end of the card, directly below the warning.
- No tool: when the person cannot act in the product, the notice has no "Get started". Use `notices/inline-notice` on the page that the change is about.
- Narrow screen: the capture has no narrow picture. Drawn by the agent: the card is as wide as the screen allows, and it starts below the logo.

## Notes

- The notice is a page, not a dialog. No page of the product is behind it, so nothing takes the eye from the text. The page keeps only the logo and the workspace switcher.
- Use it for a change that each account must act on, with a date. Do not use it for news of a feature, because a person who gets a full page for small news learns to close it without a look.
- The order of the card answers 4 questions: what changes, by which date, what the tool does for me, and what happens if I do nothing. The warning is the last text before the buttons, so the person reads it before they choose.
- The 3 lines with icons say what the person gets. They are not steps, and they have no numbers.
- "Close" is a text button and "Get started" is the filled button. The notice does not hide the way out, but it makes the start the easy choice.
- What moves: nothing in the notice. Each button changes the full page.
- Motion that the sketch leaves out: the record of the 2 steps has a load mark of 3 circles, 1500 ms each with delays of 0, 100 and 200 ms. The same mark shows when other pages of the product load. So it belongs to the page load, not to this notice, and `transitions.json` has no record.
- Drawn by the agent: the logo and the workspace switcher are a plain box that names `layouts/app-frame`. The page in `closed` is a plain box that names `onboarding/setup-steps-card`. The button "Back to the notice" in `closed` and in `started` is a help of the sketch, and the source has no such button.
- The warning box of the source has a warm colour, and its icon is orange. The sketch has a wash and one ink.
- Local components: `sketch-button quiet` is the button "Close".
- Parts of the source that the sketch leaves out: the names of the source's providers and accounts, and its dates. The words and the dates of the sketch are samples.
