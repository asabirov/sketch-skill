# Feature intro with benefits

Captured: 2026-12-01, recorded by an agent
Best for: a product with a feature that works only after other people join, where the first visit must give the reasons to invite them and still show the page that the feature becomes.
Platforms: all
Row opens: no rows
Patterns: none
Related: `onboarding/feature-intro-steps` gives the steps of a feature that one person starts. `data/empty-state` is an empty page of one record kind. `analytics/report-controls` is the filter bar when it is on. The template `data/empty-with-suggestions` is an empty list with suggested first records.

## States

- `intro`: the page keeps its real title, its 2 actions, its 2 tabs and its filter bar. The first action is a plain button with a dot and an icon. The second action is a quiet button. The filter bar is off: a switcher of 2 views, 3 filter buttons and an export button at the right end. Under it, the intro has a headline, a list of 3 benefits and one primary action, with a picture beside them on a ground. The first benefit is open and shows 2 sentences. The other 2 benefits show only their icon and their name, in a muted ink. Opens on: the menu item of the feature before a team exists.
- `benefit-changed`: the second benefit is open, the first is closed, and the picture shows the second benefit. The source has this state, but the capture did not open it. The agent drew it. Opens on: a click on a closed benefit.

## Transitions

- The capture read no transition on this page. The sketch changes the open benefit at once.

## Hard cases

- Filter bar with nothing to filter: the source shows it blurred and off. The sketch shows each control off, with one sentence that says why.
- Open benefit: the names below the open benefit move, as in each list of this kind. The list keeps the height of its tallest benefit, so the action and the picture do not move.
- Feature with records: the intro does not show, and the filter bar is on.
- Narrow screen: the picture goes under the list and the action. The second action goes under the title.
- Long benefit text: keep the open benefit to 2 sentences. The list must not move the action out of view.
- Customer who cannot invite people: the sketch does not draw it. Say the reason in the place of the action.

## Notes

- The page frame is real. The customer sees where the records will be, and the intro takes the place of the empty table only.
- One benefit is open at a time, so the list stays short and the action stays in view.
- The picture follows the open benefit. Each reason has its own proof.
- The only filled button is the step that the feature needs first: other people. The page action for a single record is a quiet button beside the title.
- Local components: `sketch-button soft` is the lighter button beside the title. `sketch-button quiet` is the settings button and the export button. `sketch-dot` is the dot on the settings button. The glyphs `scan` and `card` are the icons of the first and the third benefit. The glyph `gear` is the wheel of the settings button, because the settings icon of the kit looks like a sun.
- Drawn by the agent: the sentence under the filter bar, because the kit rules need a reason beside each control that is off. The words of the second tab, because the capture did not open that tab. The `benefit-changed` state.
- Left out, because only the source has them: the drawing of a receipt that becomes an expense, and the blur on the filter bar.
