# Editorial article

Captured: 2026-12-01, recorded by an agent
Best for: a reader of a publication reads one long story, sees who wrote it, shares it and goes on to a related story.
Platforms: web
Row opens: a new page. A related story opens its article.
Patterns: navigation/editorial-header; navigation/site-directory-footer; navigation/site-mega-menu
Related: `marketing/editorial-index` is the home of the publication. `marketing/article-card-carousel` is a row of stories. `data/record-summary` is a page of one item in an app. `communication/reply-tree` is the place for replies below a text.

The page of one story. A split cover is above a narrow column of facts and one reading column. Related stories end the page.

## States

- `default`: the cover is split in 2. The category, the title on 3 lines and 2 lines of lead are in the middle of the first half. The picture of the story is the second half. A rule follows. Below it, a narrow column at the start holds the author with a link, the role of the author, the date, and a row of 4 icon buttons. The first button copies the link, and the other 3 share the story on a social network. The text of the story is one reading column in the middle of the page. It ends with 3 blocks, each below a rule: the author, 3 tags as chips, and the row of share buttons again. Related stories end the page: a title at the start, a small soft button at the end, and 4 story cards side by side. Opens on: a link to the story.
- `copied`: the copy button of the narrow column has a wash, and its icon is a check. A screen reader hears "The link is copied." The picture of the source shows only the wash on the button. The agent drew the check, so that the state does not depend on the wash alone. Opens on: the copy button. The button changes in its place.

## Transitions

- The capture measured no transition of the page. `transitions.json` is empty. In the source, the wash of the button changes over 300 ms. measured. The sketch changes it at once.

## Hard cases

- No layout shift: the copy button keeps its size and its place when its icon changes.
- Share buttons: the source shows the marks of 3 social networks. The sketch draws one general share icon 3 times, because a sketch has no brand marks.
- Extra link: the source has one more link below the share row, to a service of a search company. The sketch leaves it out.
- Narrow screen: the cover stacks, with the words first. The facts of the author are above the text. The related stories are in 2 columns. The agent drew this, because the capture has no phone picture of this section.
- Long story: the picture of the source after a scroll shows the same top of the page. The capture does not show if the narrow column stays in view. The sketch lets it scroll with the page.
- Note marks: the text has small note marks. The notes are in the footer of the site.
- Keyboard: each share control is a button with a label. The focus stays on the copy button after the copy.
- Slow network and errors: the section loads with the page. The source shows no loading state and no error state.

## Notes

- Keep the reading column to about 62 characters in a line.
- Put the facts of the author at the start of the story and again at its end. The reader meets them where the reader decides to trust the text.
- Show the share row 2 times: at the start for a reader who shares at once, and at the end for a reader who read the story.
- The sketch has 2 parts that the kit lacks: `sketch-icon-button quiet`, and `sketch-button soft` with `pill` and a small size. It adds the glyph `share`.
- The words, the names and the numbers are sample content. The pictures of the source are not in the sketch.
