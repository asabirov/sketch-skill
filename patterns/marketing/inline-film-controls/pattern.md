# Inline film controls

Captured: 2026-12-01, recorded by an agent
Best for: a visitor of a public page watches a short film that starts alone with no sound, and controls it with 2 buttons.
Platforms: web
Row opens: no rows. The film is one part, and it holds no records.
Patterns: none
Related: `marketing/alternating-feature-bands` has a play button on a moving picture. `marketing/scene-hero` has a still picture behind the title. `communication/message-box` is a different set of round buttons on a part.

One wide film is below the title of the page. 2 round buttons on its lower left corner control the film and its sound.

## States

- `playing`: the title of the page in the middle, on 3 lines. One wide film follows, with round corners. 2 round buttons are on its lower left corner, side by side. The first button shows a pause sign. The second button shows a speaker with a line through it, because the sound is off. The words of the speaker are on the film, in the middle of its lower edge. Opens on: page load, or the first button while the film is stopped.
- `paused`: the film is stopped on one frame. The first button shows a play sign. The words stay on the film. Opens on: the first button while the film plays.
- `sound-on`: the second button shows a speaker with waves. The film is stopped, as in the picture of the source. Opens on: the second button while the sound is off.

## Transitions

- Each button changes its sign at once. `transitions.json` is empty.
- In the source, the wash of a button changes over 300 ms when the pointer is on it. measured. The sketch does not draw this.

## Hard cases

- No layout shift: the film has a fixed ratio. The 2 buttons keep their place and their size in each state.
- The 2 buttons work alone. The sound button does not start the film, and the play button does not change the sound.
- Start with no sound: a browser does not let a film start alone with sound. The film starts with the sound off.
- The sketch writes the state of the film in the film box, such as "Film: stopped, no sound". The source has no such words. The agent drew them, because the box is a still picture.
- Narrow screen: the words of the speaker are above the row of the buttons, so that the buttons do not cover them. The agent drew this, because the capture has no phone picture of this section.
- Keyboard: each button is a toggle button with a label that names its next job.
- Reduced motion: the source does not show what the film does when the person asks for reduced motion. Start the film stopped in that case.
- Slow network and errors: the source shows no loading state and no error state of the film.

## Notes

- Keep the 2 buttons on the film, on its lower left corner. Do not use the control bar of the browser.
- Show the words of the speaker on the film. A film that starts with no sound needs them.
- The record is in the category `content`, because the film is a part that any page can hold.
- The sketch has one part that the kit lacks: `sketch-media-button`. It adds the glyphs `play`, `pause`, `sound-on` and `sound-off`.
- The words, the names and the numbers are sample content. The pictures of the source are not in the sketch.
