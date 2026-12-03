# Feature banner

Captured: 2026-12-01, recorded by an agent
Best for: a page that people open each day, where the product tells them one time about a new feature of this page, and they start it or close the news.
Row opens: no rows
Related: `onboarding/coachmark-tip` points at one new part of a screen, and this banner presents a feature with its own action. `onboarding/feature-intro-steps` and `onboarding/feature-intro-benefits` take the full page before the first use. `notifications/updates-panel` lists all the news below the bell. `data/list-with-pane` is a page with this banner.

## States

- `banner`: one framed box between the title of the page and its content. The left part has a heading, 2 lines of text and one filled button. The right part is a picture of the feature. The close button is at the top right corner of the box. Opens on: the first visits to the page after the feature is new.
- `closed`: the box is gone, and the content of the page starts below the title. The "Create card" button of the title stays, so the feature is one click away. The source has a close button, but the capture did not click it. The sketch draws this state. Opens on: the close button.

## Transitions

The capture did not click the close button, so it read no transition. Each value is the designer's choice.

- `banner` to `closed`. Trigger: a click on the close button. The motion has 3 parts, and it shows where the feature stays.
  - The box gets small and goes into the "Create card" button of the title (transform). 360 ms, cubic-bezier(0.4, 0, 1, 1). estimated. It keeps its full ink for the first 60% of the time, then it fades (opacity).
  - The content of the page moves up into the room of the box (transform). 320 ms after 140 ms, cubic-bezier(0.23, 1, 0.32, 1). estimated.
  - The button of the title grows to 112% and back, as the box arrives (transform). 240 ms after 320 ms, ease-out. estimated.
- The full motion takes 560 ms, and no part is longer than 500 ms. The layout changes one time, at the end of the move of the content.
- With reduced motion, the box goes at once, and the content is in its new place at once.
- A state that opens from its address has no motion.

## Hard cases

- Narrow screen: the picture is gone, and the text takes the full width. The box goes into the same button of the title, which is directly above it.
- A click during the motion: the box takes no click while it moves, so the close runs one time.
- No button for the feature outside the box: the box has no place to go to. Then it gets small into its own close button and fades.
- Long heading: the heading breaks before the close button and does not go below it.
- Person who closed the banner: the banner does not come back on the next visit. The sketch does not keep this between 2 visits.
- 2 new features on one page: show one banner. The news list of the product holds the other.
- Person who already uses the feature: the banner does not show.

## Notes

- The banner sits in the page where the feature is used, so the news comes at the moment when it can help.
- It has one action, and that action starts the feature. It has no "Learn more" beside it.
- The heading names the feature, and the text gives one reason in plain words.
- The close button gives the room back to the page. This is the one action that moves the content, and it moves it up one time.
- The owner asked for a stronger close motion. A person sees this motion one time for each feature, so it can be strong. It is not decoration: it answers "where do I find this later?", because the box goes into the button that starts the feature.
- The banner has the frame of a panel and no fill, so it does not look like an error or a warning.
- Drawn by the agent, with the reason: the state `closed`, because the capture did not click the close button. The focus goes to the content after the close, because the button that had the focus is gone. The words of the banner are samples.
- Left out, because only the source has them: the drawing of the feature and the colours of the box.
