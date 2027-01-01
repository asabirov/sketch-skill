# Video player

Captured: 2026-12-31, recorded by the owner
Best for: a person watches one video on a page, and controls the play, the sound, the place in the video and the captions with the pointer or the keyboard.
Platforms: web
Row opens: no rows
Layer: part
Patterns: none
Related: `marketing/alternating-feature-bands` has a play button on a moving picture, and no other control. This pattern is one player with all its controls.

One frame in the shape of the picture, with the title at the top and the controls at the lower edge.

## States

- `paused`: the title is at the top left, and a link to the site of the video is at the top right. The controls are in one row at the lower edge. At the left are the play button, the sound button and the time, such as "0:00 / 2:45". At the right are the speed, the captions, the small player and the full screen. The full screen button has its word after its icon. A seek bar of 6 parts is below the row, one part for each chapter. Opens on: the page.
- `playing`: the play button shows the pause icon, and its tooltip says "Pause". The time goes on, and the seek bar fills from the left. Opens on: a click on the play button.
- `controls-hidden`: the row of controls and the seek bar are gone. The title and the link stay. Opens on: 3 s with no pointer move while the video plays, or the pointer leaves the frame.
- `hover`: the play button has a darker fill, and a tooltip above it says "Play". Opens on: the pointer on the play button.
- `empty`: the frame has no title and no link. 2 centred lines say that no video is available and that the video has not been added yet. Each control is off, and the time is "0:00 / 0:00". The source shows no empty state. Opens on: a page whose video is not added yet.
- `error`: one centred line says that the video could not load, with the button "Retry" below it. Each control is off, and the time has a dash in the place of the length. The link to the site stays. The source shows no error state. Opens on: a failed load of the video.
- `loading`: a turning mark and the words "Loading video" at the centre. Each control is off. The source shows no loading state. Opens on: the first load of the video, and "Retry" in the `error` state.
- `long-text`: the title is a long sentence. It goes to a second line at the left of the link, and the link keeps its place. The source shows no long title. Opens on: a video with a long title.
- `narrow`: the frame is 360 px wide. The row keeps the play button, the time and the full screen. The sound, the speed, the captions and the small player are gone, and the link shows only its icon. Opens on: a frame that is less than 520 px wide. The source drops the same 4 controls on a phone.
- `slow-network`: the video stops at 0:41. A turning mark and the word "Buffering" show at the centre. The controls stay, and the play button shows the pause icon. The source shows no such state. Opens on: a video that plays faster than it loads.
- `focus`: the play button has the focus outline of the kit, and the tooltip shows. The source shows no focus. Opens on: Tab to the play button.
- `pressed`: the play button has a darker fill and sits 1 px lower, and the tooltip shows. Opens on: a press on the play button.
- `captions`: one line of words on a dark fill is above the row of controls, at the centre. The captions button has a dark fill. The source shows the button and no open captions. Opens on: a click on the captions button.

## Transitions

- `paused` to `playing`, and back. Trigger: a click on the play button, or Space on it. Moves: the new icon fades in, in the place of the old icon (vp_swap, opacity). 100 ms, cubic-bezier(0.35, 0, 0.5, 1). estimated from a 10 fps recording, so the error is about 100 ms. The tooltip changes its word at once.
- `playing` to `controls-hidden`. Trigger: 3 s with no pointer move, or the pointer leaves the frame. Moves: the row of controls and the seek bar fade out (opacity). 300 ms, ease. estimated. The 3 s is the designer's choice. The recording shows that the controls go, and it does not show the wait.
- `controls-hidden` to `playing`. Trigger: a pointer move on the frame, a tap, or the focus in the frame. Moves: the controls fade in (opacity). 300 ms, ease. estimated.
- In `playing`. Trigger: time. Moves: the time and the seek bar change in each second, at once. 0 ms, none. estimated.
- `paused` to `captions`, and back. Trigger: a click on the captions button. Moves: the line shows and goes at once. 0 ms, none. estimated. The source shows no such change.
- `error` to `loading`. Trigger: the button "Retry". Moves: the mark shows at once. 0 ms, none. estimated. The source shows no such change.
- In `loading` and in `slow-network`. Trigger: time. Moves: the mark turns with the kit loop `sketch-spin`, 800 ms for one turn. It is no change between states, so `transitions.json` has no record for it.

## Hard cases

- Empty: the `empty` state. The frame keeps its shape, so the page does not jump when the video comes.
- Error: the `error` state. The link to the site stays, so the person can watch the video there.
- Loading: the `loading` state.
- Long text: the `long-text` state. The title never goes under the link.
- Narrow screen: the `narrow` state. The frame reads its own width, not the width of the screen.
- Slow network: the `slow-network` state. The controls stay in view while the video waits.
- Hover and focus: the `hover` and `focus` states. With the focus in the frame, the controls do not go.
- Keyboard: Tab goes through the controls from left to right. On the seek bar, the arrow keys move the place by 5 s, and Home and End go to the start and the end.
- Touch: a tap on the frame shows the controls for 3 s.
- Reduced motion: the controls show and go at once.
- Buttons with only an icon: each has an accessible name. The sound button and the captions button say their state with their name: "Mute" or "Unmute", and "Show captions" or "Hide captions".

## Notes

- The controls go while the video plays, so the picture is clear. They come back at the first move.
- The seek bar shows the chapters as parts of different lengths. The person sees how long each chapter is.
- The title and the link stay when the controls go.
- The frame shows the words "Video frame" in the place of the picture of the video.
- The sketch names the list of the speeds, the small player and the full screen in a toast. The recording does not show them.
- The words are sample content.
