# Start action cards

Captured: 2026-12-17, from owner pictures
Best for: a person starts independent tasks or learns about one product area before using it.
Platforms: all
Row opens: no rows
Layer: region
Patterns: none
Contains: picture box, title, description and action per card; effort tags (optional); video action (optional); completion status (optional).
Related: `onboarding/starter-tiles` enables helpers; `onboarding/path-choice-cards` chooses one way to start; `marketing/feature-card-grid` compares public product areas.

## States

- `cards`: six independent cards in two columns. Opens on: the first visit. The picture shows all six picture areas. The final row is cropped. Its lower content is drawn.
- `task-open`: one task dialog over the cards. Opens on: a task action. Drawn because the source shows no open task.
- `done`: the first card shows Done and a Review action. Opens on: task completion. Drawn because the source shows no completed card.
- `narrow`: the same cards in one column. Opens on: narrow width. Drawn because the source shows no narrow view.
- `video-open`: a video picture and play control in a dialog. Opens on: Watch video. Drawn because the source shows no video player.

## Transitions

- `cards` to `task-open`: click a task action. The dialog fades in. 120 ms, cubic-bezier(0.23, 1, 0.32, 1), estimated.
- `task-open` to `done`: click Finish task. The completion word fades in. 120 ms, cubic-bezier(0.23, 1, 0.32, 1), estimated.
- `cards` to `video-open`: click Watch video. The dialog fades in. 120 ms, cubic-bezier(0.23, 1, 0.32, 1), estimated.
- Cancel, Close and Escape close the dialog immediately. 0 ms, no easing, estimated. Focus returns to the action.
- Play and Pause change the sample playback state immediately. 0 ms, no easing, estimated.
- Close and Escape stop the sample video. The next opening starts at the video preview. 0 ms, no easing, estimated.
- The grid changes to one column below 600 px. 0 ms, no easing, estimated.
- With reduced motion, every change is immediate. 0 ms, no easing, estimated.

## Hard cases

- Narrow width: keep the picture, text, tags and action in reading order. Descriptions can wrap.
- Long text: let the card grow. Keep its action near its own description and optional tags.
- No effort tags: omit the slot. Keep no empty tag space between the description and its action.
- Done task: keep its card and picture. Review opens the same sample task.
- Video: show a plain picture box. Play and Pause simulate playback without a media request.
- Keyboard: use native dialog focus containment, Escape and focus return.
- Empty, failed and loading tasks: the picture gives no evidence. Task content belongs to the destination and is outside this pattern.

## Notes

- Started from `onboarding/starter-tiles`. The new cards use separate buttons and large pictures for independent tasks and learning.
- Effort tags stay in the card. They are optional slots, not a separate pattern.
- Short setup is sample text with no invented time promise. Each duration in this record is estimated.
- The optional No code tag uses an ink dot. It does not encode status with colour.
- Each card has one action. No page progress or page dismiss control is present.
- Pictures, text and task content are samples. No account changes occur.
- The template uses this grid unchanged, with kit headings and layout parts above it.
- These sketch values are proposals, not design-system tokens.

## Layout details

- The grid has three rows at wide widths. The second card opens the video. Only the middle row has effort tags.
- Picture boxes keep a 1.9 width-to-height ratio. The grid has a 900 px maximum width and a 24 px column gap.
- Each title stays 12 px below its picture. Its description stays 4 px below the title.
- Card titles and descriptions use 15 px text. Titles use bold weight. Descriptions can wrap to two lines.
- Each optional tag stays 12 px below its description. Each action stays 24 px below the preceding content.
- Rows have a 32 px gap. Narrow layouts use a 40 px gap between cards.
- Each tag uses the kit row with an 8 px gap between its symbol and label.
- The last two descriptions and actions are drawn because the picture ends inside their picture areas.
- All words are sample content. The first state no longer adds a visible heading above the region.
- The template keeps a separate page title, a centred headline and sub-line, then the grid.
- No motion changed during the layout correction. All duration estimates still apply.
