# Feature banner

Captured: 2026-12-01, recorded by an agent
Best for: a page that people open each day, where the product tells them one time about a new feature of this page, and they start it or close the news.
Platforms: all
Row opens: no rows
Patterns: none
Related: `onboarding/coachmark-tip` points at one new part of a screen, and this banner presents a feature with its own action. `onboarding/feature-intro-steps` and `onboarding/feature-intro-benefits` take the full page before the first use. `notifications/updates-panel` lists all the news below the bell.

## States

- `banner`: one framed box between the title of the page and its content. The left part has a heading, 2 lines of text and one filled button. The right part is a picture of the feature. The close button is at the top right corner of the box. Opens on: the first visits to the page after the feature is new.
- `closed`: the box is gone, and the content of the page starts below the title. The "Create card" button of the title stays, so the feature is one click away. The source has a close button, but the capture did not click it. The sketch draws this state. Opens on: the close button.

## Transitions

The capture did not click the close button, so it read no transition. Each value is the designer's choice.

- `banner` to `closed`. Trigger: a click on the close button. The motion is one fold, in 2 parts.
  - The inside of the box fades: the text, the button, the picture and the close button (opacity). 100 ms, cubic-bezier(0.4, 0, 1, 1). estimated.
  - The empty box closes from its bottom edge up to its top edge (height), and the content of the page moves up with that edge. 300 ms after 60 ms, cubic-bezier(0, 0, 0.2, 1). estimated. The frame of the box fades in the last 30% of that time (opacity).
- The full motion takes 360 ms. The content moves up one time and stops in its last place, so the page has no jump at the end.
- With reduced motion, the box goes at once, and the content is in its new place at once.
- A state that opens from its address has no motion.

## Hard cases

- Narrow screen: the picture is gone, and the text takes the full width. The box is taller, and the fold takes the same 360 ms.
- A click during the motion: the box takes no click while it moves, so the close runs one time.
- No button for the feature outside the box: the fold is the same. The news list of the product keeps the feature.
- Long heading: the heading breaks before the close button and does not go below it.
- Person who closed the banner: the banner does not come back on the next visit. The sketch does not keep this between 2 visits.
- 2 new features on one page: show one banner. The news list of the product holds the other.
- Person who already uses the feature: the banner does not show.

## Notes

- The banner sits in the page where the feature is used, so the news comes at the moment when it can help.
- It has one action, and that action starts the feature. It has no "Learn more" beside it.
- The heading names the feature, and the text gives one reason in plain words.
- The close button gives the room back to the page. This is the one action that moves the content, and it moves it up one time.
- An earlier sketch sent the box into the "Create card" button of the title, and that button grew for a moment. The owner found this motion odd. The fold is the motion that a person knows from a closed panel: the words go first, then the box gives its room back, and the content follows the edge of the box. The content never moves alone, so the cause of the move is in view.
- The banner has the frame of a panel and no fill, so it does not look like an error or a warning.
- Drawn by the agent, with the reason: the state `closed`, because the capture did not click the close button. The focus goes to the content after the close, because the button that had the focus is gone. The words of the banner are samples.
- Left out, because only the source has them: the drawing of the feature and the colours of the box.
