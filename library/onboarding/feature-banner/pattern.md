# Feature banner

Captured: 2026-12-01, recorded by an agent
Best for: a page that people open each day, where the product tells them one time about a new feature of this page, and they start it or close the news.
Row opens: no rows
Related: `onboarding/coachmark-tip` points at one new part of a screen, and this banner presents a feature with its own action. `onboarding/feature-intro-steps` and `onboarding/feature-intro-benefits` take the full page before the first use. `notifications/updates-panel` lists all the news below the bell. `data/list-with-pane` is a page with this banner.

## States

- `banner`: one framed box between the title of the page and its content. The left part has a heading, 2 lines of text and one filled button. The right part is a picture of the feature. The close button is at the top right corner of the box. Opens on: the first visits to the page after the feature is new.
- `closed`: the box is gone, and the content of the page starts below the title. The source has a close button, but the capture did not click it. The sketch draws this state. Opens on: the close button.

## Transitions

- The capture read no transition for this banner.

## Hard cases

- Narrow screen: the picture is gone, and the text takes the full width.
- Long heading: the heading breaks before the close button and does not go below it.
- Person who closed the banner: the banner does not come back on the next visit. The sketch does not keep this between 2 visits.
- 2 new features on one page: show one banner. The news list of the product holds the other.
- Person who already uses the feature: the banner does not show.

## Notes

- The banner sits in the page where the feature is used, so the news comes at the moment when it can help.
- It has one action, and that action starts the feature. It has no "Learn more" beside it.
- The heading names the feature, and the text gives one reason in plain words.
- The close button gives the room back to the page. This is the one action that moves the content, and it moves it up one time.
- The banner has the frame of a panel and no fill, so it does not look like an error or a warning.
- Drawn by the agent, with the reason: the state `closed`, because the capture did not click the close button. The focus goes to the content after the close, because the button that had the focus is gone. The words of the banner are samples.
- Left out, because only the source has them: the drawing of the feature and the colours of the box.
