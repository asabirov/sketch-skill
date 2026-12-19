# What's new card

Captured: 2026-12-18, from 1 picture of the owner
Best for: a product that people open each day, where the product tells them one time about one new feature with a moving preview, and they try the feature or put the news off.
Platforms: all
Row opens: no rows
Layer: part
Patterns: onboarding/coachmark-tip
Related: `onboarding/coachmark-tip` is the tip that this card can leave on the new control after "Preview it", when the check box "Highlight the new control" is on. The state preview-spotlight reuses its tip with the same markup and rules. `onboarding/feature-banner` is a box in the page of the feature that moves the content, and this card lies over a corner of each page and shows a moving preview. `notifications/updates-panel` is the list of all the news that a person opens, and this card comes one time without a request. `navigation/bottom-sheet` is a sheet that a person opens and drags, and the sheet of this card on a narrow screen has no drag.

## States

The picture of the owner shows only the state `card`, in one frame. The agent drew each other state.

- `card`: the card lies over the lower left corner of the app, and the page below it stays in use. From the top, the card has a round close button half outside its top left corner, a media area, a thin line, a small mark with the bold line "New in Shop desk", a heading, 2 lines of text, the text button "Not now" and the filled button "Preview it" with an arrow. The media area holds a small copy of the app: a rail of icons with a dot that pulses on the bell, and the list "Activity" with the count "2 need you". Each row of the list has a status dot, a title and one detail line. The bottom edge of the media cuts the third row. The media plays a loop of 2 frames. In frame 2, a third request is at the top of the list, and the count is "3 need you". The picture shows frame 1, and the agent drew frame 2. Above the buttons, a check box "Highlight the new control" is on, and it turns the tip that follows "Preview it" on and off. Opens on: the first visit after the feature is new, when the app is in view.
- `close-hover`: the close button has a darker fill. The source does not show this state. Opens on: the pointer on the close button.
- `close-focus`: an outline goes around the close button. The source does not show this state. Opens on: the Tab key.
- `not-now-hover`: "Not now" has a wash. The source does not show this state. Opens on: the pointer on "Not now".
- `not-now-focus`: an outline goes around "Not now". The source does not show this state. Opens on: the Tab key.
- `preview-hover`: the fill of "Preview it" is lighter. The source does not show this state. Opens on: the pointer on "Preview it".
- `preview-focus`: an outline goes around "Preview it". The source does not show this state. Opens on: the Tab key.
- `media-still`: the media shows frame 1 and does not move. The dot on the bell has a still ring. The source does not show this state. Opens on: a person who asks for reduced motion, or a feature that has a picture and no preview.
- `media-loading`: the card comes with the still picture and does not wait for the preview. The media has no spinner and no grey box. When the preview is ready, the loop starts in the same place. The source does not show this state. Opens on: the card comes before the preview is ready, such as on a slow network.
- `media-error`: the preview did not load, and the still picture stays. The card shows no error text and no retry button, because the news is not a task of the person. The source does not show this state. Opens on: a load of the preview that fails.
- `long-text`: the heading has 2 lines, and the text has 8 lines. The card grows up. When the card is as tall as the window allows, the text scrolls between the media and the buttons, and the buttons stay in view. The source does not show this state. Opens on: a feature with longer words, such as in a different language.
- `steps`: the card of 3 new features, at the first feature. The right end of the "New in Shop desk" line has "1 of 3". The bottom row has a Back button with an arrow, 3 dots, a Next button with an arrow, and "Preview it". The first dot is filled, and Back is off. The card has no "Not now", because the close button does the same. The source does not show this state. Opens on: the first visit after 2 or more features are new.
- `steps-2`: the second feature. The media, the heading and the text are different, the line has "2 of 3", and the second dot is filled. Back and Next are on. The card keeps its size. The source does not show this state. Opens on: Next in `steps`, or Back in `steps-3`.
- `steps-3`: the third feature. The line has "3 of 3", the third dot is filled, and Next is off. The source does not show this state. Opens on: Next in `steps-2`.
- `next-hover`: the Next button has a wash, at the first feature. The source does not show this state. Opens on: the pointer on Next.
- `next-focus`: an outline goes around the Next button, at the first feature. The source does not show this state. Opens on: the Tab key.
- `back-hover`: the Back button has a wash, at the second feature. The source does not show this state. Opens on: the pointer on Back.
- `back-focus`: an outline goes around the Back button, at the second feature. The source does not show this state. Opens on: the Tab key.
- `narrow-sheet`: the card is a sheet at the bottom edge of a narrow screen, as wide as the screen. The close button is inside the top left corner of the sheet. The sheet has no shade behind it, no handle and no drag, and the page above it stays in use. The sheet covers the tab bar of the app. In a wide window, the sketch draws this state in a frame with the width of a phone. The source does not show this state. Opens on: a screen that is narrower than 600 px.
- `preview-spotlight`: the card is gone. The app shows the page of the feature. The tip of `onboarding/coachmark-tip` points at the control of the feature in the main navigation. The tip is a filled box with the bold title "Your requests are here", one sentence and a close button. A line with a dot goes from the tip to the control. The focus is on that control. The close button of the tip takes the tip away, and the focus stays on the control. The source does not show this state. Opens on: "Preview it" with the check box "Highlight the new control" on.
- `preview-plain`: the card is gone. The app shows the page of the feature, and no tip is on the new control. The focus is on the control of the feature in the main navigation. The source does not show this state. Opens on: "Preview it" with the check box "Highlight the new control" off.
- `closed`: the card is gone, and the app is the same as before. The focus is on the content of the page. The source does not show this state. Opens on: the close button, "Not now", or Escape while the focus is in the card.

## Transitions

The source is one picture, so the agent read no transition. Each value is a default of the kit or the designer's choice.

- The app to `card`. Trigger: the first visit after the feature is new. Moves: the card fades in and comes up 8 px (opacity, transform). 300 ms after 600 ms, cubic-bezier(0, 0, 0.2, 1). estimated. The wait lets the app come into view first.
- In `card`, the loop of the preview. Trigger: the card is in place. Moves: frame 2 covers frame 1 and goes again (opacity). One round takes 4000 ms, linear, without end. estimated. Each frame shows for 1760 ms, and each change takes 240 ms. The dot on the bell sends out a ring (box-shadow). 1600 ms, ease-out, without end. estimated. On the card that comes in, the two start after 900 ms.
- `card` to `preview-spotlight`. Trigger: a click on "Preview it" with the check box "Highlight the new control" on. Moves: the card fades and goes down 24 px (opacity, translate). 120 ms, cubic-bezier(0.23, 1, 0.32, 1). estimated. Then the page of the feature takes the place of the page, and the tip shows on the new control. 0 ms, none. estimated. `transitions.json` has no line for the tip, as in `onboarding/coachmark-tip`.
- `card` to `preview-plain`. Trigger: a click on "Preview it" with the check box "Highlight the new control" off. Moves: the card fades and goes down 24 px (opacity, translate), the same motion as the line before. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). estimated. Then the page of the feature takes the place of the page, and no tip shows. 0 ms, none. estimated.
- `card` to `closed`. Trigger: the close button, "Not now", or Escape. Moves: the card leaves with the motion of the line before. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). estimated. `transitions.json` holds this motion with the labels `preview-spotlight` and `preview-plain`.
- `steps` to `steps-2` and `steps-3`, and back. Trigger: Next or Back. Moves: the media, the heading, the text, the count and the dots change at once. 0 ms, none. estimated.
- `card` to each hover state and each focus state. Moves: the fill, the wash and the outline show at once. 0 ms, none. estimated.
- With reduced motion, the card comes and goes at once, the preview shows frame 1, and the dot on the bell is still.
- A state that opens from its address has no motion on the card. Its loop plays.

## Hard cases

- Narrow screen: the card is a sheet at the bottom edge, as `narrow-sheet` shows.
- Short and wide window, such as a phone on its side: the media is at the left of the text, so the card is less tall.
- Long text: the text scrolls inside the card, as `long-text` shows. The media and the buttons keep their size.
- Slow network: the still picture shows first, as `media-loading` shows. The card does not wait.
- Preview that fails: the still picture stays, as `media-error` shows.
- Reduced motion: the preview is the still picture of `media-still`, and the dot on the bell does not pulse.
- Keyboard: the card does not take the focus when it comes, because the person did not ask for it. The card is the last part in the order of the Tab key. Escape closes the card while the focus is in it. After the card is gone, the focus goes to a part that stays: the content of the page, or the new control.
- A click while the card leaves: the card takes no click during its motion, so the action runs one time.
- Page below the card: the page scrolls below the card, and the card keeps its place. The card covers a part of the navigation in a short window, and the close button gives that part back.
- Person who opens the feature without the card: the card closes, because the news is old for this person. The sketch does not draw this. Each link of its navigation shows a sample message.
- 2 or more new features: one card shows them one after the other, as `steps` shows. The app does not show 2 cards.
- "Preview it" at the second or third feature: the page of that feature opens, with the tip on its control when the check box is on. The sketch shows a sample message for these 2 features.
- Person who closed the card: the card does not come back on the next visit. The sketch does not keep this between 2 visits.
- Touch screen: no pointer rests on a control, so no control has a hover look.

## Notes

- The card shows the feature in motion before the person decides. So "Preview it" is not a blind step.
- The card lies in a corner, has no shade behind it and takes no focus. The person can go on with the work and answer later.
- The 2 actions have different weight. The filled button tries the feature, and the text button puts the news off. The close button does the same as "Not now".
- After "Preview it", the tip shows where the feature is when the check box is on. The card is gone at that moment, so the tip is the one mark on the screen. The owner chose the library tip in place of a ring with no words.
- Turn the highlight on when the new control is hard to find, such as a first feature or a control that moved; turn it off when the page of the feature already shows the new part.
- The line "New in Shop desk" tells the person that the product speaks, and not a person of their team.
- The kit has one ink. The source has colours. These marks of the kit stand for them:
  - The soft colours of the media area are the flat ground fill of the kit.
  - The accent colour of the small mark and of the "New in" line is the bold weight.
  - The 2 colours of the status dots are a filled dot and a hollow dot. A filled dot is a request that waits for the person, and a hollow dot is a done one. In the page of the feature, the words "Needs you" and "Done" say the same.
  - The coloured dot that pulses on the bell is an ink dot with a thin ring.
  - The dark button is the filled button of the kit.
  - The shadow of the card is the outline of the kit with the fill of the page.
- The small line at the top of the media in `media-still`, `media-loading` and `media-error` names the state for the reader of the sketch. A product does not show this line.
- Drawn by the agent, with the reason: each state but `card`, because the source is one picture. Frame 2 of the loop, because one picture shows one frame. The page of the feature and the 2 other features of `steps`, because the picture shows one feature. The name "Shop desk" and each word of the sketch are samples.
- Not in this record, by the choice of the owner: a paused preview with a play button, a dot on a news entry of the navigation, and a card with no media.
- Left out, because only the source has them: the colours, the shadow, and the icons of the small copy of the app.
