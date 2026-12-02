# Comment sort

Captured: 2026-12-01, recorded by an agent. The form `select` is from public pictures of 2026-11-20.
Best for: a product where a post gets many comments, and a reader chooses the order: the oldest first, the newest first, or the most votes first.
Row opens: no rows. A choice sorts the comments below the control.
Related: `communication/reply-tree` is the library pattern with the sort list. `communication/comment-thread` is the library pattern of the comments that the control sorts. `communication/vote-control` gives the votes for the order "Top". `data/sort-heads` sorts the rows of a table by a column.

## States

- `oldest`: one line above the comments. At the left, it has the count of the comments in bold and the count of the replies. At the right, it has one control with 3 parts: "Oldest", "Newest" and "Top". "Oldest" is chosen. Opens on: the page loads.
- `newest`: "Newest" is chosen, and the newest comment is first. Opens on: a click on "Newest".
- `top`: "Top" is chosen, and the comment with the most votes is first. Opens on: a click on "Top".
- `select`: the word "Sort" and a list with "Best", "New" and "Old", at the left above the comments. Form `select`. Opens on: the page loads.

## Transitions

- `oldest` to `newest` or to `top`, and between each 2 of them. Trigger: a click on a part of the control, or an arrow key. Moves: the fill of the chosen part changes. 80 ms, cubic-bezier(0.65, 0, 0.35, 1). measured. Then the comments show in the new order at once.

## Hard cases

- Slow network: the source loads the page again for a new order, and a thin bar at the top of the window shows the load. The record has that bar with 300 ms. The sketch leaves it out.
- Narrow screen: the control goes below the counts, at the left.
- One comment: the capture shows no page with one comment, so it does not say if the control stays.
- A new load of the page: the source keeps the order in the address.

## Notes

- The control stands right above the comments that it sorts, and the counts say how many there are.
- The 3 orders are 3 parts of one control, so each order is one click away and the chosen one shows.
- Form `select`: use it when the product has more orders than fit in a line, or when the control stands in a narrow column.
- The source joins the 2 counts with a dot. The sketch puts each count in its own place.
- Parts of other patterns are plain boxes: the comments.
- Local components: `sketch-segmented soft` is the control with 3 parts.
