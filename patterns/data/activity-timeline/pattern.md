# Activity timeline

Captured: 2026-12-17, from owner pictures
Best for: an operator checks the order of changes to one record and adds context.
Platforms: web
Row opens: no rows. The designer chose in-place controls.
Layer: region
Patterns: none
Related: `data/property-sidebar`, the properties of one record beside its content. `data/key-value-editor`, free pairs on one record.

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

- The note popover opens 8 px below its opener, with its right edge on the right edge of the opener, and opens above when it does not fit below. It is 480 px wide at most and keeps 16 px from each side of the screen.
- A saved note becomes the newest entry. The field empties and closes. Edit note changes the selected note, and Delete note removes only it. Add note, ⌘ Enter and Ctrl Enter save without native form submission.
- Each note has the title Note, and its author line is quiet text below it. The note action button and its date keep the kit 8 px gap, as do Cancel and Add note.
- The hotkey of Add note reads ⌘ Enter on an Apple device and Ctrl Enter elsewhere. Each hotkey is a `kbd` element of 12 px monospace text, 8 px after the words of its button, with `aria-keyshortcuts`. This local rule is a candidate for a kit part.
