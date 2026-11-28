# Message box

Captured: 2026-11-28, recorded by an agent
Best for: A person writes messages or replies with keyboard shortcuts and keeps the next draft ready during a reply.
Row opens: no rows. Suggestion items insert text into the field.
Related: `chat/conversation-pane` shows the conversation list and reading pane. This pattern covers the message field and its keyboard actions.

## States

- `empty`: an empty field shows a hint between two horizontal lines. A mode label sits below it. Opens on: a new session.
- `typed`: the field holds one line. Opens on: typing text.
- `multiline`: the field grows for multiple lines. Opens on: a newline or wrapped text.
- `command-menu`: a slash opens suggestions below the field. Each suggestion has a command and a short description. Opens on: `/`.
- `file-menu`: an at sign opens suggestions below the field. Opens on: `@`. The empty folder showed only helper entries. File rows are drawn.
- `file-no-match`: the field keeps the path, and the suggestion list disappears. Opens on: a path with no match.
- `shell-mode`: an exclamation mark replaces the prompt marker. Opens on: `!` in an empty field. No command was run.
- `plan-mode`: the mode label says that the session plans work. Opens on: Shift+Tab during the mode cycle.
- `unchecked-mode`: the mode label says that checks are bypassed. Opens on: Shift+Tab during the mode cycle.
- `auto-mode`: the mode label says that automatic mode is on. Opens on: Shift+Tab during the mode cycle.
- `manual-mode`: the mode label says that manual mode is on. Opens on: Shift+Tab during the mode cycle.
- `edit-mode`: the mode label says that edits are accepted. Opens on: Shift+Tab during the mode cycle.
- `shortcut-help`: shortcut columns replace the mode footer. Opens on: `?` in an empty field.
- `paste-collapsed`: a long paste becomes one label with its line count. Opens on: pasting 30 lines.
- `paste-expanded`: the same paste shows its lines. Opens on: pasting the same text again.
- `history`: the previous submitted message returns to the field. Opens on: Up at the start of the field.
- `running`: progress appears above an empty field. The field remains available. Opens on: sending a message. The visible Esc hint is drawn.
- `queued`: a queued message appears above the field. The field hints that Up takes the message back. Opens on: Enter during a reply.
- `reply-complete`: progress ends, and the field accepts another message. Opens on: the reply completes. The sketch uses an eight-second sample delay.
- `exit-hint`: the footer asks for Ctrl+C again to exit. Opens on: Ctrl+C while no reply runs.
- `exited`: the session has ended. Opens on: the second Ctrl+C. The closing screen is drawn. The source process closed without a retained frame.
- `send-error`: an error appears above the unchanged draft, with Retry. Opens on: a failed send. Drawn. The source showed no failed send.

## Transitions

The terminal has no CSS transitions. Every layout change is immediate. `transitions.json` is `[]`. The sketch has no animated transition.

- `empty` to `typed` or `multiline`: typing changes the field and its height.
- `empty` to `command-menu`, `file-menu`, `shell-mode` or `shortcut-help`: `/`, `@`, `!` or `?` opens the corresponding state.
- `command-menu` or `file-menu` to `typed`: a suggestion inserts text. Escape closes the suggestions and keeps the text.
- `file-menu` to `file-no-match`: a path with no match removes the suggestions.
- Any editing state to another mode: Shift+Tab cycles manual, accept edits, plan, bypass checks, then automatic. The draft stays.
- An editing state to `paste-collapsed`: a long paste becomes a line-count label.
- `paste-collapsed` to `paste-expanded`: pasting the same text again expands it. The sketch also supports a click.
- An editing state to `history`: Up recalls the previous message. Down restores the draft in the sketch.
- An editing state to `running`: Enter sends the message and clears the field. Shift+Enter inserts a newline in the sketch.
- `running` to `queued`: Enter keeps the next message above the field until the current reply finishes.
- `queued` to `running`: Up restores the queued text for editing. The queued message is removed.
- `running` or `queued` to `reply-complete`: the reply finishes. The sketch simulates the delay and queue delivery.
- `running` to `typed`: Escape stops the reply and keeps the draft. The help documentation describes this action. Its result is drawn.
- An editing state to `exit-hint`: Ctrl+C clears the field and shows the exit hint.
- `exit-hint` to `exited`: a second Ctrl+C exits. Continue cancels the hint in the sketch.
- `send-error` to `running`: Retry sends the retained draft. Drawn.

## Hard cases

- Empty field: Enter sends nothing. The sketch keeps focus in the field.
- Long text: the terminal grows the field and scrolls earlier content. The sketch limits field height and scrolls inside it.
- Long paste: 30 captured lines collapsed to one label. The sketch collapses pastes from 10 lines. That threshold is drawn.
- Empty folder: the file menu showed helper entries, but no files. The sketch omits helpers and draws two sample file results.
- No file match: the terminal keeps the path without a menu. The sketch filters its two sample paths.
- Slow reply: progress stays above the usable field. A second message can wait there without replacing the active reply.
- Queue editing: the source hint gives Up as the action. The sketch adds an Edit button for pointer access.
- Failed send: the source showed no error. The drawn error keeps the draft and provides Retry.
- Narrow screen: no phone was captured. The drawn layout wraps controls and shortcut columns without horizontal page scrolling.
- Exit hint: the sketch clears the hint after two seconds. This delay is drawn.
- Keyboard focus: the browser adds visible focus and labelled controls. The terminal captures do not establish browser accessibility.
- Newline keys: the terminal accepted Escape then Enter. Its help also described backslash then Enter. The sketch uses Shift+Enter.
- Input composition: Enter during text composition does not send the draft in the sketch.
- Reduced motion: every change remains immediate. No timing value was measured from terminal frames.

## Notes

- Keep the writing field dominant, with mode and shortcut information directly below it.
- Keep suggestions attached to the field. They supplement the draft without opening another screen.
- The five captured modes are forms of one footer. Their availability depends on the product and session configuration.
- Form `manual-mode` asks first. Form `edit-mode` accepts edits. Form `plan-mode` plans only.
- Form `unchecked-mode` bypasses checks. Form `auto-mode` uses automatic mode. The sketch changes labels only and grants no permissions.
- The conversation is a plain box naming `chat/conversation-pane`. This record does not draw another conversation pattern.
- The sketch starts from `templates/conversation/with-side-panel.html` and keeps its message area. Navigation and the details panel are outside this pattern.
- Send, mode, stop, paste, queue, help and exit controls add pointer access. The captured terminal used keys for these actions.
- The sketch leaves out the launch banner, account and model details, folder path, effort setting, helper names, and installed command names.
- The sketch uses new sample text and generic commands. It contains no captured text, pictures, logos or source identifiers.
- The reply delay, queue delivery, retry, command execution and restart are local simulations. They perform no external action.
- The sketch timer is a sample response delay, not a transition duration or a design-system token.
