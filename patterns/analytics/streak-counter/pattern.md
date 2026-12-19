# Streak counter

Captured: 2026-12-18, recorded by an agent
Best for: a phone app for a daily habit, where a person starts a count of days in a row, and later sees whether the count is safe, at risk or lost.
Platforms: mobile app
Row opens: no rows
Layer: page
Patterns: none
Related: `onboarding/first-run-questions` is the flow that can end with this screen. `analytics/day-grid-scroller` shows the actions of many days, and this pattern shows one count and 7 days. `analytics/usage-meter` shows the use of a limit, not days in a row.

## States

- `invite`: the screen before the streak. It shows a dim mark with a broken line and the count 0, a title, one line that gives the rule, and a slider with the words "Slide to start". Opens on: the end of the first run.
- `sliding`: the thumb is under the finger, part of the way. The track is shorter, because its left end follows the thumb. The slider keeps its width, and the words in the track are cut at its right end. Opens on: a drag to the right on the thumb.
- `started`: the mark is solid and shows 1. The title says "Day 1". A Continue button is in the place of the slider. Opens on: a release at the end of the track, or Enter on the thumb.
- `milestone`: the first milestone. It shows the count, the 7 days of the week with today done, and the next goal with its progress. Opens on: Continue of `started`.
- `missed-day`: the streak is at risk. The mark has a broken line and shows the count that is at risk. The title says that the person missed yesterday, and one line says what keeps the streak. The 7 days show the missed day by a cross and the word "Missed". Opens on: the first start of the app on the day after a missed day. The source shows no missed day. The designer drew it. The designer chose that one action on the next day keeps the streak.
- `lost`: the streak ended. The mark is dim and shows 0. The title gives the count that ended, and one line gives the longest streak. The slider starts a new streak. Opens on: the first start of the app after 2 missed days. The source shows no lost streak. The designer drew it.

## Transitions

- `invite` to `sliding`. Trigger: a drag to the right on the thumb. Moves: the thumb and the left end of the track, by the distance of the finger. This move has no duration.
- `sliding` to `started`. Trigger: a release after 85% of the track. Moves: the Continue button fades in with `button-in`. 150 ms, ease-out. The title fades in with `title-in`. 200 ms, ease-out. The mark gets solid with `mark-solid`. 200 ms, ease-out. estimated duration. The 85% is the designer's choice.
- `sliding` to `invite`. Trigger: a release before 85% of the track. Moves: the `margin-left` of the track, back to the start. 200 ms, cubic-bezier(0, 0, 0.2, 1). estimated, the designer's choice. The source shows no such release.
- `invite` to `invite`. Trigger: a tap on the thumb with no drag. Moves: the `margin-left` of the track goes 24 px to the right and comes back. 200 ms for each direction, cubic-bezier(0, 0, 0.2, 1). estimated, the designer's choice.
- `invite` to `started`. Trigger: Enter or Space on the thumb. Moves: the `margin-left` of the track, to the end. 200 ms, cubic-bezier(0, 0, 0.2, 1). Then the 3 changes of a release at the end. estimated, the designer's choice.
- `started` to `milestone`. Trigger: tap on Continue. Moves: the old screen goes to the left and fades with `step-exit`. 400 ms, cubic-bezier(0.4, 0, 1, 1). Then the new screen comes in from the right and settles with `step-enter`. 880 ms, cubic-bezier(0.05, 0.7, 0.1, 1), 440 ms after the tap. estimated.
- `lost` to `started`. Trigger: a release at the end of the track. Moves: the same 3 changes as `sliding` to `started`. estimated.

## Hard cases

- Missed day: `missed-day`. The count stays for one day, and the screen says what keeps it.
- Lost streak: `lost`. The screen keeps the longest streak, so the person does not start from nothing.
- Short drag: the thumb goes back to the start, and no streak starts.
- Tap with no drag: the thumb moves a little and comes back. This shows that the control slides.
- Keyboard and screen reader: the thumb is a button with the name "Start the streak". Enter or Space starts the streak.
- Reduced motion: the thumb still follows the finger. After the release, the end position shows at once. No other part moves.
- Long text: the title and the line wrap in the centre. The words in the slider stay on one line, so keep them short.
- Narrow screen: one column. The slider and the main button are at the bottom, in reach of the thumb.
- Wide screen: the column stays at most 440 px wide, in the centre.
- Empty, error, loading and slow network: the source shows no such state. The start changes the screen at once, and the app saves it later.
- Hover and focus: each control has the hover and the focus ring of the kit.

## Notes

- The slide is a small act that the person does on purpose. It makes the start feel like a promise. Keep one such act for the start, and use plain buttons after it.
- The mark shows the state without colour: a dim broken line before the start, a solid fill when the streak is safe, and a dark broken line when it is at risk. Words name each state too.
- The 7 days show what the count means. A word under each day names its state.
- The next goal is near: 3 days. A near goal gives the person a reason to come back tomorrow.
- A missed day does not end the streak at once. This keeps a person who missed one day.
- In the source, the mark is out of focus before the start and gets sharp. The sketch leaves the soft focus out, because it looks like a fault in a sketch.
- In the source, particles rise from the mark for about 3.5 s after the start. The sketch leaves them out.
- In the source, a promotion of a widget, a rating request and 2 plan offers follow the milestone. These steps are not a part of this pattern.
- The source shows only the start and the first milestone. The designer drew `missed-day` and `lost`, as the owner chose.
- Local components: the slider, the mark of the streak and the row of 7 days.
