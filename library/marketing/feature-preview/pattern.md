# Feature preview switcher

Captured: 2026-12-01, recorded by an agent
Best for: a visitor of a public product page reads 3 to 5 areas of a product one at a time, each with its own preview.
Row opens: in place. A title in the list opens its lines of text and changes the preview beside the list.
Related: `marketing/question-accordion` is a list that opens answers with no preview. `marketing/feature-preview` changes a preview from a row of tabs. `marketing/feature-preview` shows the steps of one task.

The section is split. The text column holds the title at its top and the list at its foot. The preview fills the other column. One item of the list is open at a time.

## States

- `default`: the first item is open. It has a dot before its title, a bold title, 3 lines of text and a text link. The other 3 items show only their titles. A rule is above each item. An underlined link to the demo is below the list. A round pause button is on the lower left corner of the preview. Opens on: page load, or the first title.
- `item-open`: the second item is open, and the first is closed. The preview shows the second area. Opens on: the second title.
- `item-open-3`: the third item is open. Opens on: the third title.
- `item-open-4`: the fourth item is open. The capture has no picture of this item. It works as the other items. Opens on: the fourth title.

## Transitions

- One item to a different item. Trigger: click on a title. Moves: the text of the new item opens, and the text of the old item closes. grid-template-rows, 300 ms, cubic-bezier(0, 0, 0.2, 1). measured.
- The preview changes at once in the sketch. The capture did not measure the change of the preview.

## Hard cases

- No layout shift: each text keeps the height of 3 lines. One text opens while one closes, so the list keeps its height. The link to the demo and the preview do not move.
- Narrow screen: the columns stack. The title and the list come first, and the preview follows. The agent drew this from the phone width of the kit, because the capture has no phone picture of this section.
- Pause: the round button stops the motion of the preview and changes to a play button. The sketch changes only the button, because its preview is a still box.
- Mirrored form: a second section of the source puts the preview at the start and the text at the end. The sketch draws one form.
- Keyboard: each title is a button. The focus stays on the title after the change.
- Reduced motion: the text opens at once.
- Slow network and errors: the source shows no loading state of the preview.

## Notes

- Keep at most 5 items. Keep each text to 3 lines, so that the list keeps its height.
- Keep one item open at each time. A click on the open title does not close it.
- The dot, the bold title and the open text mark the same item. The source uses all 3.
- The sketch has one part that the kit lacks: `sketch-media-button`. It adds the glyphs `play` and `pause`.
- The words and the names of the areas are sample content. The product pictures of the source are not in the sketch.

## Variations

- `switcher`: the states of the variation `switcher`.
- `tabs`: the states of the variation `tabs`.
- `steps-carousel`: the states of the variation `steps-carousel`.
- `wide-slides`: the states of the variation `wide-slides`.
