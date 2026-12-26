# What's new card

Captured: 2026-12-18 and 2026-12-23, from 2 pictures of the owner
Best for: a product that people open each day, where the product tells them one time about one piece of news with a preview. The news is a new feature, and they try it, set it up or put it off. Or the news is a change that the product already made, and they accept it or turn it off.
Platforms: all
Row opens: no rows
Layer: part
Patterns: onboarding/coachmark-tip
Related: `onboarding/coachmark-tip` is the tip that this card can leave on the new control after "Preview it", when the check box "Highlight the new control" is on. The state preview-spotlight reuses its tip with the same markup and rules. `onboarding/feature-banner` is a box in the page of the feature that moves the content, and this card lies over a corner of each page and shows a moving preview. `notifications/updates-panel` is the list of all the news that a person opens, and this card comes one time without a request. `navigation/bottom-sheet` is a sheet that a person opens and drags, and the sheet of this card on a narrow screen has no drag. `notifications/update-available-card` is the other card of this family. It comes before an update, and this card comes after the update and shows what is new. The 2 cards have the same close button half outside a top corner. These 3 records tell a person about a feature: `notifications/whats-new-card` gives one piece of news one time and points at no control, `onboarding/coachmark-tip` points at one new control in the page until the person closes it, and `onboarding/tip-carousel` is a rail that stays and shows learning tips one after the other.

## States

The first picture of the owner shows the state `card`, in one frame. The second picture of the owner shows the state `default-change`, in one frame. The agent drew each other state.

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
- `default-change`: the card of a change that the product already made. The second picture of the owner shows this state. The card lies in the same corner as `card`. From the top, it has a round close button half outside its top right corner, a preview, a heading, one line of text, the filled button "Got it" and the button "Turn off auto-update" with a light fill. The 2 buttons start at the left edge, in this order. The preview is a list on the ground fill, and it does not move. Its top row has the fill of the page, a burst icon, the bold name "Latest model" and the filled mark "New". The 2 rows below it are placeholders: each has the same icon and one grey bar. The list fades out toward the bottom. The card has no "New in Shop desk" line and no thin line. Opens on: the first visit after the product changed a default, when the app is in view.
- `got-it-hover`: the fill of "Got it" is lighter. The source does not show this state. Opens on: the pointer on "Got it".
- `got-it-focus`: an outline goes around "Got it". The source does not show this state. Opens on: the Tab key.
- `turn-off-hover`: the fill of "Turn off auto-update" is darker. The source does not show this state. Opens on: the pointer on "Turn off auto-update".
- `turn-off-focus`: an outline goes around "Turn off auto-update". The source does not show this state. Opens on: the Tab key.
- `default-change-off`: the answer after "Turn off auto-update". The card is in the same place, and it is smaller. It has no preview. It has a check mark with the heading "Auto-update is off", the line "To turn it on again, open Settings, then Updates.", and the button "Undo" with the light fill. The close button stays at the top right corner. The card has no timer, so it stays until the person closes it. The focus is on "Undo". "Undo" turns the change on again and returns to `default-change`, with the focus on "Turn off auto-update". The pointer and the focus on "Undo" look the same as in `turn-off-hover` and `turn-off-focus`. The source does not show this state. Opens on: "Turn off auto-update" in `default-change` or `default-change-error`, after the product turned the setting off.
- `default-change-error`: the product did not turn the setting off. The card of `default-change` stays. One bold line, "Error: auto-update did not turn off.", is directly above the 2 buttons. "Turn off auto-update" stays for a second try. The source does not show this state. Opens on: "Turn off auto-update", when the change fails. In the sketch, this state opens only from its address, and the second try turns the setting off.
- `default-change-sheet`: the card of `default-change` on a narrow screen. It is the sheet of `narrow-sheet`. The close button is inside the top right corner, and the top row of the preview ends before it. In a wide window, the sketch draws this state in a frame with the width of a phone. The source does not show this state. Opens on: a screen that is narrower than 600 px.
- `try-it`: the card of a feature that has options. It is the card of `card` with a different feature. The preview shows Home with the row "Daily summary" at the top, the heading is "Get a daily summary", and the filled button is "Try it" with no arrow. The card has no check box "Highlight the new control". The pointer and the focus on "Not now" and "Try it" look the same as in `not-now-hover`, `not-now-focus`, `preview-hover` and `preview-focus`. The source does not show this state. The agent added it, because `try-it-options` needs a card to start from. Opens on: the first visit after a feature with options is new, and Back or Escape in `try-it-options`.
- `try-it-options`: drawn, not seen. The card grew in place into a bigger window. Its left edge and its bottom edge keep their place, and it is wider and taller. The options of the feature take the place of the preview and the text. From the top, the window has the close button half outside its top left corner, the heading "Set up the daily summary", the group "When" with 3 radio buttons, the group "What it shows" with 3 check boxes, a thin line, the text button "Back" and the filled button "Done". The choices that show first are the defaults of the product: "Each morning", "Requests that wait for you" and "Tasks". No choice applies before Done. The focus is on the heading. The page below the window stays in use. The source does not show this state. Opens on: "Try it" in `try-it`.
- `try-it-back-hover`: "Back" has a wash. The source does not show this state. Opens on: the pointer on "Back".
- `try-it-back-focus`: an outline goes around "Back". The source does not show this state. Opens on: the Tab key.
- `try-it-done-hover`: the fill of "Done" is lighter. The source does not show this state. Opens on: the pointer on "Done".
- `try-it-done-focus`: an outline goes around "Done". The source does not show this state. Opens on: the Tab key.
- `try-it-option-hover`: the row "Each evening, for the next day" has a wash from the left edge to the right edge of the list. A row with a check box looks the same. The source does not show this state. Opens on: the pointer on the row of an option.
- `try-it-option-focus`: an outline goes around the radio button of "Each morning". A check box looks the same. The source does not show this state. Opens on: the Tab key, and the arrow keys in a group of radio buttons.
- `try-it-long`: the group "What it shows" has 10 check boxes. The window is as tall as the app allows, and not taller than 520 px. The list scrolls between the heading and the thin line. The heading, "Back" and "Done" stay in view. The source does not show this state. Opens on: a feature with more options than the window can show.
- `try-it-error`: Done did not save. The window stays open with the choices of the person: "Each evening, for the next day", and "Meetings" is on. One bold line, "Error: the summary did not save. Try again.", is directly above "Back" and "Done". "Done" tries again. The source does not show this state. Opens on: "Done", when the save fails. In the sketch, this state opens only from its address, and the second try saves.
- `try-it-saved`: the answer after Done. The window shrank in place into a small card. The card has a check mark with the heading "The daily summary is on", the line "To change it, open Settings, then Home.", and the close button. It has no timer, so it stays until the person closes it. The focus is on the close button. The source does not show this state. Opens on: "Done" in `try-it-options`, `try-it-long` or `try-it-error`, after the product saved the choices.
- `try-it-options-sheet`: the window of `try-it-options` on a narrow screen. It is a sheet at the bottom edge, as wide as the screen, and taller than the sheet of the card. The close button is inside the top left corner, and the heading starts after it. In a wide window, the sketch draws this state in a frame with the width of a phone. The source does not show this state. Opens on: "Try it" on a screen that is narrower than 600 px.

## Transitions

Each source is one picture, so the agent read no transition. Each value is a default of the kit or the designer's choice.

- The app to `card`. Trigger: the first visit after the feature is new. Moves: the card fades in and comes up 8 px (opacity, transform). 300 ms after 600 ms, cubic-bezier(0, 0, 0.2, 1). estimated. The wait lets the app come into view first.
- In `card`, the loop of the preview. Trigger: the card is in place. Moves: frame 2 covers frame 1 and goes again (opacity). One round takes 4000 ms, linear, without end. estimated. Each frame shows for 1760 ms, and each change takes 240 ms. The dot on the bell sends out a ring (box-shadow). 1600 ms, ease-out, without end. estimated. On the card that comes in, the two start after 900 ms.
- `card` to `preview-spotlight`. Trigger: a click on "Preview it" with the check box "Highlight the new control" on. Moves: the card fades and goes down 24 px (opacity, translate). 120 ms, cubic-bezier(0.23, 1, 0.32, 1). estimated. Then the page of the feature takes the place of the page, and the tip shows on the new control. 0 ms, none. estimated. `transitions.json` has no line for the tip, as in `onboarding/coachmark-tip`.
- `card` to `preview-plain`. Trigger: a click on "Preview it" with the check box "Highlight the new control" off. Moves: the card fades and goes down 24 px (opacity, translate), the same motion as the line before. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). estimated. Then the page of the feature takes the place of the page, and no tip shows. 0 ms, none. estimated.
- `card` to `closed`. Trigger: the close button, "Not now", or Escape. Moves: the card leaves with the motion of the line before. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). estimated. `transitions.json` holds this motion with the labels `preview-spotlight` and `preview-plain`.
- `steps` to `steps-2` and `steps-3`, and back. Trigger: Next or Back. Moves: the media, the heading, the text, the count and the dots change at once. 0 ms, none. estimated.
- `try-it` to `try-it-options`. Trigger: a click on "Try it". Moves: the card grows in place to the size of the window, and its left edge and its bottom edge keep their place (width, height). In the same time, the preview and the text fade out, and the options fade in (opacity). 300 ms, cubic-bezier(0, 0, 0.2, 1). estimated. These are the values of the layout motion of the kit.
- `try-it-options` to `try-it`. Trigger: a click on "Back", or Escape. Moves: the window shrinks in place to the size of the card (width, height), the options fade out, and the preview and the text fade in (opacity). 300 ms, cubic-bezier(0, 0, 0.2, 1). estimated. The window keeps the choices for the next "Try it".
- `try-it-options` to `try-it-saved`. Trigger: a click on "Done", after the product saved the choices. Moves: the window shrinks in place to the small card (width, height), the options fade out, and the answer fades in (opacity). 300 ms, cubic-bezier(0, 0, 0.2, 1). estimated. `try-it-long` and `try-it-error` use the same motion.
- `default-change` to `default-change-off`. Trigger: a click on "Turn off auto-update", after the product turned the setting off. Moves: the card shrinks in place to the small card (height), the preview and the text fade out, and the answer fades in (opacity). 300 ms, cubic-bezier(0, 0, 0.2, 1). estimated. `transitions.json` also has a line for the width. The width changes only in a short and wide window, where the card of the change is wider.
- `default-change-off` to `default-change`. Trigger: a click on "Undo". Moves: the card grows in place to its first size (height), the answer fades out, and the preview and the text fade in (opacity). 300 ms, cubic-bezier(0, 0, 0.2, 1). estimated.
- `default-change`, `default-change-off`, `try-it`, `try-it-options` and `try-it-saved` to `closed`. Trigger: the close button, "Got it", "Not now", or Escape in a card. Moves: the card leaves with the motion of `card` to `closed`. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). estimated.
- `default-change` to `default-change-error`, and `try-it-options` to `try-it-error`. Moves: the line of error shows at once, and the card grows by the height of that line. 0 ms, none. estimated.
- The app to `default-change` and to `try-it`. Trigger: the first visit after the news is new. Moves: the same motion as the app to `card`. 300 ms after 600 ms, cubic-bezier(0, 0, 0.2, 1). estimated. The sketch opens these 2 states from their address, so it does not show this motion.
- `card` to each hover state and each focus state. Moves: the fill, the wash and the outline show at once. 0 ms, none. estimated.
- With reduced motion, the card comes and goes at once, one card changes into the next card at once, the preview shows frame 1, and the dot on the bell is still.
- A state that opens from its address has no motion on the card. Its loop plays.
- In the sketch, no motion joins a state in the frame of a phone and a state in the wide window, because their cards are in different places.

## Hard cases

- Narrow screen: the card is a sheet at the bottom edge, as `narrow-sheet` shows. The card of a change and the window of options are sheets too, as `default-change-sheet` and `try-it-options-sheet` show. The small card of an answer is a sheet of the same kind.
- Short and wide window, such as a phone on its side: the media is at the left of the text, so the card is less tall. In the window of options, the 2 groups lie side by side.
- Long text: the text scrolls inside the card, as `long-text` shows. The media and the buttons keep their size.
- Slow network: the still picture shows first, as `media-loading` shows. The card does not wait.
- Preview that fails: the still picture stays, as `media-error` shows.
- Reduced motion: the preview is the still picture of `media-still`, and the dot on the bell does not pulse.
- Keyboard: the card does not take the focus when it comes, because the person did not ask for it. The card is the last part in the order of the Tab key. Escape closes the card while the focus is in it. After the card is gone, the focus goes to a part that stays: the content of the page, or the new control.
- A click while the card leaves: the card takes no click during its motion, so the action runs one time.
- Page below the card: the page scrolls below the card, and the card keeps its place. The card covers a part of the navigation in a short window, and the close button gives that part back.
- Person who opens the feature without the card: the card closes, because the news is old for this person. The sketch does not draw this. Each link of its navigation shows a sample message.
- Change that fails: the card stays and says so in one line above the buttons, as `default-change-error` shows. The person tries again or keeps the change with "Got it".
- Save that fails: the window stays open with the choices, as `try-it-error` shows. The person loses no choice.
- Slow change or slow save: the button that the person clicked shows a busy mark and takes no second click, and the other controls stay in use. When the answer comes, the next state opens. The sketch does not draw this, because its changes are immediate.
- Long list of options: the list scrolls inside the window, as `try-it-long` shows. The heading and the buttons keep their place.
- Options that the person changed, then Back: the window keeps the choices, and the next "Try it" shows them. Nothing is saved. The close button of the window closes the news and saves nothing too.
- Keyboard in the window of options: the focus goes to the heading when the window opens, because the person asked for it. The arrow keys move in a group of radio buttons, and Space changes a check box. Escape does the same as "Back". After "Back", the focus is on "Try it". After "Done", the focus is on the close button of the answer.
- Keyboard in the card of a change: after "Turn off auto-update", the focus is on "Undo". After "Undo", the focus is on "Turn off auto-update".
- A click while one card changes into the next: the controls of the next card take the click at once. The change starts again from the size that the card has at that moment.
- Person who turned the setting off, then closes the answer: the setting stays off. The line in the answer says where to turn it on again.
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
- A change that the product already made needs a different weight of the 2 actions. "Got it" is filled, because the change is already on and the person only confirms it. "Turn off auto-update" has a light fill and not only text, because the way back must be easy to see. Its name says what it turns off.
- The answer after "Turn off auto-update" has "Undo" and the place of the setting. So the person can correct a wrong click now, and can find the setting later.
- The window of options grows from the card and keeps its corner. So the person sees that the options belong to the news, and the page below stays in use.
- The options are radio buttons and check boxes, and not switches. A switch says that the change applies at once, and here no choice applies before "Done". If a product applies each choice at once, it can use switches, and then "Done" only closes the window.
- "Back" does not save and does not lose the choices. "Done" is the one control that saves.
- The 2 answers are small cards in the same corner, and not toasts. They stay until the person closes them, because "Undo" and the place of the setting need time to read. They have no preview, because an answer is not news.
- Each line of error starts with "Error:" and lies directly above the buttons that it is about.
- The source has no sound, and this record has no sound.
- The second picture has 2 greys, a white row and a dark fill. These marks of the kit stand for its parts:
  - The light grey ground of the preview is the flat ground fill of the kit.
  - The white top row is a row with the fill of the page and a thin border.
  - The icon of the source is a burst of 8 rays.
  - The dark "New" pill is the filled mark of the kit.
  - The 2 grey rows are the placeholder bar of the kit, and the fade toward the bottom is a fade of the whole list.
  - The light grey button is the button of the kit with the wash fill.
- The body text of `default-change` is one line, as in the source, and its words are a sample.
- The small line at the top of the media in `media-still`, `media-loading` and `media-error` names the state for the reader of the sketch. A product does not show this line.
- Drawn by the agent, with the reason: each state but `card` and `default-change`, because each source is one picture. The feature "Daily summary", its options and its 2 answers, because no source shows a feature with options. Frame 2 of the loop, because one picture shows one frame. The page of the feature and the 2 other features of `steps`, because the picture shows one feature. The name "Shop desk" and each word of the sketch are samples.
- Not in this record, by the choice of the owner: a paused preview with a play button, a dot on a news entry of the navigation, and a card with no media.
- Left out, because only the source has them: the colours, the shadow, and the icons of the small copy of the app.
