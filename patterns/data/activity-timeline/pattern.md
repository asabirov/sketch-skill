# Activity Timeline

Captured: 2026-12-17, from owner pictures
Best for: an operator checks the order of changes to one record and adds context.
Row opens: no rows. The designer chose in-place controls.
Layer: region
Patterns: none

## States

- `timeline`: Recent activity, events with their times, and Add note. Based on the picture. Opens on: the `timeline` hash.
- `note-open`: A large note field opens above the timeline with a format hint, Cancel and Add note. Drawn for the requested layout. Opens on: the `note-open` hash or its control.
- `mixed-events`: An authored note with actions, an owner change and status changes share one timeline. Drawn for the requested layout. Opens on: the `mixed-events` hash or its control.
- `note-error`: An empty note field has an error message. Drawn for the requested layout. Opens on: the `note-error` hash or its control.

- `note-menu`: The note actions menu shows Edit note and Delete note. Drawn. Opens on: Note actions or its hash.

## Transitions

- State changes fade the destination in. Duration: 160 ms. Delay: 0 ms. Easing: ease-out. All values are estimated.
- Typing and note actions update in place. Duration: 0 ms, estimated.
- Reduced motion removes the fade.

## Hard cases

- Narrow width: labels wrap, and controls retain their targets.
- Long values: text wraps inside the region.
- Keyboard: each control has a label and visible focus.
- No network: this sketch changes only local sample data.

## Notes

- Web record only.
- Started from `data/record-page`. Only kit controls remain after the block extraction.
- Note action and note field (optional).
- Mixed event kinds (optional).
- Blank notes cannot save. Cancel preserves the events.

## Owner layout revision

- The composer stands above the timeline. Its format hint and shortcuts share the footer.
- Note actions open a kit menu. Edit preserves the note text. Delete removes the note.
- The dots share one vertical line. Author and note text are 4 px apart. Events are 24 px apart.
- Format hint, keyboard labels and note actions (optional).

- The note action button and date keep the kit 8 px gap at every width.
- Cancel and Add note keep the kit 8 px gap at every width.
- This spacing revision adds no motion. Duration, delay and easing remain estimated.

## Frame interaction revision

- Add note, Cmd+Enter and Ctrl+Enter call the same save action without native form submission.
- A saved note becomes the newest entry. The field empties and closes. Earlier entries remain.
- Each note has the title Note. The author line (optional) appears as quiet text below it.
- Edit changes the selected note. Delete removes only the selected note.
- The revised note states remain Drawn. Note submission updates immediately, with a 0 ms estimated duration.
