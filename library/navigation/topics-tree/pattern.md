# Topics tree

Captured: 2026-11-20, recorded by an agent
Best for: a chat product that sorts the messages of a channel into topics, where a person goes to one topic of one channel.
Row opens: on the record's own page
Related: `navigation/topics-tree` hides and shows the topics of a channel. `navigation/topics-tree` keeps the tree beside the page of the topic.

## States

- `tree`: a list of channels. The topics of a channel hang from a tree line below the mark of that channel. A row with new messages shows their count at its end. Opens on: the Channels row of the menu.
- `topic`: the page of one topic or one channel, with Back and its name. A plain box stands for the rest of the page. Opens on: tap on a topic row or a channel row.
- `tree-selected`: the tree again. The row of the page that the person left has a soft fill. Opens on: Back.
- `empty`: one sentence that says the person is in no channel. Opens on: an account with no channels. The source shows no empty tree.

## Transitions

- `tree` to `topic`. Trigger: tap on a row. Moves: while the finger is down, the row shrinks to `scale(0.96)` and its `background-color` becomes a soft fill. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured.
- `tree` to `topic`. Trigger: the same tap. Moves: the tree leaves to the left with `push-exit`, and the page comes in from the right with `push-enter`. 520 ms, linear(0 0%, 0.009 1.05%, 0.035 2.1%, 0.141 4.4%, 0.281 6.7%, 0.723 12.9%, 0.938 16.7%, 1.017 18.6%, 1.077 20.5%, 1.121 22.4%, 1.149 24.3%, 1.159 25.7%, 1.163 27.1%, 1.161 28.5%, 1.154 29.9%, 1.129 32.8%, 1.051 39.6%, 1.017 43.1%, 0.991 47.05%, 0.977 51%, 0.974 53.8%, 0.975 57.1%, 0.997 69.8%, 1.003 76.9%, 1 100%). measured.
- `topic` to `tree-selected`. Trigger: tap on Back. Moves: the page leaves to the right with `back-exit`, and the tree comes in from the left with `back-enter`. 520 ms, the same `linear()` spring. measured.

## Hard cases

- Channel with no topics: the row shows with no tree line below it.
- Last topic: the tree line stops at the last topic of the channel. It does not go on to the next channel.
- Long name: in the narrow column of the wide layout, a long channel name ends with an ellipsis. The count stays visible.
- Wide screen: from 736 px, the source keeps the tree in a column beside the page, and the open row keeps the soft fill. `navigation/topics-tree` draws this layout.
- Reduced motion: the source plays none of these animations.
- Empty, error and slow network: the source shows no such state. The `empty` state is drawn.

## Notes

- The tree line shows which channel a topic is part of, with no indent text and no second screen. Keep the line when the look changes.
- The soft fill marks only where the person is. A count marks where new messages are. Keep these two marks different.
- A channel row and a topic row open a page in the same way. Thus the person does not learn two rules.
- The sketch leaves out the Back button of the source tree, which goes to the menu of that app. The marks on an avatar are in `communication/avatar-badges`.
- The content of the page is not part of this pattern. The sketch draws it as a plain box.

## Variations

### `collapsible` — Topics tree that folds

Best for: a chat product where a person is in many channels, or a channel has many topics, and goes to one topic of one channel.

Row opens: on the record's own page

Related: `navigation/topics-tree` shows each topic at all times. `navigation/topics-tree` keeps the tree beside the page of the topic.

#### States

- `collapsible-tree`: a list of channels. A button before each channel hides and shows its topics. The topics hang from a tree line below the mark of the channel. A row with new messages shows their count at its end. One channel starts with its topics hidden. Opens on: the Channels row of the menu. The source shows no such button.
- `collapsible-topic`: the page of one topic or one channel, with Back and its name. A plain box stands for the rest of the page. Opens on: tap on a topic row or a channel row.
- `collapsible-tree-selected`: the tree again. The row of the page that the person left has a soft fill. Opens on: Back.
- `collapsible-empty`: one sentence that says the person is in no channel. Opens on: an account with no channels. The source shows no empty tree.

#### Transitions

- `collapsible-tree` to `collapsible-topic`. Trigger: tap on a row. Moves: while the finger is down, the row shrinks to `scale(0.96)` and its `background-color` becomes a soft fill. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured.
- `collapsible-tree` to `collapsible-topic`. Trigger: the same tap. Moves: the tree leaves to the left with `push-exit`, and the page comes in from the right with `push-enter`. 520 ms, linear(0 0%, 0.009 1.05%, 0.035 2.1%, 0.141 4.4%, 0.281 6.7%, 0.723 12.9%, 0.938 16.7%, 1.017 18.6%, 1.077 20.5%, 1.121 22.4%, 1.149 24.3%, 1.159 25.7%, 1.163 27.1%, 1.161 28.5%, 1.154 29.9%, 1.129 32.8%, 1.051 39.6%, 1.017 43.1%, 0.991 47.05%, 0.977 51%, 0.974 53.8%, 0.975 57.1%, 0.997 69.8%, 1.003 76.9%, 1 100%). measured.
- `collapsible-topic` to `collapsible-tree-selected`. Trigger: tap on Back. Moves: the page leaves to the right with `back-exit`, and the tree comes in from the left with `back-enter`. 520 ms, the same `linear()` spring. measured.
- A channel with its topics to the same channel without them. Trigger: tap on the button before the channel. Moves: the topics hide or show at once. This move has no duration.

#### Hard Cases

- Channel with no topics: the row has no button and no tree line. An empty space keeps its name in line with the other names.
- Last topic: the tree line stops at the last topic of the channel. It does not go on to the next channel.
- Long name: in the narrow column of the wide layout, a long channel name ends with an ellipsis. The count stays visible.
- Wide screen: from 736 px, the source keeps the tree in a column beside the page, and the open row keeps the soft fill. `navigation/topics-tree` draws this layout.
- Reduced motion: the source plays none of these animations.
- Empty, error and slow network: the source shows no such state. The `collapsible-empty` state is drawn.
- Hidden topics with new messages: the count on the channel row stays visible.

#### Notes

- The tree line shows which channel a topic is part of, with no indent text and no second screen. Keep the line when the look changes.
- The soft fill marks only where the person is. A count marks where new messages are. Keep these two marks different.
- A channel row and a topic row open a page in the same way. Thus the person does not learn two rules.
- The sketch leaves out the Back button of the source tree, which goes to the menu of that app. The marks on an avatar are in `communication/avatar-badges`.
- The content of the page is not part of this pattern. The sketch draws it as a plain box.
- The designer drew this pattern from `navigation/topics-tree`. The source shows each topic at all times.

### `side-pane` — Topics tree with a side pane

Best for: a chat product on a screen from 600 px wide, where a person changes between topics and keeps the tree in view.

Row opens: in a pane

Related: `navigation/topics-tree` opens the topic on its own page, for a phone. `navigation/topics-tree` hides and shows the topics of a channel.

#### States

- `side-pane-tree`: the tree in a column at the left. The pane at the right says that no topic is open. A row with new messages shows their count at its end. Opens on: the Channels row of the menu.
- `side-pane-topic`: the open row has a soft fill. The pane at the right shows the name of the topic or the channel. A plain box stands for the rest of the page. Opens on: tap on a topic row or a channel row.
- `side-pane-empty`: one sentence in the left column says the person is in no channel. Opens on: an account with no channels. The source shows no empty tree.

#### Transitions

- `side-pane-tree` to `side-pane-topic`. Trigger: tap on a row. Moves: while the finger is down, the row shrinks to `scale(0.96)` and its `background-color` becomes a soft fill. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured. The pane changes at once.

#### Hard Cases

- Channel with no topics: the row shows with no tree line below it.
- Last topic: the tree line stops at the last topic of the channel. It does not go on to the next channel.
- Long name: a long channel name ends with an ellipsis. The count stays visible.
- Narrow screen: below 600 px, the tree column takes 44% of the width, and at least 150 px. Use `navigation/topics-tree` on a phone.
- Reduced motion: the row shows the press at once.
- Empty, error and slow network: the source shows no such state. The `side-pane-empty` state is drawn.

#### Notes

- The tree line shows which channel a topic is part of, with no indent text and no second screen. Keep the line when the look changes.
- The soft fill marks only where the person is. A count marks where new messages are. Keep these two marks different.
- The tree stays in view, so the person changes the topic with one tap.
- The source shows this layout from 736 px. The marks on an avatar are in `communication/avatar-badges`.
- The content of the page is not part of this pattern. The sketch draws it as a plain box.
