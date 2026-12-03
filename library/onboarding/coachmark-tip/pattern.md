# Coachmark tip

Captured: 2026-12-01, recorded by an agent
Best for: a product that adds a new part to a screen that people already know. One tip points at the new part until the person closes it.
Row opens: no rows.
Related: `navigation/product-switcher` is the part that the first tip points at, and `layouts/app-frame` is the frame around it. `navigation/sidebar-bookmarks` teaches with a help window that the person opens. This tip shows without a request.

## States

- `tip-open`: a filled tip after the new part, over the page. The part is the product switcher at the top of the side navigation. The tip has a title in bold, one sentence and a close button. A short line with a dot at its end goes from the middle of the tip to the part. The page stays usable. Opens on: the first visit after the part is new.
- `tip-with-link`: the second form of the tip, for a part that has its own page. The part is a column head of a table, and the tip is before it, over the columns on its left. The tip has a link with a chevron at its end that opens the part. Opens on: the first visit after the part is new.
- `dismissed`: the tip is gone, and the page is as before. Opens on: the close button, or the link of the tip. The capture did not close the tip, so the agent drew this state.

## Transitions

- `tip-open` or `tip-with-link` to `dismissed`. Trigger: a click on the close button. Moves: the tip goes at once. 0 ms, none. estimated. The capture did not close the tip, and the recorder read no transition on the tip.

## Hard cases

- Each page: the tip shows on each page that has the part, until the person closes it one time. Then it does not show again, on each device of the person.
- Two tips: the source shows two tips on one page, one for each new part. Each tip closes alone.
- Covered parts: the tip lies over the page and covers what is under it, such as a column of the table. It takes no space, so no part moves when it goes.
- Narrow screen: the tip goes below the part, and the line points up. The capture has no narrow screen, so the agent drew this layout.
- Long text: the tip has a largest width of 280 px and at most 3 lines of text. More text belongs on a help page, and the tip gets a link.
- Keyboard: the tip does not take the focus. The close button is the next stop after the part.

## Notes

- The tip does not block the page. A person can ignore it and work, which a tour with a dimmed page does not allow.
- The filled look is different from each menu and each panel of the product. So the tip reads as a note, and not as a part of the screen.
- The line with the dot names exactly one control. Without it, a tip next to a group of controls is not clear.
- Form `tip-open`: use it for a new control that the person only has to notice.
- Form `tip-with-link`: use it when the new part has its own page or its own panel, so the tip can open it.
- The side navigation, the top bar and the page are plain boxes. `layouts/app-frame` draws them.
- Local components: `sketch-tip` is the filled tip with its line and dot. `sketch-segmented soft` is the switcher on a pale track. `sketch-dot` is the small dot on a toggle button of the switcher.
- Drawn by the agent: the `dismissed` state and the narrow layout, because the capture has neither.
- Parts of the source that the sketch leaves out: the text of the source's tips.
