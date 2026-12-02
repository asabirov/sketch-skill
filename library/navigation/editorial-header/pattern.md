# Editorial header

Captured: 2026-12-01, recorded by an agent
Best for: a reader of a publication with 10 to 15 topics goes to one topic, or searches all stories, from each page.
Row opens: a new page. A topic link opens the page of that topic, and the search opens the page of the results.
Related: `navigation/site-mega-menu` is the panel of the site header above this bar. `navigation/topics-tree` is a tree of topics at the side of an app.

The bar of the publication has a "Topics" button and a search button. Each button opens a panel at the full width of the page, below the bar and above the page. One panel closes the other.

## States

- `closed`: the bar of the publication is below the site header. It has the name of the publication at the start, 3 links in the middle, and the "Topics" button with a chevron and the search button at the end. Opens on: page load, the open button while its panel is open, the Escape key, or a click on the dimmed page.
- `topics-open`: a panel at the full width of the page is below the bar and above the page. The page below it is dimmed. The "Topics" button has a wash, and its chevron points up. The panel has a small title, 13 topic links in 2 columns and a small soft button to all stories. After a vertical rule, 2 cards show 2 topics, each with a picture, a bold name and 2 lines of text. Opens on: the "Topics" button.
- `search-open`: a panel at the full width of the page is below the bar and above the page. The page below it is dimmed, and the search button of the bar has a wash. The panel holds one large field with a line below it. The placeholder is "Search". A search button is at the end of the field. The focus is in the field. Opens on: the search button of the bar, or the clear button.
- `search-typed`: the field holds the text of the reader. A clear button shows before the search button. Opens on: text in the field.

## Transitions

- `closed` to `topics-open`. Trigger: click on "Topics". Moves: the panel grows down from the bar. clip-path: 300 ms, cubic-bezier(0.2, 1, 0.4, 1). measured. The dim of the page comes in with opacity: 300 ms, cubic-bezier(0.4, 0, 0.2, 1). measured.
- `closed` to `search-open`. Trigger: click on the search button of the bar. Moves: the panel grows down from the bar. clip-path: 300 ms, cubic-bezier(0.2, 1, 0.4, 1). measured.
- Open to `closed`. Trigger: click on the open button, the Escape key, or a click on the dimmed page. Moves: the panel closes up to the bar. clip-path: 300 ms, cubic-bezier(0.6, 0, 0.8, 0). measured. The dim of the page goes out with opacity: 300 ms, cubic-bezier(0.4, 0, 0.2, 1). measured.
- The chevron of the "Topics" button turns over 300 ms in the source. measured. The sketch turns it at once.
- The clear button shows and hides at once.

## Hard cases

- No layout shift: the panel is above the page, and it takes no room in the layout. The bar does not move. The clear button shows before the search button, so the search button does not move.
- Narrow screen: the 3 links of the bar go to a second row. The 2 cards go below the links in the topic panel, and the panel scrolls when it is taller than the screen. The search field takes the full width, and its text is smaller. The agent drew these, because the capture has no phone picture of this section.
- Many topics: the links fill 2 columns of the same length. The source shows 13 topics.
- One panel at a time: the "Topics" button opens the topic panel, and the search button opens the search panel, in the same place. A click on one while the other is open closes the first.
- Search results: the capture did not send a search, so the record has no state for the results. The sketch shows a toast that names the page of the results.
- Keyboard: the focus goes to the field when the search panel opens. The Enter key sends the search. The Escape key closes the panel, and the focus goes back to the button that opened it. A closed panel takes no focus.
- Reduced motion: the panels open and close at once.
- Slow network and errors: the section loads with the page. The source shows no loading state and no error state.

## Notes

- Keep the topic names to one or 2 words, so that the 2 columns stay narrow.
- Use the 2 cards for the 2 topics that most readers want.
- Keep the search panel to the one field. The reader came to type. Make the text of the field large.
- Before you build, decide the page of the search results and its empty state. Ask for a capture of that page.
- The sketch has parts that the kit lacks: `sketch-nav-trigger`, `sketch-button soft` with `pill` and a small size, and `sketch-input-group` in the form `line`, with 2 `sketch-addon` buttons after the value.
- The words, the names and the numbers are sample content. The pictures of the source are not in the sketch.
