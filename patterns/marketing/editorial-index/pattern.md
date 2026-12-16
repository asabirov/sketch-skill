# Editorial index

Captured: 2026-12-01, recorded by an agent
Best for: a reader of the home of a publication sees the newest story first and finds the other stories by section and by topic.
Row opens: a new page. A story opens its article, and a topic opens its list of stories.
Related: `marketing/article-card-carousel` is the row of stories of one section. `marketing/editorial-article` is the page of one story. `communication/discussions` is a feed of cards by topic in an app. `account/waitlist` takes an email address in the same way. `navigation/editorial-header` and `navigation/editorial-header` open from the bar of the page.

The home of a publication. The lead story and 4 smaller stories are at the top. Sections with a title, the feature stories and a grid of all topics follow.

## States

- `default`: the title of the publication in the middle, on 2 lines. The lead story is at the start: a large picture, a small category, a title, one line of text and the author. 4 smaller stories are at the end in a grid of 2 by 2, each with a picture, a category, a title and the author. A filled box follows, with a short title, one line of text and an email field with a round send button inside its end. 3 sections follow. Each section starts with a title of 2 or 3 lines in the middle and a small soft button. The first section holds a row of stories. The second section holds a wide feature story, with its category, its title and its author in the middle of a picture at the full width, and then a row of stories. The third section holds a split feature story, with the text at the start and the picture at the end, and then 4 small stories side by side. The page ends with all topics: a title at the start, a small soft button at the end, and a grid of 8 topics. A topic is a small picture, a bold name and one line of text. Opens on: the link to the publication.

## Transitions

- The page has no transition. `transitions.json` is empty.

## Hard cases

- Narrow screen: the lead story is above the grid of the smaller stories. The grid keeps 2 columns. The split feature story stacks, and the topics are in one column. The agent drew this, because the capture has no phone picture of this section.
- Email box: the capture did not send the form. The source shows no error state and no success state. The sketch shows a toast for each. The agent drew the 2 toasts.
- Rows of stories: each row is `marketing/article-card-carousel`. The sketch draws a box with the name of that pattern in its place.
- Words on a picture: in the wide feature story, the words are on the picture. Check the contrast of the words on each picture. The sketch puts a plain fill behind the words.
- Missing picture: each picture keeps a fixed ratio, so the page does not move when it loads.
- Slow network and errors: the section loads with the page. The source shows no loading state and no error state.

## Notes

- Give the lead story the half of the row. It is the one story that the editors chose.
- Start each section with a title that says what the reader gets, and a small button to all stories of the section.
- Use the 2 forms of the feature story in turn, so that 2 sections do not look the same.
- The source shows 14 topics in the grid. The sketch shows 8.
- The sketch has 2 parts that the kit lacks: `sketch-button soft` with `pill` and a small size, and `sketch-input-group` in the form `pill`, with a round `sketch-addon` button after the field.
- The words, the names and the numbers are sample content. The pictures of the source are not in the sketch.
