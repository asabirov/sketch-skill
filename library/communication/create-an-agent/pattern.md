# Create an agent with an avatar

Captured: 2026-11-20, recorded by an agent
Best for: an app where a person makes a new agent and gives it an avatar that tells it apart from the other agents.
Row opens: no rows. Create opens the page of the new agent. The sketch shows the new agent above the list in place of the page.
Related: the variation with initials draws the avatar from the initials of the name. The variation with a picture uses a picture as the avatar. `navigation/bottom-sheet` draws the sheet. `communication/messenger` draws the list.

## States

- `closed`: the agent list with a New agent button at the top right. No form shows. A plain box stands for the list. Opens on: Cancel, Close, a press outside the form, Escape, or the release of a long drag on the sheet.
- `empty`: a form with a large preview of the avatar, a Name field, a grid of 10 shapes, 8 colour swatches, and Cancel and Create. The first shape and the first colour are chosen. Create is quiet and not in use. Below 600 px, the form is a sheet at the bottom of the screen. From 600 px, the form is a dialog in the centre. Opens on: tap on the New agent button.
- `filled`: the field has a name, and the preview shows the chosen shape and colour. Create is in use. Opens on: the first character in the Name field.
- `name-taken`: a message below the field says that an agent has this name. The field has a thick line and the focus. Opens on: Create with a name that the list has. The source shows this message in the validation message of the browser.
- `created`: the form is closed. The new agent shows above the list, with its avatar. Opens on: Create with a new name. The source opens the page of the new agent and shows no such list.

## Transitions

- `closed` to `empty`. Trigger: tap on the New agent button. Moves: below 600 px, the sheet rises from below the screen, with the animation `directory-enter`. 300 ms, cubic-bezier(0.23, 1, 0.32, 1). estimated. From 600 px, the dialog shows with the kit motion `open`. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). estimated.
- `closed` to `empty`. Trigger: the same tap. Moves: the scrim shows, with the animation `scrim-enter`. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured.
- `empty` to `filled`. Trigger: the first character in the Name field. Moves: the `background-color` and the `color` of the Create button, from quiet to full. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured. The preview changes at once on each choice.
- `filled` to `name-taken`. Trigger: tap on Create. Moves: while the finger is down, the button shrinks to `scale(0.96)` and its `background-color` changes. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured. The message shows at once.
- `filled` to `created`. Trigger: tap on Create. Moves: the same press on the button. Then the form leaves at once, and the scrim fades out with the animation `scrim-exit`. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured. The row of the new agent settles with the kit motion `layout`. 300 ms, cubic-bezier(0, 0, 0.2, 1). estimated.
- An open form to `closed`. Trigger: tap on Cancel or Close, a press outside the form, Escape, or the release of a long drag on the sheet. Moves: the same `scrim-exit`. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured.

## Hard cases

- No name: Create is not in use until the field has a character that is not a space. The source sends "Enter a name." to the browser's validation message if the form is sent with no name.
- Name in use: the source sends "Use a different name." to the browser's validation message. The sketch shows a message below the field, which each browser draws the same.
- Long name: the field takes at most 80 characters.
- Cancel with a name in the field: the source closes the form and asks no question. The next form is empty.
- Tall content: the sheet stops 48 px below the top of the screen. The dialog keeps at least 24 px to the top and to the bottom of the screen. The choices scroll. The head and the two buttons do not move.
- Keyboard: the shapes are one group of choices, and the colours are a second group. The arrow keys move in a group.
- Screen size: below 600 px, the form is a sheet with the full width and a grab handle. From 600 px, the form is a dialog in the centre, at most 480 px wide, with no grab handle. The page behind the form uses the full width of its column at each size. The source changes to the dialog at 736 px. The sketch changes at 600 px, as the kit does.
- Drag: below 600 px, a drag on the head moves the sheet down. A long drag or a fast drag closes the sheet. After a short drag, the sheet goes back. The dialog does not move.
- Error line: the dialog has a fixed distance from the top of the screen. So the form does not jump when the error line shows.
- Error and slow network: the source shows no such state. Create is immediate in the source.

## Notes

- The preview is large and at the top. Each choice changes it at once, so the person sees the result before Create.
- The avatar starts with a shape and a colour. Thus a name alone is sufficient, and the choices are an option.
- Below 600 px, the sheet is that of `navigation/bottom-sheet`. From 600 px, the dialog has the look of the kit dialog. Cancel is at the left of the bottom, and Create is at the right.
- The sketch has one ink. Each colour swatch of the source is drawn as a tint or a texture of that ink.
- The sketch leaves out the faces on the source shapes. Its shapes are plain: circle, square, diamond, hexagon, octagon, shield, cross, triangle, leaf and star.
- The source makes a new assistant and opens a chat with it after Create. The sketch makes an agent, and shows it above the list.
- The owner asked in round `rev_0461b7890abe` for the name "create an agent" in place of "create a chat", and for a cleaner open: the sheet rises in 300 ms, cubic-bezier(0.23, 1, 0.32, 1). The earlier sketch used a 520 ms spring.
- The agent list is in `communication/messenger`. The sketch draws it as a plain box.
- The owner asked in round `rev_8b8c32be5ec2` for this pattern on all screens, with a modal on larger screens. Until that round, each file drew a phone column of at most 430 px at each width. Now each file is one flow that uses the full page: a sheet below 600 px, and a dialog from 600 px.
- The form is a plain element with the role of a dialog. The kit closes a native dialog when the address changes, and the address of this flow changes while the form is open. The page behind the open form takes no click and no key.
- The focus goes to the Name field when the form opens. The focus goes back to the New agent button when the form closes.

## Variations

### `initials` — Create an agent with initials
File: sketch-initials.html

Best for: an app with many agents that a person knows by name, where a new agent needs only a name and a colour.

Row opens: no rows. Create opens the page of the new agent. The sketch shows the new agent above the list in place of the page.

Related: `communication/create-an-agent` has a grid of shapes for the avatar. The variation with a picture uses a picture as the avatar. `navigation/bottom-sheet` draws the sheet. `communication/messenger` draws the list.

#### States

- `initials-closed`: the agent list with a New agent button at the top right. No form shows. A plain box stands for the list. Opens on: Cancel, Close, a press outside the form, Escape, or the release of a long drag on the sheet.
- `initials-empty`: a form with a large round preview, a Name field, 8 colour swatches, and Cancel and Create. The first colour is chosen. Create is quiet and not in use. Below 600 px, the form is a sheet at the bottom of the screen. From 600 px, the form is a dialog in the centre. Opens on: tap on the New agent button. The source shows a grid of shapes.
- `initials-filled`: the field has a name. The preview shows the initials of the name on the chosen colour. Create is in use. Opens on: the first character in the Name field.
- `initials-name-taken`: a message below the field says that an agent has this name. The field has a thick line and the focus. Opens on: Create with a name that the list has. The source shows this message in the validation message of the browser.
- `initials-created`: the form is closed. The new agent shows above the list, with its initials. Opens on: Create with a new name. The source opens the page of the new agent and shows no such list.

#### Transitions

- `initials-closed` to `initials-empty`. Trigger: tap on the New agent button. Moves: below 600 px, the sheet rises from below the screen, with the animation `directory-enter`. 300 ms, cubic-bezier(0.23, 1, 0.32, 1). estimated. From 600 px, the dialog shows with the kit motion `open`. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). estimated.
- `initials-closed` to `initials-empty`. Trigger: the same tap. Moves: the scrim shows, with the animation `scrim-enter`. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured.
- `initials-empty` to `initials-filled`. Trigger: the first character in the Name field. Moves: the `background-color` and the `color` of the Create button, from quiet to full. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured. The preview changes at once on each choice.
- `initials-filled` to `initials-name-taken`. Trigger: tap on Create. Moves: while the finger is down, the button shrinks to `scale(0.96)` and its `background-color` changes. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured. The message shows at once.
- `initials-filled` to `initials-created`. Trigger: tap on Create. Moves: the same press on the button. Then the form leaves at once, and the scrim fades out with the animation `scrim-exit`. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured. The row of the new agent settles with the kit motion `layout`. 300 ms, cubic-bezier(0, 0, 0.2, 1). estimated.
- An open form to `initials-closed`. Trigger: tap on Cancel or Close, a press outside the form, Escape, or the release of a long drag on the sheet. Moves: the same `scrim-exit`. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured.

#### Hard Cases

- No name: Create is not in use until the field has a character that is not a space. The source sends "Enter a name." to the browser's validation message if the form is sent with no name.
- Name in use: the source sends "Use a different name." to the browser's validation message. The sketch shows a message below the field, which each browser draws the same.
- Long name: the field takes at most 80 characters.
- Cancel with a name in the field: the source closes the form and asks no question. The next form is empty.
- Tall content: the sheet stops 48 px below the top of the screen. The dialog keeps at least 24 px to the top and to the bottom of the screen. The choices scroll. The head and the two buttons do not move.
- Keyboard: the colours are one group of choices. The arrow keys move in the group.
- Screen size: below 600 px, the form is a sheet with the full width and a grab handle. From 600 px, the form is a dialog in the centre, at most 480 px wide, with no grab handle. The page behind the form uses the full width of its column at each size. The source changes to the dialog at 736 px. The sketch changes at 600 px, as the kit does.
- Drag: below 600 px, a drag on the head moves the sheet down. A long drag or a fast drag closes the sheet. After a short drag, the sheet goes back. The dialog does not move.
- Error line: the dialog has a fixed distance from the top of the screen. So the form does not jump when the error line shows.
- Error and slow network: the source shows no such state. Create is immediate in the source.
- Initials: the preview shows the first letter of each of the first two words of the name.

#### Notes

- The preview is large and at the top. Each choice changes it at once, so the person sees the result before Create.
- The initials come from the name. Thus a name alone is sufficient, and the colour is an option.
- Below 600 px, the sheet is that of `navigation/bottom-sheet`. From 600 px, the dialog has the look of the kit dialog. Cancel is at the left of the bottom, and Create is at the right.
- The sketch has one ink. Each colour swatch of the source is drawn as a tint or a texture of that ink.
- The source makes a new assistant and opens a chat with it after Create. The sketch makes an agent, and shows it above the list.
- The agent list is in `communication/messenger`. The sketch draws it as a plain box.
- The designer drew this pattern from `communication/create-an-agent`. The source shows a grid of shapes and no initials.

### `picture` — Create an agent with a picture
File: sketch-picture.html

Best for: an app where an agent stands for a real person, place or thing, and a picture tells it apart from the other agents.

Row opens: no rows. Create opens the page of the new agent. The sketch shows the new agent above the list in place of the page.

Related: `communication/create-an-agent` has a grid of shapes and colours for the avatar. The variation with initials draws the avatar from the initials of the name. `navigation/bottom-sheet` draws the sheet. `communication/messenger` draws the list.

#### States

- `picture-closed`: the agent list with a New agent button at the top right. No form shows. A plain box stands for the list. Opens on: Cancel, Close, a press outside the form, Escape, or the release of a long drag on the sheet.
- `picture-empty`: a form with a round frame for the picture, a Choose a picture button, a Name field, and Cancel and Create. Create is quiet and not in use. Below 600 px, the form is a sheet at the bottom of the screen. From 600 px, the form is a dialog in the centre. Opens on: tap on the New agent button. The source shows a grid of shapes.
- `picture-filled`: the field has a name, and the frame shows the chosen picture. The button is a Change the picture button. Create is in use. Opens on: the first character in the Name field.
- `picture-name-taken`: a message below the field says that an agent has this name. The field has a thick line and the focus. Opens on: Create with a name that the list has. The source shows this message in the validation message of the browser.
- `picture-created`: the form is closed. The new agent shows above the list, with its picture as its avatar. An agent with no picture has a picture mark. Opens on: Create with a new name. The source opens the page of the new agent and shows no such list.

#### Transitions

- `picture-closed` to `picture-empty`. Trigger: tap on the New agent button. Moves: below 600 px, the sheet rises from below the screen, with the animation `directory-enter`. 300 ms, cubic-bezier(0.23, 1, 0.32, 1). estimated. From 600 px, the dialog shows with the kit motion `open`. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). estimated.
- `picture-closed` to `picture-empty`. Trigger: the same tap. Moves: the scrim shows, with the animation `scrim-enter`. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured.
- `picture-empty` to `picture-filled`. Trigger: the first character in the Name field. Moves: the `background-color` and the `color` of the Create button, from quiet to full. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured.
- `picture-filled` to `picture-name-taken`. Trigger: tap on Create. Moves: while the finger is down, the button shrinks to `scale(0.96)` and its `background-color` changes. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured. The message shows at once.
- `picture-filled` to `picture-created`. Trigger: tap on Create. Moves: the same press on the button. Then the form leaves at once, and the scrim fades out with the animation `scrim-exit`. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured. The row of the new agent settles with the kit motion `layout`. 300 ms, cubic-bezier(0, 0, 0.2, 1). estimated.
- An open form to `picture-closed`. Trigger: tap on Cancel or Close, a press outside the form, Escape, or the release of a long drag on the sheet. Moves: the same `scrim-exit`. 120 ms, cubic-bezier(0.23, 1, 0.32, 1). measured.

#### Hard Cases

- No name: Create is not in use until the field has a character that is not a space. The source sends "Enter a name." to the browser's validation message if the form is sent with no name.
- Name in use: the source sends "Use a different name." to the browser's validation message. The sketch shows a message below the field, which each browser draws the same.
- Long name: the field takes at most 80 characters.
- Cancel with a name in the field: the source closes the form and asks no question. The next form is empty.
- Tall content: the sheet stops 48 px below the top of the screen. The dialog keeps at least 24 px to the top and to the bottom of the screen. The content scrolls. The head and the two buttons do not move.
- No picture: Create works with a name alone.
- Screen size: below 600 px, the form is a sheet with the full width and a grab handle. From 600 px, the form is a dialog in the centre, at most 480 px wide, with no grab handle. The page behind the form uses the full width of its column at each size. The source changes to the dialog at 736 px. The sketch changes at 600 px, as the kit does.
- Drag: below 600 px, a drag on the head moves the sheet down. A long drag or a fast drag closes the sheet. After a short drag, the sheet goes back. The dialog does not move.
- Error line: the dialog has a fixed distance from the top of the screen. So the form does not jump when the error line shows.
- Error and slow network: the source shows no such state. Create is immediate in the source.
- Choice of a picture: the sketch shows a sample message in place of the pictures of the device, and puts a crossed box in the frame.

#### Notes

- The frame for the picture is large and at the top. The person sees the picture before Create.
- A name alone is sufficient, and the picture is an option.
- Below 600 px, the sheet is that of `navigation/bottom-sheet`. From 600 px, the dialog has the look of the kit dialog. Cancel is at the left of the bottom, and Create is at the right.
- The sketch draws a crossed box in place of a picture.
- The source makes a new assistant and opens a chat with it after Create. The sketch makes an agent, and shows it above the list.
- The agent list is in `communication/messenger`. The sketch draws it as a plain box.
- The designer drew this pattern from `communication/create-an-agent`. The source shows a grid of shapes and colours, and no picture.
