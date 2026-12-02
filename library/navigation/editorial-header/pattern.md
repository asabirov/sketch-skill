# Editorial topic menu

Captured: 2026-12-01, recorded by an agent
Best for: a reader of a publication with 10 to 15 topics goes to one topic from each page.
Row opens: a new page. A topic link opens the page of that topic.
Related: `navigation/site-mega-menu` is the panel of the site header above this bar. `navigation/editorial-header` opens from the same bar. `navigation/topics-tree` is a tree of topics at the side of an app.

The bar of the publication has a "Topics" button. It opens a wide panel with the topic links and 2 topic cards.

## States

- `closed`: the bar of the publication is below the site header. It has the name of the publication at the start, 3 links in the middle, and the "Topics" button with a chevron and the search button at the end. Opens on: page load, the "Topics" button while the panel is open, the Escape key, or a click on the dimmed page.
- `topics-open`: a panel at the full width of the page is below the bar and above the page. The page below it is dimmed. The "Topics" button has a wash, and its chevron points up. The panel has a small title, 13 topic links in 2 columns and a small soft button to all stories. After a vertical rule, 2 cards show 2 topics, each with a picture, a bold name and 2 lines of text. Opens on: the "Topics" button.

## Transitions

- Closed to open. Trigger: click on "Topics". Moves: the panel grows down from the bar. clip-path: 300 ms, cubic-bezier(0.2, 1, 0.4, 1). measured. The dim of the page comes in with opacity: 300 ms, cubic-bezier(0.4, 0, 0.2, 1). measured.
- Open to closed. Trigger: click on "Topics", the Escape key, or a click on the dimmed page. Moves: the panel closes up to the bar. clip-path: 300 ms, cubic-bezier(0.6, 0, 0.8, 0). The capture measured this easing when the search panel closed. The 2 panels use the same part.
- The chevron of the button turns over 300 ms in the source. measured. The sketch turns it at once.

## Hard cases

- No layout shift: the panel is above the page, and it takes no room in the layout. The bar does not move.
- Narrow screen: the 3 links of the bar go to a second row. The 2 cards go below the links in the panel, and the panel scrolls when it is taller than the screen. The agent drew this, because the capture has no phone picture of this section.
- Many topics: the links fill 2 columns of the same length. The source shows 13 topics.
- Search: the search button of the same bar opens `navigation/editorial-header` in the same place. Only one panel is open at a time.
- Keyboard: the Escape key closes the panel, and the focus goes back to the "Topics" button. A closed panel takes no focus.
- Reduced motion: the panel opens and closes at once.
- Slow network and errors: the section loads with the page. The source shows no loading state and no error state.

## Notes

- Keep the topic names to one or 2 words, so that the 2 columns stay narrow.
- Use the 2 cards for the 2 topics that most readers want.
- The sketch has 2 parts that the kit lacks: `sketch-nav-trigger`, and `sketch-button soft` with `pill` and a small size.
- The words, the names and the numbers are sample content. The pictures of the source are not in the sketch.

## Variations


