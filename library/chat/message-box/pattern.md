# Message box

Captured: 2026-11-29, from public pictures
Best for: A person writes a message, adds supporting material, and chooses how an assistant replies.
Row opens: no rows. Menu items change the draft or its options.
Related: `chat/conversation-pane` covers the conversation list and reading pane. This pattern covers the composer.

## States

- `empty`: a hint appears above the controls. Add and tools sit left. The model and inactive send button sit right. Opens on: a new chat.
- `typed`: a short message replaces the hint. The send button becomes active. Opens on: typing text.
- `multiline`: wrapped text uses more lines above the same control row. Opens on: more text or a newline.
- `max-height`: the field stops growing and scrolls inside the box. Opens on: a long draft. Drawn. No picture establishes the height limit.
- `attach-menu`: the plus button opens file and image choices. Opens on: Add attachments. Drawn. The instructions describe this action without a menu picture.
- `file-attached`: a removable file chip sits above the draft. Opens on: selecting a file. Drawn. No picture shows this chip.
- `image-attached`: an image chip sits above the draft. Opens on: selecting or pasting an image. Drawn. No picture shows this chip.
- `paste-attached`: a long paste becomes an attachment card above the draft. Opens on: pasting long text. Drawn. No picture establishes this behavior.
- `drag-over`: a dashed drop target covers the box. Opens on: dragging files over the page. Drawn. Instructions confirm dropping files, but not this appearance.
- `tools-menu`: a menu shows search, research, and connector choices. Opens on: Tools and connectors. Drawn. No picture shows the open menu.
- `model-menu`: a menu shows model choices and extended thinking. Opens on: Choose model. Drawn. Instructions describe these choices without a menu picture.
- `thinking`: a selected Thinking control appears below the draft. Opens on: Thinking. Drawn. No picture shows this selected state.
- `research`: the Research control has selected emphasis. Opens on: Research. The pictures show this control beside Add and tools.
- `running`: the draft clears and Stop replaces Send. Opens on: sending a message. Drawn. The video shows reply progress, but not the composer.
- `dictating`: speech appears as text with a Stop control. Opens on: Dictate. Drawn. Instructions describe dictation without this complete state.
- `voice`: a Stop control keeps a spoken conversation active. Opens on: Start voice. A picture shows the voice Stop control. Its surrounding layout is drawn.
- `send-error`: the draft and attachments remain available with Retry. Opens on: a failed send. Drawn. No picture shows a failed send.
- `narrow`: the hint sits above Add, tools, microphone, and voice controls. Opens on: a phone width. A phone picture shows these controls.
- `reply-complete`: the field accepts another message. Opens on: reply completion or Stop. Drawn. No picture shows the composer after completion.

## Transitions

All durations, delays, and easing values are unmeasured. Pictures and videos do not establish transition values.
`transitions.json` is `[]` because no page animation values were read. This does not establish that the app has no animations.
The sketch uses immediate changes, estimated at 0 ms, with no delay or easing. No value is a design-system token.

- `empty` to `typed`: typing replaces the hint and enables Send.
- `typed` to `multiline` to `max-height`: typing or Shift+Enter increases the field height, then scrolls its content. The growth rule is drawn.
- An editing state to `attach-menu`, `tools-menu`, or `model-menu`: clicking the corresponding control opens a menu beside it. Placement is drawn.
- A menu to the previous editing state: Escape or an outside click closes the menu and returns focus. This behavior is drawn.
- `attach-menu` to `file-attached` or `image-attached`: a file selection adds a chip and keeps the draft. Chip placement is drawn.
- An editing state to `paste-attached`: a long paste adds a text card and keeps the draft. Conversion is drawn.
- An editing state to `drag-over` to an attachment state: dragging reveals a target, then dropping adds files. The target is drawn.
- `model-menu` to an editing state: choosing a model changes the model label and keeps the draft. The menu layout is drawn.
- `model-menu` to `thinking`: the thinking choice adds a selected control. The selected control is drawn.
- `tools-menu` to `research`: the research choice adds a selected control. Clicking that control turns research off.
- An editing state to `running`: Send or Enter clears the draft and shows Stop. The composer change is drawn.
- `running` to `reply-complete`: Stop or reply completion restores editing. The sketch uses a five-second sample reply delay.
- An editing state to `dictating` to `typed`: Dictate opens a local speech preview. Stop inserts sample text. The sketch never uses a microphone.
- An editing state to `voice`: Start voice opens a local voice preview. Stop returns to editing. Its full layout is drawn.
- `send-error` to `running`: Retry sends the retained draft in the local simulation. The failure and recovery are drawn.

## Hard cases

- Empty draft: Send is disabled until text or an attachment exists. The sketch adds a visible reason beside the controls.
- Long draft: the sketch uses an 80 px minimum and a 240 px maximum field height. Both values are unmeasured choices.
- Long paste: the sketch converts 1,000 or more characters to a card. This threshold is drawn and unmeasured.
- Attachment names: long names wrap. Remove deletes one chip without clearing the draft. The image chip uses a named placeholder.
- File selection: the sketch retains file names only. It reads no file contents and uploads nothing.
- Drag cancellation: leaving the page, pressing Escape, or selecting Cancel removes the target. These recovery actions are drawn.
- Slow reply: Stop stays available. The sketch disables the other controls while a reply runs. That restriction is drawn.
- Failed send: the sketch keeps the draft and its attachment chips. Retry is available. There is no test button inside the screen.
- Narrow screen: the controls wrap when needed. The model selector remains available. Its phone placement is drawn because the picture omits it.
- Phone Send: the empty picture shows voice access. The sketch also keeps disabled Send visible. This addition makes its unavailable state explicit.
- Voice: voice mode and dictation are separate actions. Both use local sample feedback. No audio is recorded.
- Model options: availability varies. The sketch uses generic choices and one thinking toggle. It does not infer account access.
- Keyboard: Enter sends, Shift+Enter adds a line, and Enter during text composition does not send. These browser details are drawn.
- Menus: arrow keys move focus. Home and End reach the first and last item. Escape returns focus to the trigger.
- Reduced motion: every state changes immediately, including when reduced motion is requested.

## Notes

- Keep the message above its controls inside one outline. Keep attachments beside the draft they support.
- Form `dictating` converts speech to an editable draft. Form `voice` represents a spoken conversation.
- The record combines public pictures from different dates. It does not establish one current app version or identical desktop and phone layouts.
- The selected research control follows the pictured layout. The menu entry follows written instructions. Their combined route is drawn.
- The desktop quick-entry bar is a separate form. It is outside this pattern, which covers the main chat composer.
- The conversation is a plain box for `chat/conversation-pane`. This record does not draw a second conversation pattern.
- The sketch starts from `templates/conversation/with-side-panel.html` and retains its message area. Navigation and the side panel are outside this pattern.
- The sketch omits account details, greetings, suggested prompts, model brands, connector brands, logos, and plan badges.
- Sample text, generic model names, and generic connector names replace captured content.
- The voice preview, reply delay, attachment handling, and retry are local simulations. They perform no external action.
