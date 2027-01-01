# Hold to confirm

Captured: 2026-12-28, recorded by an agent
Best for: a product where one action is hard to take back, such as a delete, and a person confirms it with a hold on the button, and gets no dialog.
Platforms: all
Row opens: no rows.
Layer: part
Patterns: none
Related: `data/row-swipe-actions` deletes a record with a swipe and gives Undo, and this pattern asks for a hold before the action. `data/edit-dialog` asks in a small window, and this pattern keeps the person on the page.

## States

- `default`: one button says "Hold to delete", with a bin icon. A line next to the button says "Hold for 1.2 seconds". Opens on: the page of the record.
- `holding`: the button fills with ink from the left while the person holds it. The words in the filled part have the page colour. The line says "Keep holding to delete". Opens on: a press on the button, or Space or Enter on the button.
- `completed`: the button is narrower, has the full fill and says "Deleted", with a check. The button is off. A Restore button stands next to it. Opens on: a hold of 1.2 seconds.
- `cancelled`: the button is empty again and nothing changed. The line says "Hold for 1.2 seconds". Opens on: a release before 1.2 seconds, a pointer that goes more than 24 px away from the button, or a window that loses the focus. The source shows the fill go back after an early release. The owner chose this state for the record.
- `error`: an error line next to the button says "Error: The item was not deleted. Hold to try again." The button is ready for a new hold. Opens on: a full hold whose request fails. The source shows no error state. The designer drew it.
- `slow-network`: the button keeps the full fill and says "Deleting…", with a mark that turns. The button is off. The line says "This takes longer than usual. The item is not deleted yet." Opens on: a full hold whose answer takes more than 1 second. The 1 second is the designer's choice. The source shows no slow network state. The designer drew it.
- `focus`: a ring shows around the button. The line says "Hold Space or Enter for 1.2 seconds". Opens on: the Tab key. The source shows no focus state. The designer drew it.
- `reduced-motion`: the same picture as `holding`. The fill still follows the hold. The button does not get smaller under the press, and an early release takes the fill back at once. Opens on: a hold when the person asks for reduced motion. The source shows no such state. The designer drew it.

## Transitions

- `default` to `holding`. Trigger: a press on the button, or Space or Enter. Moves: the fill grows from the left to the right edge with `hold-fill`. 1200 ms, linear. estimated: the words of the source give 1.2 seconds, and the recording has 10 frames a second.
- `holding` to `cancelled`. Trigger: a release before the end. Moves: the fill goes back to the left from its place with `hold-rewind`. 260 ms, cubic-bezier(0.165, 0.84, 0.44, 1). estimated.
- `holding` to `completed`. Trigger: the end of `hold-fill`. Moves: the button gets the width of its new words with `label-morph`, 320 ms with the kit spring. The new words and the Restore button fade in with `label-fade`, 150 ms, ease-out. estimated, the designer's choice. `transitions.json` does not list `label-morph`, because a recording step cannot hold the button for 1.2 seconds.
- `completed` to `default`. Trigger: click on Restore. Moves: the first button shows at once. estimated, the designer's choice.
- The press: the button gets 3% smaller in 120 ms while a pointer holds it. estimated, the designer's choice.

## Hard cases

- Early release: `cancelled`. Nothing changes, and the fill goes back from the place where the hold stopped.
- Pointer that leaves the button: the hold stops, the same as an early release.
- Keyboard: `focus`. A person holds Space or Enter. A release of the key before the end stops the hold. A key that repeats does not start a second hold.
- Screen reader: the button has a hidden line that says how long to hold and which keys work. A status line says "Deleted", "Not deleted" and "Restored".
- Error: `error`. The item stays, and the line says so in words. The button is ready again.
- Slow network: `slow-network`. The button stays full and off, so a second hold cannot start a second request.
- Undo: `completed`. Restore takes the action back. In a product, Restore goes away when the person leaves the page.
- Long text: the words of the line wrap next to the button. On a screen that is too narrow, the line goes below the button.
- Narrow screen: the button and the line keep one row down to 320 px, then they wrap.
- Reduced motion: `reduced-motion`. The fill is the progress of the hold, so it stays. Each other move shows its end at once.
- Empty and loading: the source shows no such state, and the designer drew none. The button has no list and loads nothing.

## Notes

- The hold replaces a question in a dialog. The time of the hold gives the person a moment to stop, and the fill shows how much time is left.
- The words say the time of the hold before the person starts. Keep this line. A button that needs a hold looks the same as a button that needs a click.
- The fill has one direction and one speed. A person can read the time that is left from its edge.
- Keep the result next to the button, and give a way back, such as Restore.
- The words are next to the button, not under it. This is the owner's rule for these sketches.
- The source page also has a card around the button and a title. The sketch leaves them out, because the pattern is the button.
- Local components: the button with its fill.
