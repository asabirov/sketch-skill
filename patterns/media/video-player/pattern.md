# Video player

Captured: 2026-12-31, recorded by the owner
Best for: a person watches one video on a page, and controls the play, the sound, the place in the video and the captions with the pointer or the keyboard.
Platforms: web
Row opens: no rows
Layer: part
Patterns: none
Related: `marketing/alternating-feature-bands` has a play button on a moving picture, and no other control. This pattern is one player with all its controls.

One frame in the shape of the picture, with the title at the top and the controls at the lower edge, over the picture. Each control gives its real result. Only the link to the site of the video ends in a toast, because it leaves the page. The player draws one tooltip for the whole frame, so two tooltips are never open.

## States

- `paused`: the title is at the top left, and a link to the site of the video is at the top right. The controls are in one row at the lower edge. At the left are the play button, the sound button and the time, such as "0:00 / 2:45". At the right are the speed, the captions, the small player and the full screen. The full screen button has its word after its icon. A seek bar of 6 parts is below the row, one part for each chapter. Opens on: the page, a click on the pause button, or a browser that blocks autoplay. The player never forces the sound, so a blocked autoplay is this state and shows no message.
- `playing`: the play button shows the pause icon, and its tooltip says "Pause". The time goes on, and the seek bar fills from the left. Opens on: a click on the play button, a click on the picture, or the key K.
- `controls-hidden`: the row of controls and the seek bar are gone. The title, the link and the caption line stay. The hidden controls take no click and no tap. Opens on: 3 s with no pointer move while the video plays, or the pointer leaves the frame.
- `hover`: the play button has a darker fill, and a tooltip above it says "Play". Every button with only an icon shows its name in a tooltip in the same way, and the link to the site shows its name when it has no words. Only one tooltip is open at a time, as "Tooltips" says. Opens on: the pointer on the play button.
- `empty`: the frame has no title and no link. 2 centred lines say that no video is available and that the video has not been added yet. Each control is off, the seek bar is gone, and the time is "0:00 / 0:00". The source shows no empty state. Opens on: a page whose video is not added yet.
- `error`: one centred line says that the video could not load, with the button "Retry" below it. Each control is off, the seek bar is gone, and the time has a dash in the place of the length. The link to the site stays. The source shows no error state. Opens on: a failed load of the video.
- `loading`: a turning mark and the words "Loading video" at the centre. Each control is off, and the seek bar is gone. The source shows no loading state. Opens on: the first load of the video, and "Retry" in the `error` state. When the video is ready, the player goes to `paused`.
- `long-text`: the title is a long sentence. It goes to a second line at the left of the link, and the link keeps its place. The source shows no long title. Opens on: a video with a long title.
- `narrow`: the frame is 360 px wide. The row keeps the play button, the time, the speed, the captions and the full screen. The full screen button shows only its icon. The sound and the small player are gone, and the link shows only its icon. The person sets the sound with the buttons of the phone. Opens on: a frame that is less than 520 px wide. The source drops the speed and the captions on a phone too. The designer keeps them, because the captions are an access need.
- `slow-network`: the video stops at 0:41. A turning mark and the word "Buffering" show at the centre. The controls stay, and the play button shows the pause icon. A click on the pause button stops the video, and the mark goes. The source shows no such state. Opens on: a video that plays faster than it loads.
- `focus`: the play button has the focus outline of the kit, and the tooltip shows. The source shows no focus. Opens on: Tab to the play button.
- `pressed`: the play button has a darker fill and sits 1 px lower, and the tooltip shows. Opens on: a press on the play button.
- `captions`: one line of words on a dark fill is above the row of controls, at the centre. The captions button has a dark fill. The source shows the button and no open captions. Opens on: a click on the captions button, or the key C. One button switches one track on and off. The player shows no list of languages, because the sample has one track.
- `ended`: the time is "2:45 / 2:45", the seek bar is full, and the play button shows the replay icon with the name "Replay". The controls stay in view. The source shows no end of the video. Opens on: the time that reaches the end, or the key End on the seek bar. A click on "Replay" starts the video again from 0:00. A click on the seek bar leaves the end and keeps the video paused at that place.
- `volume`: a slider of the volume is at the right of the sound button. The slider shows the level, 60 % in the sample, and the row moves by its width. A click on the sound button sets the level to 0, shows the icon with a cross, and changes the name to "Unmute". A second click gives back the old level. A level of 0 shows the same icon. The source shows no volume. Opens on: the pointer or the focus on the sound button, or the key M.
- `seek`: the bar grows from 6 px to 10 px, and a round mark shows at the pointer. A dark tooltip gives the chapter name and the time under it, such as "Salt flats" and "1:12". It follows the mark, and it sits above the row of controls, so it covers no control. A press and a move on the bar is a drag. The fill and the time in the row follow the pointer, and the video waits until the release. A tap and a drag by touch act in the same way, with no hover. The source shows no such state. Opens on: the pointer on the seek bar, the focus on it, or a press on it.
- `speed-list`: a list of 7 speeds opens at the speed button, in 2 rows of 4: 0.5×, 0.75×, 1×, 1.25×, 1.5×, 1.75× and 2×. It opens above the button, over the picture, when it fits in the frame. In a frame that is too low, it opens below the button. The button has no tooltip while the list is open. The current speed has a wash and bold words. A choice sets the speed, shows it on the button, and closes the list. The time then runs at that speed. The source shows no list. Opens on: a click on the speed button.
- `miniplayer`: the frame goes to the lower right corner of the window, 16 px from each edge. It keeps the shape 16:9. It is 320 px wide, and on a narrow window it is 64 % of the window width, never less than 240 px. The picture fills the frame, and the controls lie over it. While the video plays and the pointer is away, only the picture, its outline and a thin progress line on the lower edge show. On the pointer, on the focus and after a tap, and always while the video is paused, the controls show: the play or pause button at the centre, "Back to page" at the top left, "Close small player" at the top right, and the time at the lower left. The progress line only shows the place, and it takes no click. The title, the link, the captions, the volume, the speed and the seek bar are gone, and the arrow keys still move the place. A click on the picture plays or pauses. A double click on the picture, "Back to page" and the key I put the frame back. "Close small player" pauses the video and puts the frame back. The place of the frame on the page stays the same size, with a dashed outline. It keeps the title and the link to the site at the same places, and it says "Playing in the small player", or "Paused in the small player", with the button "Back to page" below. So the page does not jump, and the way back is in 2 places. "Back to page" keeps the play state. The source shows no small player. Opens on: a click on the small player button, or the key I. A narrow frame has no such button, so only the address opens this state there.
- `fullscreen`: the frame fills the window. The title and the link stay at the top, and the controls stay at the lower edge. The full screen button shows the exit icon and the words "Exit fullscreen". The picture keeps the shape 16:9 in the middle of the window, and a faint tint shows its edge. The sketch fills the window. A build uses the full screen of the browser. The source shows no full screen. Opens on: a click on the full screen button, a double click on the picture, or the key F. The key Escape or the exit button puts the frame back.

## Transitions

- `paused` to `playing`, and back. Trigger: a click on the play button, a click on the picture, Space on the button, or the key K. Moves: the new icon fades in, in the place of the old icon (vp_swap, opacity). 100 ms, cubic-bezier(0.35, 0, 0.5, 1). estimated from a 10 fps recording, so the error is about 100 ms. The tooltip changes its word at once.
- `playing` to `controls-hidden`. Trigger: 3 s with no pointer move, or the pointer leaves the frame. Moves: the row of controls and the seek bar fade out (opacity). 300 ms, ease. estimated. The 3 s is the designer's choice. The recording shows that the controls go, and it does not show the wait. The controls stay while the pointer is on them, while a list is open, and while the keyboard focus is on a control.
- `controls-hidden` to `playing`. Trigger: a pointer move on the frame, a tap, or the focus in the frame. Moves: the controls fade in (opacity). 300 ms, ease. estimated. A first tap by touch only shows the controls. It does not press a control.
- In `playing`. Trigger: time. Moves: the time and the seek bar change in each second, at once. 0 ms, none. estimated. The steps follow the speed.
- `paused` to `captions`, and back. Trigger: a click on the captions button, or the key C. Moves: the line shows and goes at once. 0 ms, none. estimated. The source shows no such change.
- `error` to `loading`. Trigger: the button "Retry". Moves: the mark shows at once. 0 ms, none. estimated. The source shows no such change.
- `loading` to `paused`. Trigger: the video is ready. Moves: the controls turn on after the wait. 1400 ms, none. estimated. The 1400 ms is the designer's choice, for the sketch only.
- `playing` to `ended`. Trigger: the time reaches the end. Moves: the replay icon fades in, in the place of the pause icon (vp_swap, opacity). 100 ms, cubic-bezier(0.35, 0, 0.5, 1). estimated.
- `paused` to `volume`, and back. Trigger: the pointer or the focus on the sound button. Moves: the slider opens to the right (width). 100 ms, cubic-bezier(0.35, 0, 0.5, 1). estimated.
- `playing` to `seek`, and back. Trigger: the pointer on the seek bar. Moves: the bar grows in height (height). 100 ms, cubic-bezier(0.35, 0, 0.5, 1). estimated. The mark and the tooltip show and go at once.
- `playing` to `speed-list`, and back. Trigger: a click on the speed button. Moves: the list fades in and out (opacity). 120 ms, cubic-bezier(0.23, 1, 0.32, 1). estimated from the kit menu.
- `playing` to `miniplayer`, and back. Trigger: a click on the small player button. Moves: the frame changes its place at once. 0 ms, none. estimated.
- In `miniplayer`, while the video plays. Trigger: 3 s with no pointer move, or the pointer leaves the frame. Moves: the buttons and the time fade out (opacity), and the picture and the progress line stay. 300 ms, ease. estimated. The pointer on the frame keeps the buttons in view.
- In `hover`, `focus` and `pressed`. Trigger: the pointer or the keyboard focus on a control. Moves: the tooltip shows and goes at once. 0 ms, none. estimated.
- `playing` to `fullscreen`, and back. Trigger: a click on the full screen button. Moves: the frame fills the window at once. 0 ms, none. estimated.
- In `loading` and in `slow-network`. Trigger: time. Moves: the mark turns with the kit loop `sketch-spin`, 800 ms for one turn. It is no change between states, so `transitions.json` has no record for it.

## Hard cases

- Empty: the `empty` state. The frame keeps its shape, so the page does not jump when the video comes.
- Error: the `error` state. The link to the site stays, so the person can watch the video there. "Retry" leads to `loading`, then to `paused`.
- Loading: the `loading` state.
- Long text: the `long-text` state. The title never goes under the link.
- Narrow screen: the `narrow` state. The frame reads its own width, not the width of the screen. The `volume` and `miniplayer` states show their controls only in a frame of 520 px or more.
- Slow network: the `slow-network` state. The controls stay in view while the video waits.
- End of the video: the `ended` state. The video never loops. The player shows no next video.
- Autoplay blocked: the `paused` state. The player shows no message. The person presses play.
- Hover and focus: the `hover` and `focus` states. With the keyboard focus in the frame, the controls do not go. After a click with the pointer, the controls go as usual.
- Keyboard: Tab goes through the controls from left to right, then the seek bar. On the seek bar, the arrow keys move the place by 5 s, and Home and End go to the start and the end. On the volume slider, the arrow keys move the level by 5 %, and Home and End give 0 and 100 %. With the focus in the frame, K and Space play and pause, M sets the sound, C sets the captions, F sets the full screen, I sets the small player, and the left and right arrows move by 5 s. Escape closes an open tooltip, then a list, then leaves the full screen.
- Touch: a tap on the frame shows the controls for 3 s. A tap on the picture while the controls show plays or pauses. A drag on the seek bar moves the place. The tooltip shows above the finger during the drag.
- Reduced motion: the controls, the slider and the bar change at once.
- Buttons with only an icon: each has an accessible name and a tooltip. The sound button, the captions button and the full screen button say their state with their name: "Mute" or "Unmute", "Show captions" or "Hide captions", and "Fullscreen" or "Exit fullscreen". The play button says "Play", "Pause" or "Replay".
- Tooltips: the player has one tooltip element. The pointer, the keyboard focus and a drag each name a control, and the latest one owns the tooltip. The pointer and the focus together show one tooltip, the one that came last. A press keeps the tooltip of the pressed button. A click leaves no tooltip from the focus, because the tooltip of the focus shows only with the focus ring. A control that opens a panel closes its tooltip, and no tooltip shows while the panel is open. Escape closes a tooltip. The tooltip sits above its control. If it would cover another control or leave the frame, it sits below, then at the side. Touch shows no tooltip. The player sets no native `title`.
- Touch targets: each control has a target of 44 px or more. The seek bar has a target of 44 px in height.

## Notes

- The controls go while the video plays, so the picture is clear. They come back at the first move.
- The seek bar shows the chapters as parts of different lengths. The person sees how long each chapter is.
- The title, the link and the caption line stay when the controls go.
- The picture of the sketch is a drawn coast with a sun, and it has no words. A build shows the picture of the video.
- A captions list with more than one language is not drawn. If a video has more tracks, the captions button opens a list in the shape of the speed list.
- The link to the site of the video is the only control that shows a toast, because it leaves the page.
- The words and the chapter names are sample content.
