# Split explainer dialog

Captured: 2026-12-01, recorded by an agent
Best for: a page with one rule or one number that people often do not understand, where a short explanation with the values of this account and a picture helps, and the person stays on the page.
Platforms: all
Row opens: no rows
Patterns: none
Related: `analytics/usage-overview` is a page that opens this dialog from the words "How limits work". `onboarding/coachmark-tip` explains one part of a screen in a small tip, without a picture. `onboarding/feature-intro-steps` explains a full feature on its own page. `settings/settings` is a large dialog with its own side list, for many settings.

## States

- `page`: the head of the page has a text button with an information glyph and the words "How limits work". Opens on: the page.
- `dialog-open`: a wide dialog with 2 halves and no gap between them. The left half has a title, 2 lines of text, 4 facts in 2 columns with a small label above each value, and one filled button "Got it". The right half is a picture from edge to edge. A round close button lies over the top right corner of the picture. The page behind the dialog is pale. Opens on: the text button.

## Transitions

- The capture read no transition for this dialog.

## Hard cases

- Narrow screen: the picture is gone, the text takes the full width, and the close button stays at the top right corner.
- Long title: the title breaks before the close button.
- Fact that the account does not have yet: show a dash in its place, and keep the label.
- More than 4 facts: this dialog is for a short answer. Put a long explanation on a help page and link to it.
- Keyboard: the Escape key closes the dialog, and the focus goes back to the text button.

## Notes

- The usual name of this layout is a split dialog, or a 2-pane modal with a picture half.
- The explanation uses the values of this account: its limit, its schedule and its next date. The person does not translate a general rule into their own case.
- The picture half makes the dialog wide and calm. The text half stays as narrow as a column of text that reads well.
- The dialog asks for no decision. Its one button says "Got it" and closes it.
- The page stays behind the dialog, so the person keeps their place.
- The text button that opens it is a text button with no border and no fill. It is help, not a main action.
- Drawn by the agent, with the reason: no state. The picture is a placeholder, because the art belongs to the source. The amounts and the dates are samples.
- Left out, because only the source has them: the drawing in the picture half and its colours.
