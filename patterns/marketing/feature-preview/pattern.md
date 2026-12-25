# Feature preview switcher

Captured: 2026-12-01, recorded by an agent
Best for: a visitor of a public product page reads 3 to 5 areas of a product one at a time, each with its own preview.
Platforms: web
Row opens: in place. A title in the list opens its lines of text and changes the preview beside the list.
Patterns: none
Related: `marketing/question-accordion` is a list that opens answers with no preview. `marketing/feature-preview` changes a preview from a row of tabs. `marketing/feature-preview` shows the steps of one task.

The section is split. The text column holds the title at its top and the list at its foot. The preview fills the other column. One item of the list is open at a time.

## States

- `default`: the first item is open. It has a dot before its title, a bold title, 3 lines of text and a text link. The other 3 items show only their titles. A rule is above each item. An underlined link to the demo is below the list. A round pause button is on the lower left corner of the preview. A dark line grows above the open item. It shows the time until the next item opens. Opens on: page load, the first title, or the run after the fourth item.
- `item-open`: the second item is open, and the first is closed. The preview shows the second area. Opens on: the second title, or the run after the first item.
- `item-open-3`: the third item is open. Opens on: the third title, or the run after the second item.
- `item-open-4`: the fourth item is open. The capture has no picture of this item. It works as the other items. Opens on: the fourth title, or the run after the third item.

## Transitions

- One item to a different item. Trigger: click on a title. Moves: the text of the new item opens, and the text of the old item closes. grid-template-rows, 300 ms, cubic-bezier(0, 0, 0.2, 1). measured.
- The run. Trigger: time. The next item opens 6 s after the last change, and the first item follows the fourth. A line above the open item grows from the start to the end in that time: `run_line`, 6000 ms, linear. estimated. The capture did not measure the run, so the time is the designer's choice.
- The preview changes with the item. The new preview comes in over the last preview: `preview_in`, 500 ms, cubic-bezier(0.22, 1, 0.36, 1). The last preview gets small and fades below it: `preview_out`, the same values. estimated. The capture did not measure the change of the preview.
- The new preview comes in from below when the new item is below the last item, or when the run opened it. If not, it comes in from above.

## Hard cases

- No layout shift: each text keeps the height of 3 lines. One text opens while one closes, so the list keeps its height. The link to the demo and the preview do not move.
- Narrow screen: the columns stack. The title and the list come first, and the preview follows. The agent drew this from the phone width of the kit, because the capture has no phone picture of this section.
- Pause: the round button stops the run and changes to a play button. The line goes. The play button starts the time of the open item again.
- A person reads an item: the pointer in the list holds the time, and the line stops where it is. The time goes on when the pointer leaves the list. The keyboard focus in the list holds the time in the same way.
- A click on a title: the item opens, and its time starts again. The run goes on.
- Touch screen: a touch does not hold the time. The pause button stops the run.
- The focus in a run: when the run changes the item, the focus stays on the same control, such as the pause button.
- Mirrored form: a second section of the source puts the preview at the start and the text at the end. The sketch draws one form.
- Keyboard: each title is a button. The focus stays on the title after the change. The keyboard focus shows the focus outline. A pointer click on a title shows no outline, because the dot and the bold title mark the item.
- Reduced motion: the text opens at once, and the preview changes at once. The run is off, and the round button is a play button. The person can start the run. Then the items change with no motion and no line.
- Slow network and errors: the source shows no loading state of the preview.

## Notes

- The switcher rows are the kit class `sketch-disclosure`: one row per feature, its text opens in place.
- Keep at most 5 items. Keep each text to 3 lines, so that the list keeps its height.
- Keep one item open at each time. A click on the open title does not close it.
- The dot, the bold title and the open text mark the same item. The source uses all 3.
- The sketch has one part that the kit lacks: `sketch-media-button`. It adds the glyphs `play` and `pause`.
- The owner found that the play did not work: the play buttons of `steps-carousel` and `wide-slides` changed only their icon. Now each play button starts a play with a line of time, and its pause button stops it.
- The owner asked for a run that works and for a stronger motion of the preview. The run and its pause button are one feature. A list that moves with no pause button fails a person who reads slowly.
- Keep the time of an item long enough to read its 3 lines. The line is the only sign of the time, so keep it on the open item.
- In the sketch, the run changes the address of the page, because each item is a state. It adds no step to the history of the browser.
- The words and the names of the areas are sample content. The product pictures of the source are not in the sketch.

## Variations

### `tabs` — Feature preview tabs
File: sketch-tabs.html

Best for: a visitor of a public product page compares 4 or 5 areas of a product in one place, each with a wide preview.

Row opens: in place. A tab shows its preview and its caption below the row of tabs.

Related: `data/catalog` is a row of tabs over records in an app. `marketing/feature-preview` changes a preview from a list at its side. `marketing/feature-preview` shows steps with a counter.

#### States

- `tabs-default`: a title of 2 lines in the middle. A row of 4 text tabs follows in the middle, and the first tab has a line below it. One wide preview is below the tabs. A caption is below the preview in the middle: a bold title and 2 lines of muted text. Opens on: page load, or the first tab.
- `tabs-people`: the second tab has the line. The preview and the caption show the second area. The source shows no such state: the capture has only the first tab. The agent drew it from the first tab. Opens on: the second tab.
- `tabs-reports`: the third tab has the line. The source shows no such state. Opens on: the third tab.
- `tabs-rules`: the fourth tab has the line. The source shows no such state. The agent drew it, so that each tab works. Opens on: the fourth tab.

#### Transitions

- The capture measured no transition between the tabs. `transitions.json` is empty. Each change shows at once in the sketch.

#### Hard Cases

- No layout shift: the preview has a fixed ratio, and the caption keeps the height of the longest caption. The tabs do not move.
- Narrow screen: the row of tabs scrolls sideways inside its own box when it does not fit. The preview is less wide and taller. The agent drew this, because the capture has no phone picture of this section.
- 5 tabs: one page of the source has 5 tabs in the row. The layout is the same.
- Keyboard: the row is a tab list. The arrow keys move between the tabs, and the focus stays on the tab.
- Slow network and errors: the section loads with the page. The source shows no loading state and no error state.

#### Notes

- Keep a tab to one or 2 words. The caption holds the sentence.
- Keep the caption below the preview and in the middle. The source has no text beside the preview.
- The tabs are the tabs of the kit, in the middle of the row.
- The words, the names and the numbers are sample content. The pictures of the source are not in the sketch.

### `steps-carousel` — Product tour carousel
File: sketch-steps-carousel.html

Best for: a visitor of a public product page follows the 3 steps of one task, with one large preview for each step.

Row opens: in place. A step, or an arrow button, shows the preview of that step in the same place.

Related: `marketing/feature-preview` moves a row of wide slides. `marketing/feature-preview` changes a preview from a row of tabs. `data/fact-cards#card-strips` is a row of cards that scrolls sideways.

#### States

- `steps-carousel-default`: a title in the middle, then the preview of the first step with a round play button on its lower left corner. The 3 steps are below, each with a title and 2 or 3 lines of text. The first step has dark text, and the other steps are muted. The counter shows "01 / 03". The arrow before is off. Opens on: page load, the first step, or the arrow before on the second step.
- `steps-carousel-slide-next`: the preview of the second step. The second step has dark text. The counter shows "02 / 03", and the 2 arrows are on. Opens on: the next arrow on the first step, or the second step.
- `steps-carousel-slide-pick`: the preview of the third step. The third step has dark text. The counter shows "03 / 03". Opens on: the third step, or the next arrow on the second step.

#### Transitions

- One step to a different step. Trigger: click on a step or on an arrow. Moves: the new number of the counter comes in from below, with the animation `P9cRfq_in-from-below`. 500 ms, cubic-bezier(0.33, 1, 0.68, 1). measured.
- The capture did not measure the change of the preview. The sketch changes it at once.
- The play. Trigger: the round play button of the preview. Moves: a line at the foot of the preview grows from the start to the end: `run_line`, 6000 ms, linear. estimated. Then the next step opens and its line starts, and the first step follows the third. The capture did not press the button, so the time is the designer's choice.
- The text of the steps changes its ink at once.

#### Hard Cases

- No layout shift: the preview has a fixed ratio, and the 3 steps are always in view. Only the ink of the steps, the number and the preview change.
- Ends: the arrow before is off on the first step. A picture of the source shows this. The sketch also turns the next arrow off on the last step. The capture has no picture that proves this.
- Narrow screen: the 3 steps stack below the preview. The agent drew this, because the capture has no phone picture of this section.
- Play: the round button starts the play and changes to a pause button. The play goes through the 3 steps until the person stops it. A click on a step or on an arrow in the play opens that step, and its time starts again.
- Pause: the pause button stops the play, the line goes, and the step stays. The play button starts the time of that step again.
- The focus in the play: when the play changes the step, the focus stays on the same control, such as the pause button.
- Keyboard: each step and each arrow is a button. The focus stays on the control after the change. When an arrow turns off, the focus goes to the other arrow.
- Reduced motion: the new number shows at once. The play still changes the steps, with no line.
- Slow network and errors: the section loads with the page. The source shows no loading state and no error state.

#### Notes

- Keep the 3 steps in view at each time. The visitor reads all 3 titles before the first click.
- Keep the counter with 2 digits, such as "01 / 03", so that its width does not change.
- The name `P9cRfq_in-from-below` is the name of the animation in the source. Keep it, because the comparison of the durations uses it.
- The sketch has 2 parts that the kit lacks: `sketch-media-button` and `sketch-icon-button soft`. It adds the glyphs `play` and `pause`.
- The words, the names and the numbers are sample content. The pictures of the source are not in the sketch.

### `wide-slides` — Wide feature carousel
File: sketch-wide-slides.html

Best for: a visitor of a public product page reads 2 to 4 benefits in turn, each on one wide slide with a large claim and a preview.

Row opens: in place. An arrow button moves the row of slides by one slide.

Related: `marketing/feature-preview` keeps all steps in view below one preview. `data/fact-cards#card-strips` is a row of small cards that scrolls sideways. `marketing/customer-story-carousel` changes one card in place.

#### States

- `wide-slides-default`: a title and one line of lead in the middle. The first slide follows, at the width of the text column. The start of the second slide shows at the edge of the page. A slide is a filled card with a claim of 3 or 4 lines in large text at its start and a preview at its end. A preview that moves has a round play button on its lower left corner. The counter shows "01 / 03". The arrow before is off. Opens on: page load, or the arrow before on the second slide.
- `wide-slides-next`: the second slide is in view. The end of the first slide and the start of the third slide show at the 2 edges. The counter shows "02 / 03". The source shows no such state: its picture of this step shows a different section. The agent drew it from the first slide. Opens on: the next arrow.
- `wide-slides-last`: the third slide is in view, and the next arrow is off. The source shows no such state. The agent drew it, so that each arrow works. Opens on: the next arrow on the second slide.

#### Transitions

- The capture measured no motion of the slides. The sketch moves the row at once.
- The play. Trigger: the round play button of a preview. Moves: a line at the foot of that preview grows from the start to the end: `run_line`, 6000 ms, linear. estimated. At the end, the line goes and the button is a play button again. The capture did not press the button, so the time is the designer's choice.

#### Hard Cases

- No layout shift: each slide has the same width and height. The counter and the arrows do not move.
- Ends: the arrow before is off on the first slide. A picture of the source shows this. The sketch also turns the next arrow off on the last slide. The capture has no picture that proves this.
- Narrow screen: the claim is above the preview in the slide. The next slide still shows at the edge. The agent drew this, because the capture has no phone picture of this section.
- Slides out of view: a slide that is not the shown slide takes no focus and no click.
- Play: the button plays the preview of its own slide one time and changes to a pause button. The pause button stops the play, and the line goes. An arrow to another slide also stops the play, so a preview out of view never plays.
- Extra button: one page of the source puts a main button to the demo at the end of the row of the counter.
- Title at the start: one page of the source puts the title and the lead at the start, not in the middle.
- Slow network and errors: the section loads with the page. The source shows no loading state and no error state.

#### Notes

- Keep the next slide in view at the edge. It tells the visitor that the row moves.
- Keep the counter with 2 digits, such as "01 / 03", so that its width does not change.
- The sketch has 2 parts that the kit lacks: `sketch-media-button` and `sketch-icon-button soft`. It adds the glyphs `play` and `pause`.
- The words, the names and the numbers are sample content. The pictures of the source are not in the sketch.
