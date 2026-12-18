# Help center home

Captured: 2026-12-01, recorded by an agent
Best for: a customer looks for the help article of one task, by search or by the section of the product.
Platforms: web
Row opens: a new page. A card opens its article.
Patterns: none
Related: `marketing/question-accordion` gives the answer in place, for 10 questions or less. `docs/api-navigation` is a filter above a long side list. `communication/channels` is a side list of topics in a chat product.

The home of a help center. One search field is above a list of sections and the article cards of the open section.

## States

- `default`: a small header has the mark, the words "Help center", a rule, and one link for each of 4 products. The link of this help center has a wash. The title is at the start of the column. One search field at the full width of the column is below it, with a search icon before the text. Below the field, the page has 2 columns. The narrow column has a small label "Sections" and 16 rows, each with an icon before the name of its section. The row of the first section has a wash. The wide column has the name of that section and its 9 articles as cards in 2 columns. A card is the title of the article and a chevron at its end. A title that is too long stops after 2 lines. Opens on: the link to the help center.
- `projects`: the second section is open. Its row has the wash, and the wide column has its name and its 5 articles. The source shows no such state. The capture has one picture of the page, with the first section open. The agent drew the change in place, because each section row must work. Opens on: the row of a section.

## Transitions

- The capture measured no transition of the page. `transitions.json` is empty. The sketch changes the section at once.

## Hard cases

- No layout shift: the header, the search field and the list of the sections do not move when the section changes. Only the cards change.
- Search results: the capture did not send a search, and the later capture of the help center met a security check. The earlier sketch showed a state with no results. The source shows no such state, so this sketch does not draw it. The Enter key shows a toast that names the page of the results.
- Section pages: the pictures do not show if a section row changes the cards in place or opens a new page.
- Long title: a title stops after 2 lines, with 3 dots. The full title is on the page of the article.
- Odd count: with an odd count of articles, the last card is alone in its row and keeps the width of one column.
- Many sections: the source has 19 sections in one list with no groups.
- Narrow screen: the list of the sections is above the cards, and the cards are in one column. The agent drew this, because the capture has no phone picture of this page.
- Icons: the icon of a section is a help to the eye. The name is the label.
- Slow network and errors: the source shows no loading state and no error state.

## Notes

- Put the search field first. Most customers come with a question in words.
- Name each section after a part of the product, as the menu of the product does.
- Show the first section open, so that the page is never empty.
- The sketch has 2 parts that the kit lacks: `sketch-input-group` with a `sketch-addon` before the field, and `sketch-row-card`. It adds 11 glyphs for the sections.
- The words, the names and the code are sample content.
