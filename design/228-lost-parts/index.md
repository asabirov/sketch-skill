# Pictures of the 29 lost parts (issue 228)

Issue: https://github.com/asabirov/sketch-skill/issues/228

This folder holds 34 pictures.
29 pictures show the lost parts, one for each record of the issue.
5 pictures show what main has now for the records of part A.
Main is commit `f99af2f` (v0.44.0).

## How the pictures were made

- Each picture comes from the old HTML of the record, at the source commit in its line.
- The source commit is the parent of the commit that removed the part. One group of B02 comes from the branch `proposal/analytics-dashboard-grid`.
- The browser was the headless Chromium of `agent-browser`, with a window 1440 px wide and 900 px high.
- A page that is longer than the window was drawn in a window as high as the page.
- Each state has its state id as a label above it.
- The pages had reduced motion on, so each state shows its end position.
- The pictures use 64 colours to keep the files small.

## A. Parts lost in the fold of PR #97

All 13 records come from commit `524efe5`, the parent of the commit of PR #97.
PR #97 removed each record as a whole, so each picture shows all its states.
The hard cases and the notes of each record are text. They are in `patterns/<record>/pattern.md` at commit `524efe5`.

| File | Record | Lost states | Source commit | What the part shows | Compare with |
| --- | --- | --- | --- | --- | --- |
| `A01-accepted-answer.png` | `communication/accepted-answer` | `answer` | `524efe5` | The thread of the accepted answer has a thicker frame, and its foot line starts with the badge "Marked as answer". | `MAIN-discussions.png` |
| `A02-answer-excerpt.png` | `communication/answer-excerpt` | `excerpt`, `jumped` | `524efe5` | A grey box below the question shows who gave the accepted answer, its first lines and the link "View full answer". | `MAIN-discussions.png` |
| `A03-answered-mark.png` | `communication/answered-mark` | `answered`, `unanswered`, `jumped` | `524efe5` | A badge below the title of a question says "Answered by" with a name, or "Unanswered". | `MAIN-discussions.png` |
| `A04-comment-sort.png` | `communication/comment-sort` | `oldest`, `newest`, `top`, `select` | `524efe5` | One line above the comments has their count and a control for the order: "Oldest", "Newest" or "Top". | `MAIN-discussions.png` |
| `A05-forum.png` | `communication/forum` | `list`, `sorted`, `tag-filter`, `search`, `search-none`, `post`, `comment-sent`, `new-post`, `posted`, `empty` | `524efe5` | A list of posts with search, sort and tag filter, the page of one post with its comments, and the form for a new post. | `MAIN-discussions.png` |
| `A06-sticky-thread-head.png` | `communication/sticky-thread-head` | `top`, `scrolled` | `524efe5` | When the reader scrolls a long thread, a head with the title and the state of the thread stays at the top of the window. | `MAIN-discussions.png` |
| `A07-thread-closed-note.png` | `communication/thread-closed-note` | `open`, `archived`, `locked` | `524efe5` | One line at the message field says that the thread is archived or locked, and what opens it again. | `MAIN-discussions.png` |
| `A08-channel-thread-panel.png` | `communication/channel-thread-panel` | 18 states: `channel`, `thread-open`, `thread-empty`, `thread-closed`, `reply-sent`, `narrow-channel`, `narrow-thread`, `narrow-dragging`, `card-unread`, `thread-loading`, `thread-error`, `reply-failed`, `quote-deleted`, `thread-archived`, `thread-locked`, `more-menu`, `notify-menu`, `channel-empty` | `524efe5` | A channel with thread cards and a thread panel at its right, with the loading, error, failed-reply, archived, locked, menu and narrow-window states. | `MAIN-thread-panel.png`, `MAIN-split-panel.png`, `MAIN-channels.png` |
| `A09-thread-card.png` | `communication/thread-card` | `count`, `last-reply`, `empty`, `unread` | `524efe5` | A card below a channel message shows the thread name, a link to the thread, its last reply and a mark for new replies. | `MAIN-channels.png` |
| `A10-channel-threads.png` | `navigation/channel-threads` | Base: `tree`, `thread`, `tree-selected`, `empty`. Variation `collapsible`: 4 states. Variation `side-pane`: 3 states. | `524efe5` | A list of channels with their threads on a tree line, in 3 forms: plain, with channels that fold, and with a side pane. | `MAIN-channels.png` |
| `A11-comment-row.png` | `communication/comment-row` | `row`, `role-mark`, `comment-menu` | `524efe5` | One comment with the avatar, the name, the age and the role mark of its writer, and its menu with 3 actions. | `MAIN-reply-tree.png` |
| `A12-comment-thread.png` | `communication/comment-thread` | `thread`, `thread-long`, `reply-form`, `reply-sent`, `comment-reaction`, `comment-menu`, `empty` | `524efe5` | The comments of one post with their replies, their reactions, a reply field for each comment, the comment menu and the empty state. | `MAIN-reply-tree.png` |
| `A13-reply-list.png` | `communication/reply-list` | `replies`, `replies-all`, `no-replies` | `524efe5` | The replies below one comment: the 2 newest with the button "Show 3 previous replies", then all 5, then none. | `MAIN-reply-tree.png` |

Notes on part A:

- A02, A03 and A06: the states `jumped` and `scrolled` show the window after a scroll, so the picture starts in the middle of the page.
- A08: the record gives the 3 `narrow-` states for a window below 1000 px and below 600 px. The picture shows them in a window of 820 px and of 390 px.
- A10: the 2 variations are the files `sketch-collapsible.html` and `sketch-side-pane.html`. Their state ids start with `collapsible-` and `side-pane-`.

## B. States lost from records that are on main

| File | Record | Lost states | Source commit | What the part shows |
| --- | --- | --- | --- | --- |
| `B01-list-with-pane.png` | `patterns/data/list-with-pane` | `details-shown`, `frozen`, `limit-edit`, `number-shown`, `pane-pushes-banner-closed`, `pane-pushes-subscriptions-empty` | `52b9e2b`, before PR #87 | Four states of the card pane (details, full number, frozen, limit dialog) and 2 states of the list (banner closed, empty tab). |
| `B02-dashboard-grid.png` | `patterns/analytics/dashboard-grid` | `add-search`, `add-empty` from `dc50a37`. `dragging`, `no-cards`, `card-hidden`, `card-menu`, `size-menu`, `catalog`, `edit` from `d634ca6`. | `dc50a37`, branch `proposal/analytics-dashboard-grid`. `d634ca6`, before PR #159. | The edit mode of a dashboard: the person drags, hides and sizes cards, adds a card from a catalog, and searches the cards to add. |
| `B03-catalog.png` | `patterns/data/catalog` | Variation `with-sets`: `with-sets-catalog`, `with-sets-filter-open`, `with-sets-filtered`, `with-sets-no-results` | `adc3abe`, before PR #91 | A public catalog with 6 ready sets as cards above the table of all items, with a category filter and a no-results state. |
| `B04-messenger.png` | `patterns/communication/messenger` | 4 variations, 16 states: `counts` (3) and `row-end` (3) of the avatar badges, `filter-in-place` (5) and `in-tab-bar` (5) of the chat list | `52b9e2b`, before PR #87, for the avatar badges. `adc3abe`, before PR #91, for the chat list. | Avatar badges with counts on the avatar or at the row end, and a phone chat list with a search field at the bottom or with a tab bar. |
| `B05-audit-log.png` | `patterns/settings/audit-log` | The Notes section (10 lines) | `0205221`, before PR #132 | The picture shows the 10 note lines as text, because this part is text and has no sketch. |
| `B06-metric-detail.png` | `templates/analytics/metric-detail` | `copy-feedback`, `overview`, `report-open` | `ceaa887`, before PR #216 | The metric page with the note "Link copied (sample)" and with the note "Report tool opened (sample)", and a plain Overview page with one link. |
| `B07-time-chart.png` | `patterns/analytics/time-chart` | `money-in-only` | `adc3abe`, before PR #91 | The cash-flow chart with only the money in: one total and only bars above the zero line. |
| `B08-assistant.png` | `patterns/communication/assistant` | `second-visit`, and `column` and `row` of the starter prompts | `52b9e2b`, before PR #87 | The assistant page on a second visit with example prompts, and the starter prompts as a column and as a row. |
| `B09-empty-state.png` | `patterns/data/empty-state` | Variation `create-row`: `create-row` | `adc3abe`, before PR #91 | An empty table of access keys with its head, and one row with a plus button and the words "Create an access key". |
| `B10-table-cell-edit.png` | `patterns/data/table-cell-edit` | `empty` | `52b9e2b`, before PR #87 | The table with no rows, the words "No payment matches these filters." and the button "Clear filters". |
| `B11-editorial-header.png` | `patterns/navigation/editorial-header` | `search-open`, `typed` | `52b9e2b`, before PR #87 | A search panel at the full width below the bar, first with an empty field, then with text and a clear button. |
| `B12-profile-card.png` | `patterns/profile/profile-card` | `empty`, `mini` | `52b9e2b`, before PR #87 | The card of a member with no about text, and a small card next to a name with the role, a note field and a link. |
| `B13-sidebar-shortcuts.png` | `patterns/navigation/sidebar-shortcuts` (was `sidebar-bookmarks`) | `learn-open` | `b300dd3`, before PR #168 | A card next to the Bookmarks head of the side list tells the person how to add bookmarks from each page. |
| `B14-email-code-signup.png` | `patterns/account/email-code-signup` | `newsletter`, `app` | `5ee5894`, before PR #101 | Step 5 of 5 of the sign-up with 2 switches for emails, and the first screen of the app with 4 start issues. |
| `B15-live-preview-signup.png` | `patterns/account/live-preview-signup` | `skip-confirm`, `first-channel` | `5ee5894`, before PR #101 | A dialog asks if the person skips the invitations, and the first screen of the workspace has 3 start cards and a checklist. |
| `B16-table-settings.png` | `patterns/data/table-settings` | `filter-menu`, `filter-choice`, `filter-number`, `filter-added` | `2683293`, before PR #174 | The filter flow of the table: a menu of fields, a choice of a team, a condition for a number, and the chip of the new filter. |

Notes on part B:

- B01: the issue names `banner-closed` and `subscriptions-empty`. Their old ids are `pane-pushes-banner-closed` and `pane-pushes-subscriptions-empty`.
- B02: the states `add-search` and `add-empty` were never on main. They are only on the proposal branch.
- B03: the picture shows all 4 states of the variation `with-sets`, from the file `sketch-with-sets.html`.
- B04: the old records are `library/communication/avatar-badges` and `library/communication/chat-list`.
- B05: the source is the file `patterns/settings/audit-log/pattern.md`.
- B07: the old record is `library/analytics/cashflow-chart`.
- B08: the old records are `library/communication/assistant-page` and `library/communication/starter-prompts`.
- B11: the old file holds the 2 state sections after `</html>`, so the kit did not show them alone and drew no icons in them. The picture comes from a temporary copy with the 2 sections before the kit script. No other content changed.
- B15: the state `skip-confirm` is a dialog above the state `invite`, as the old page draws it.

## Parts with no source in git

These 2 states of `patterns/data/list-with-pane` have no picture, because no commit and no branch holds a sketch of them:

- `details-folded`: no file in git has this state id.
- `ticket-loading`: only one label in `transitions.json` names it, at commits `ef8820a` and `dd82126`. No sketch draws it.

## What main has now

All 5 pictures come from commit `f99af2f`.

| File | Record | States | Source commit | What the picture shows | Compare with |
| --- | --- | --- | --- | --- | --- |
| `MAIN-discussions.png` | `prototypes/communication/discussions` | 19 states, `d01-discussions` to `d19-comment-linked`, of `member.html` | `f99af2f` | The member side of the discussions prototype: the list, the search, a new discussion, and one discussion with replies. | A01 to A07 |
| `MAIN-channels.png` | `prototypes/communication/channels` | 27 states, `c01-channel` to `c27-thread-left`, of `member.html` | `f99af2f` | The member side of the channels prototype: a channel, its thread cards, the thread panel and the full view of a thread. | A08, A09, A10 |
| `MAIN-thread-panel.png` | `patterns/communication/thread-panel` | `thread`, `followed`, `reply-typed`, `reply-sent`, `menu-open`, `full` | `f99af2f` | The panel of one thread with its replies, its bell, its menu and its reply field. | A08 |
| `MAIN-split-panel.png` | `patterns/layouts/split-panel` | `closed`, `open`, `resized` | `f99af2f` | A page with a panel at its right that opens, closes and changes its width. | A08 |
| `MAIN-reply-tree.png` | `patterns/communication/reply-tree` | `tree`, `comment-typed`, `attach-menu`, `file-attached`, `reply-form`, `reply-typed`, `reply-long`, `reply-sent`, `comment-linked`, `message-menu` | `f99af2f` | Comments with their replies on a tree line, the comment field with a file, the reply form and the message menu. | A11, A12, A13 |
