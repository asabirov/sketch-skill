# Note of a closed thread

Captured: 2026-11-24, recorded by the owner. An agent split this part from the library record on 2026-12-01.
Best for: a product where a thread can stop: it goes quiet and is put away, or a moderator stops it. A reader sees at the message field why they cannot write, and what opens the thread again.
Row opens: no rows. The note stands at the message field of the thread.
Related: `communication/channel-thread-panel` is the library pattern that this part comes from. It draws the thread and the menu that archives it. `communication/message-box` draws the message field. `communication/answered-mark` is a different state of a thread: the question has an answer, and the thread stays open.

## States

- `open`: the thread and its message field, as plain boxes. There is no note. Opens on: the thread is open.
- `archived`: one line above the message field says that the thread is archived and that a new message opens it again. The field stays. Opens on: "Archive thread" in the menu of the thread, or a time with no message that the product sets. The library record drew this state from the help page of the source. Its pictures do not show it.
- `locked`: one line in the place of the message field says that the thread is locked and that only a moderator can open it again. Opens on: a moderator locks the thread. The library record drew this state from the help page of the source. Its pictures do not show it.

## Transitions

- `open` to `archived`, and back. Trigger: the menu of the thread, or a new message. Moves: the note shows and goes at once, and the message field keeps its place. 0 ms, none. estimated.
- `locked` shows with the page. It has no transition.

## Hard cases

- Long note: the note wraps, and the messages above it give the room.
- Narrow screen: the note keeps the width of the message field.
- A reader with the right to open the thread: the action is in the menu of the thread, which `communication/channel-thread-panel` draws.
- A new message in an archived thread: the note goes, and the thread is open again.

## Notes

- The note stands where the reader wants to write. It says the state and the way out in one line.
- An archived thread keeps its field, because a message opens it again. A locked thread has no field, so the reader does not write a message that cannot go.
- In `locked`, the note has the height of the field, so the thread above it keeps its size.
- The sketch has no control. The states open from the menu of the thread, which is a part of `communication/channel-thread-panel`.
- Parts of other patterns are plain boxes: the thread and the message field.
