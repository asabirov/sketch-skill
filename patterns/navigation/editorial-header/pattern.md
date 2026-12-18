# Editorial header

Captured: 2026-12-01, recorded by an agent
Best for: a reader of a publication with 10 to 15 topics goes to one topic from each page.
Platforms: web
Row opens: a new page. A topic link opens the page of that topic.
Patterns: marketing/editorial-index; navigation/site-mega-menu
Related: `communication/channels` is a tree of topics at the side of an app.

The bar of the publication has a "Topics" button. The button opens a panel at the full width of the page, below the bar and above the page.

## States

- `closed`: the bar of the publication is below the site header. It has the name of the publication at the start, 3 links in the middle, and the "Topics" button with a chevron at the end. Opens on: page load, the open button while its panel is open, the Escape key, or a click on the blurred page.
- `topics-open`: a panel at the full width of the page is below the bar and above the page. The page below it is blurred. The "Topics" button has a wash, and its chevron points up. The panel has a small title, 13 topic links in 2 columns and a small soft button to all stories. After a vertical rule, 2 cards show 2 topics, each with a picture, a bold name and 2 lines of text. Opens on: the "Topics" button.

## Transitions

- `closed` to `topics-open`. Trigger: click on "Topics". Moves: the panel grows down from the bar. clip-path: 300 ms, cubic-bezier(0.2, 1, 0.4, 1). measured. The blur of the page comes in with opacity: 300 ms, cubic-bezier(0.4, 0, 0.2, 1). measured.
- Open to `closed`. Trigger: click on the open button, the Escape key, or a click on the blurred page. Moves: the panel closes up to the bar. clip-path: 300 ms, cubic-bezier(0.6, 0, 0.8, 0). measured. The blur of the page goes out with opacity: 300 ms, cubic-bezier(0.4, 0, 0.2, 1). measured.
- The chevron of the "Topics" button turns over 300 ms in the source. measured. The sketch turns it at once.

## Hard cases

- No layout shift: the panel is above the page, and it takes no room in the layout. The bar does not move.
- Narrow screen: the 3 links of the bar go to a second row. The 2 cards go below the links in the topic panel, and the panel scrolls when it is taller than the screen. The agent drew these, because the capture has no phone picture of this section.
- Many topics: the links fill 2 columns of the same length. The source shows 13 topics.
- Keyboard: the Escape key closes the panel, and the focus goes back to the button that opened it. A closed panel takes no focus.
- Reduced motion: the panel opens and closes at once.
- Slow network and errors: the section loads with the page. The source shows no loading state and no error state.

## Notes

- Keep the topic names to one or 2 words, so that the 2 columns stay narrow.
- Use the 2 cards for the 2 topics that most readers want.
- The sketch has parts that the kit lacks: `sketch-nav-trigger`, and `sketch-button soft` with `pill` and a small size.
- The words, the names and the numbers are sample content. The pictures of the source are not in the sketch.
