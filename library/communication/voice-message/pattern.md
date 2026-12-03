# Voice message and recording

Captured: 2026-11-20, recorded by an agent
Best for: a chat where a person listens to a spoken message, and records one in place of text.
Row opens: no rows. The pattern is a part of a chat page.
Related: `communication/voice-message` records while the finger is down on the button. `communication/voice-message` shows the text of the message in the player.

## States

- `idle`: a voice message in the chat is a player with a Play button, a waveform and the duration. The message field at the bottom has a microphone button. A plain box stands for the other messages. Opens on: Pause, the end of the message, Cancel, or the start of the page.
- `playing`: the Play button is a Pause button. The player has a soft fill. The bars that played are in full ink. The time shows the seconds that played. A rewind button moves the play 5 seconds back, and a speed chip switches the speed between 1x, 1.5x and 2x. Opens on: tap on Play.
- `recording`: a recording bar replaces the message field. It has a Cancel button, a live dot, the word Recording, the time, a waveform and a Send button. Opens on: tap on the microphone button.
- `sent`: the recorded message shows as the last message of the chat, as a player. The message field is back. Opens on: tap on Send.
- `no-microphone`: a notice above the message field says that the app cannot use the microphone, with a button to the settings. Opens on: tap on the microphone button when the phone gives no access. The source shows no such state.

## Transitions

- `idle` to `playing`. Trigger: tap on Play. Moves: while the finger is down, the button shrinks to `scale(0.96)` and its `background-color` becomes a soft fill. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured. The bars and the time change each second, with no animation.
- `playing` to `idle`. Trigger: tap on Pause, or the end of the message. Moves: the same 120 ms press on the button. The time shows the duration again, and each bar is quiet again, at once.
- `idle` to `recording`. Trigger: tap on the microphone button. Moves: the same 120 ms press on the button. measured. The recording bar shows at once.
- `recording` to `sent`. Trigger: tap on Send. Moves: the same 120 ms press on the button. measured. The source shows the new message with its animation for each new message, which is not part of this pattern.
- `recording` to `idle`. Trigger: tap on Cancel. Moves: the same 120 ms press on the button. measured. The message field shows at once.
- `playing`. Trigger: tap on Rewind. Moves: the time and the bars move 5 seconds back, at once. The rewind stops at the start of the message.
- `playing`. Trigger: tap on the speed chip. Moves: the chip reads 1x, then 1.5x, then 2x, then 1x again. From then on, the time and the bars move at that speed.

## Hard cases

- Two players: Play on a second message stops the first one.
- Pause: the source has no paused position. Pause puts the message back to its start.
- Time of a recording: the source counts whole seconds, and reads the clock 4 times in a second.
- Text in the message field: the source shows the microphone button only while the field is empty.
- No microphone, error and slow network: the source shows no such state. The `no-microphone` state is drawn.
- Reduced motion: the bars and the time still change. They are information, not decoration.

## Notes

- The player shows how long the message is before the person plays it. The waveform shows the progress with no second control.
- The recording bar takes the place of the message field, so the person does one thing at a time. Cancel is at the far side from Send.
- The time in the recording bar tells the person that the recording runs. Keep it visible for the whole recording.
- The other messages of the chat are not part of this pattern. The sketch draws them as a plain box. It also leaves out the name pill, the reactions and the thread replies of the source chat.
- Recording and listening are separate. The recording bar has a live dot and the word Recording, and sits in a washed band, so it does not read as a message player.
- The owner asked in round `rev_0461b7890abe` for a rewind button, a speed switch, and a clearer split between recording and listening.

## Variations

### `hold-to-record` — Voice message with hold to record
File: sketch-hold-to-record.html

Best for: a chat where spoken messages are short and frequent, and a person records one with one hold of a button.

Row opens: no rows. The pattern is a part of a chat page.

Related: `communication/voice-message` starts and sends a recording with a tap. `communication/voice-message` shows the text of the message in the player.

#### States

- `hold-to-record-idle`: a voice message in the chat is a player with a Play button, a waveform and the duration. The message field at the bottom has a microphone button. A plain box stands for the other messages. Opens on: Pause, the end of the message, a slide to the left, a release before 300 ms, or the start of the page.
- `hold-to-record-playing`: the Play button is a Pause button. The player has a soft fill. The bars that played are in full ink. The time shows the seconds that played. A rewind button moves the play 5 seconds back, and a speed chip switches the speed between 1x, 1.5x and 2x. Opens on: tap on Play.
- `hold-to-record-recording`: a recording bar replaces the message field. It has a live dot, the word Recording, the time, a waveform, a Slide to cancel button and a filled microphone button. Opens on: the finger goes down on the microphone button. The source starts a recording with a tap.
- `hold-to-record-sent`: the recorded message shows as the last message of the chat, as a player. The message field is back. Opens on: the release of the finger, or tap on the filled microphone button.
- `hold-to-record-no-microphone`: a notice above the message field says that the app cannot use the microphone, with a button to the settings. Opens on: tap on the microphone button when the phone gives no access. The source shows no such state.

#### Transitions

- `hold-to-record-idle` to `hold-to-record-playing`. Trigger: tap on Play. Moves: while the finger is down, the button shrinks to `scale(0.96)` and its `background-color` becomes a soft fill. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured. The bars and the time change each second, with no animation.
- `hold-to-record-playing` to `hold-to-record-idle`. Trigger: tap on Pause, or the end of the message. Moves: the same 120 ms press on the button. The time shows the duration again, and each bar is quiet again, at once.
- `hold-to-record-idle` to `hold-to-record-recording`. Trigger: the finger goes down on the microphone button. Moves: the same 120 ms press on the button. measured. The recording bar shows at once.
- `hold-to-record-recording` to `hold-to-record-sent`. Trigger: the release of the finger after 300 ms or more, or tap on the filled microphone button. Moves: the same 120 ms press on the button. estimated. The message shows at once.
- `hold-to-record-recording` to `hold-to-record-idle`. Trigger: a slide of 80 px to the left, a release before 300 ms, or tap on Slide to cancel. Moves: the message field shows at once. The Slide to cancel button has the same 120 ms press. estimated.

#### Hard Cases

- Two players: Play on a second message stops the first one.
- Pause: the source has no paused position. Pause puts the message back to its start.
- Time of a recording: the source counts whole seconds, and reads the clock 4 times in a second.
- Text in the message field: the source shows the microphone button only while the field is empty.
- No microphone, error and slow network: the source shows no such state. The `hold-to-record-no-microphone` state is drawn.
- Reduced motion: the bars and the time still change. They are information, not decoration.
- Short hold: a release before 300 ms cancels the recording, and a notice says "Hold the button to record".
- Keyboard: Enter or Space on the microphone button starts the recording. The filled microphone button sends it. Slide to cancel or Escape cancels it.

#### Notes

- The player shows how long the message is before the person plays it. The waveform shows the progress with no second control.
- The recording bar takes the place of the message field, so the person does one thing at a time. Keep a tap path for a keyboard and for a person who cannot hold.
- The time in the recording bar tells the person that the recording runs. Keep it visible for the whole recording.
- The other messages of the chat are not part of this pattern. The sketch draws them as a plain box. It also leaves out the name pill, the reactions and the thread replies of the source chat.
- The designer drew this pattern from `communication/voice-message`. The source starts and sends a recording with a tap.

### `transcript` — Voice message with a transcript
File: sketch-transcript.html

Best for: a chat where a person cannot listen, or looks for a spoken message by its words.

Row opens: no rows. The pattern is a part of a chat page.

Related: `communication/voice-message` shows no text in the player. `communication/voice-message` records while the finger is down on the button.

#### States

- `transcript-idle`: a voice message in the chat is a player with a Play button, a waveform and the duration. The text of the message is below the waveform, and a chip hides and shows it. The message field at the bottom has a microphone button. A plain box stands for the other messages. Opens on: Pause, the end of the message, Cancel, or the start of the page. The source shows no text.
- `transcript-playing`: the Play button is a Pause button. The player has a soft fill. The bars that played are in full ink. The time shows the seconds that played. A rewind button moves the play 5 seconds back, and a speed chip switches the speed between 1x, 1.5x and 2x. Opens on: tap on Play.
- `transcript-recording`: a recording bar replaces the message field. It has a Cancel button, a live dot, the word Recording, the time, a waveform and a Send button. Opens on: tap on the microphone button.
- `transcript-sent`: the recorded message shows as the last message of the chat, as a player. The message field is back. Opens on: tap on Send.
- `transcript-no-microphone`: a notice above the message field says that the app cannot use the microphone, with a button to the settings. Opens on: tap on the microphone button when the phone gives no access. The source shows no such state.

#### Transitions

- `transcript-idle` to `transcript-playing`. Trigger: tap on Play. Moves: while the finger is down, the button shrinks to `scale(0.96)` and its `background-color` becomes a soft fill. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured. The bars and the time change each second, with no animation.
- `transcript-playing` to `transcript-idle`. Trigger: tap on Pause, or the end of the message. Moves: the same 120 ms press on the button. The time shows the duration again, and each bar is quiet again, at once.
- `transcript-idle` to `transcript-recording`. Trigger: tap on the microphone button. Moves: the same 120 ms press on the button. measured. The recording bar shows at once.
- `transcript-recording` to `transcript-sent`. Trigger: tap on Send. Moves: the same 120 ms press on the button. measured. The source shows the new message with its animation for each new message, which is not part of this pattern.
- `transcript-recording` to `transcript-idle`. Trigger: tap on Cancel. Moves: the same 120 ms press on the button. measured. The message field shows at once.
- The text of a player. Trigger: tap on the Hide text chip or the Show text chip. Moves: the text hides or shows at once. This move has no duration.

#### Hard Cases

- Two players: Play on a second message stops the first one.
- Pause: the source has no paused position. Pause puts the message back to its start.
- Time of a recording: the source counts whole seconds, and reads the clock 4 times in a second.
- Text in the message field: the source shows the microphone button only while the field is empty.
- No microphone, error and slow network: the source shows no such state. The `transcript-no-microphone` state is drawn.
- Reduced motion: the bars and the time still change. They are information, not decoration.
- Long text: the text wraps below the waveform. The player keeps its width.
- Own message: the sketch shows no text for the message that the person records.

#### Notes

- The player shows how long the message is before the person plays it. The waveform shows the progress with no second control.
- The recording bar takes the place of the message field, so the person does one thing at a time. Cancel is at the far side from Send.
- The time in the recording bar tells the person that the recording runs. Keep it visible for the whole recording.
- The other messages of the chat are not part of this pattern. The sketch draws them as a plain box. It also leaves out the name pill, the reactions and the thread replies of the source chat.
- The designer drew this pattern from `communication/voice-message`. The source shows no text in the player.
