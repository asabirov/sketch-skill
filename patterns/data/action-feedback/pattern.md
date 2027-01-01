# Action feedback

Captured: 2026-12-28, recorded by an agent
Best for: a product where a person does a small action on a record, such as follow, save or invite, and sees on the same button that the action is pending and then done.
Platforms: all
Row opens: on the record's own page. The source shows no row that opens. This is the designer's choice, and the sketch opens nothing.
Layer: part
Patterns: none
Related: `communication/reaction-bar` counts the marks of many people, and this pattern shows the result of one action of one person. `data/loading-state` shows that a page or a list loads, and this pattern shows the wait of one button.

## States

- `default`: 3 rows. Each row has a name and one action button with an icon and a word: Follow, Save and Invite. Opens on: the page of the list.
- `completed`: each button shows a check and its first word, has a light fill and stays pressed. A line above the rows says the last result, such as "You follow Mira Chen." Opens on: click on a button, after the pending time. In the sketch, a click on one button changes only that button.
- `empty`: no rows. A heading says "No saved items", with a button "Browse items". Opens on: a list with no record. The source shows no empty state. The designer drew it.
- `error`: each button says "Retry". One error line above the rows says "The changes were not saved. Try each action again." Opens on: an action whose request fails. The source shows no error state. The designer drew it.
- `long-text`: the name of one row has 2 lines or more. Its button keeps its width and stays in the middle of the row. Opens on: a record with a long name. The source shows no long name. The designer drew it.
- `slow-network`: each button shows the pending mark and the word "Working…", and is off. A line above the rows says "The connection is slow. Each action is still pending." Opens on: a request whose answer takes more than 1 second. The 1 second is the designer's choice. The source shows no slow network state. The designer drew it.
- `focus`: a ring shows around the first button. Opens on: the Tab key. The source shows no focus state. The designer drew it.
- `reduced-motion`: one button is pending. Its mark does not turn, and the word "Working…" says that the action is pending. Opens on: a click when the person asks for reduced motion. The source shows no such state. The designer drew it.

## Transitions

- `default` to the pending button. Trigger: click on a button. Moves: the icon changes to a mark that turns with the kit loop `sketch-spin`, 800 ms for each turn, linear. The word changes to "Working…" with `label-fade`, 150 ms, ease-out. The button keeps its width. The pending time is 450 ms or more. estimated: the recording has 10 frames a second, and the names round gives 450 ms.
- The pending button to `completed`. Trigger: the answer of the request. Moves: the check and the first word show with `label-fade`, and the result line shows the same way. 150 ms, ease-out. estimated, the designer's choice.
- `completed` to `default`, for one button. Trigger: click on a pressed button. Moves: the button goes through the pending mark and shows its first icon again. estimated, the designer's choice.
- The pending button to `error`. Trigger: a failed request. Moves: the word "Retry" and the error line show with `label-fade`. estimated, the designer's choice.

## Hard cases

- Second click while pending: the button takes no second click, and it keeps the focus.
- Layout: each button has one fixed width for all its words, so the row does not move when the word changes.
- Error: `error`. The button says "Retry", and one line says in words that the changes were not saved. A click on Retry starts the action again.
- Slow network: `slow-network`. The buttons stay pending, and a line says that the connection is slow.
- Empty: `empty`. The page says that it has no record, and gives the next action.
- Long text: `long-text`. The name wraps, and the button does not get narrower.
- Narrow screen: the name gets the space that the button leaves. At 320 px the name wraps.
- Focus: `focus`. Each button has a focus ring. The focus stays on the button through the pending time.
- Screen reader: the button has the action and the record as its name, such as "Follow Mira Chen". A pressed button says that it is pressed. The result line is a status line.
- Take back: a click on a pressed button takes the action back, with the same pending time.
- Reduced motion: `reduced-motion`. The mark does not turn, and the words show at once. The word "Working…" carries the state.
- Loading and hover: the source shows no such state, and the designer drew none.

## Notes

- The button that starts the action also shows its result. The person does not look at a different place of the page.
- The owner chose the scope "Keep the label": a done button keeps its first word and gets a check. In the source, the word changes when the action is done, such as from the action to its past form.
- One width for each button keeps the list still. Measure the longest word of a button and give the button that width.
- The result line is above the rows, not under a button. This is the owner's rule for these sketches.
- The source page has a switch that makes each request fail, as a demo control. The sketch has no such switch. The `error` state shows the result of a failed request.
- The source shows a picture for each person. The sketch shows the first letters of the name.
- Local components: the action button with its 4 phases.
