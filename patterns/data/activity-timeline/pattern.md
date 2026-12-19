# Activity Timeline

Captured: 2026-12-17, from owner pictures
Best for: an operator checks the order of changes to one record and adds context.
Platforms: web
Row opens: no rows. The designer chose in-place controls.
Layer: region
Patterns: none

## States

- `timeline`: Recent activity, events with their times, and Add note. The latest event has a filled mark, and each earlier event has a hollow mark. Based on the picture. Opens on: the `timeline` hash.
- `full-time`: The time of the latest event shows its full time in a kit tooltip. Drawn from the dotted underline in the picture. Opens on: the `full-time` hash. The pointer or the focus on a time opens the same tooltip in each state.
- `note-open`: A kit popover opens below Add note. It holds a large note field, a format hint, Cancel and Add note. It covers part of the timeline, and the page does not move. Drawn for the requested layout. Opens on: the `note-open` hash or its control.
- `mixed-events`: An authored note with actions, an owner change and status changes share one timeline. Drawn for the requested layout. Opens on: the `mixed-events` hash or its control.
- `note-error`: The empty note field in the popover has an error message. Drawn for the requested layout. Opens on: the `note-error` hash or its control.

- `note-menu`: The note actions menu shows Edit note and Delete note. Drawn. Opens on: Note actions or its hash.

## Transitions

- State changes fade the destination in with the kit motion `open`. Duration: 120 ms. Delay: 0 ms. Easing: cubic-bezier(0.23, 1, 0.32, 1). All values are estimated.
- The note popover fades in with the same motion and the same values. The page behind it does not fade. The popover closes at once. Duration: 0 ms, estimated.
- The tooltip of a time shows at once. Duration: 0 ms, estimated.
- Typing and note actions update in place. Duration: 0 ms, estimated.
- Reduced motion ends the fade at once.

## Hard cases

- Narrow width: labels wrap, and controls retain their targets.
- Long values: text wraps inside the region.
- Keyboard: each control has a label and visible focus. Focus goes to the note field when the popover opens. Focus goes back to the opener when the popover closes.
- Unsent text: Cancel, Escape, a click outside the popover or the opener closes the popover without a question. The text of a new note shows again when Add note opens the popover. A closed edit keeps the saved text of the note.
- No network: this sketch changes only local sample data.

## Notes

- Web record only.
- Started from `data/record-page`. Only kit controls remain after the block extraction.
- Note action and note field (optional).
- Mixed event kinds (optional).
- Blank notes cannot save. Cancel preserves the events.

## Owner layout revision

- The format hint and the shortcuts of the note form share its footer.
- Note actions open a kit menu. Edit preserves the note text. Delete removes the note.
- A vertical line joins each mark to the next mark. Author and note text are 4 px apart. Events are 24 px apart.
- Format hint, keyboard labels and note actions (optional).

- The note action button and date keep the kit 8 px gap at every width.
- Cancel and Add note keep the kit 8 px gap at every width.
- This spacing revision adds no motion. Duration, delay and easing remain estimated.

## Frame interaction revision

- Add note, Command and Enter, and Ctrl and Enter call the same save action without native form submission.
- A saved note becomes the newest entry. The field empties and closes. Earlier entries remain.
- Each note has the title Note. The author line (optional) appears as quiet text below it.
- Edit changes the selected note. Delete removes only the selected note.
- The revised note states remain Drawn. Note submission updates immediately, with a 0 ms estimated duration.

## Restored details

- The mark of the latest event is a filled kit dot. The mark of each earlier event is a hollow kit dot. A saved note becomes the latest event and gets the filled mark.
- Each time is a kit link button with a dotted underline. The pointer or the focus opens a kit tooltip with the full time: the year, the seconds and the time zone. The tooltip opens below the time, so it does not cover Add note.
- A thin line separates each event from the next event. The line starts at the text column and does not cross the marks.
- The 24 px between events did not change. The line is in the middle of this space.

## Owner fix round

- A hotkey in a button is small monospace text after the words of the button. It is 12 px, in the monospace font of the browser.
- The hotkey of Add note reads ⌘ Enter. The hotkey of Cancel reads Esc. The earlier text had the font of the button, at 11 px, and read Cmd+Enter.
- The hotkey style is a local rule of this record and a candidate for a kit part.

## Owner fix round 2

- Each hotkey follows the rule of the page feedback record: a `kbd` element with 12 px monospace text, 8 px after the words of its button.
- On an Apple device, the hotkey of Add note reads ⌘ Enter. On each other device, it reads Ctrl Enter.
- Each button names its hotkey for assistive technology with `aria-keyshortcuts`. The `kbd` text is hidden from assistive technology.

## Owner fix round 3

- The note form is a kit popover, not a block above the timeline. The page does not move when it opens or closes.
- The popover opens 8 px below its opener, with its right edge on the right edge of the opener. If it does not fit below, it opens above.
- Add note opens the popover at the Add note button. Edit note opens it at the Note actions button of that note, with the note text and a Save note button.
- The popover is 480 px wide at most and keeps 16 px from each side of the screen.
- A popover was chosen and not a kit dialog. The form has one field, and the backdrop of a dialog hides the events that the note is about.
- The hotkeys did not change.
