# Pull to refresh

Captured: 2026-12-18, recorded by an agent
Best for: a phone app with a list that the server changes, where the person asks for the newest content with a pull down at the top of the list.
Platforms: mobile app
Row opens: no rows. The rows of the list are sample content, and they open nothing.
Layer: region
Patterns: none
Related: `data/loading-state` shows the first read of a list, and this pattern shows a new read of a list that is already on the screen. `data/empty-state` fills the place of a list with no records. `notices/inline-notice` gives a fact that stays on the page, such as the box of a failed refresh.

## States

- `rest`: the list at its top. A line above the rows gives the time of the last refresh. A bar above the list has the title and a Refresh button. Opens on: the page of the list.
- `short-pull`: the list is 20 px down. The mark above the list shows 4 of its 8 short lines. A release here moves the list back, and nothing refreshes. Opens on: a touch drag down of less than 200 px at the top of the list.
- `ready`: the list is 40 px down, and the mark is complete. A release here starts the refresh. Opens on: a touch drag down of 200 px or more. The source shows the pull and the mark that grows. It does not show the point where a release starts a refresh. The 40 px is the designer's choice.
- `refreshing`: the list stays 40 px down, and the mark turns. The old rows stay. The Refresh button is off. Opens on: a release in `ready`, the Refresh button, or "Try again" of `failed`. The source shows no refresh that runs. The designer drew it.
- `refreshed`: the list is at its top again. A new row is first in the list, with the badge "New". The line above the rows gives the new time. Opens on: the answer of the server. The source shows no result. The designer drew it.
- `failed`: the list is at its top with the old rows and the old time. A box above the list says that the list did not refresh, what to check, and how old the rows are. The box has the button "Try again". Opens on: a refresh that fails. The source shows no failed refresh. The designer drew it.

## Transitions

- `rest` to `short-pull` and to `ready`. Trigger: a touch drag down on the list. Moves: the list goes down by 0.2 of the distance of the finger, to 80 px at most. The mark gets one more line for each 5 px of the list. This move has no duration. estimated: in the source, the list moved about 45 points for a pull of 220 points.
- `short-pull` to `rest`. Trigger: a release. Moves: the list goes back to its top with `list-return`. 390 ms, ease-out. The mark gets small and fades with `mark-out`. 390 ms, ease-out. estimated duration. The easing is the designer's choice. The check of the durations cannot drag, so `transitions.json` gives these 2 values under `refreshed`.
- `ready` to `refreshing`. Trigger: a release. Moves: the list goes to 40 px with `list-hold`. 200 ms, ease-out. The mark turns by one line at a time with `mark-turn`. 1000 ms for one turn, steps(8), with no end. estimated, the designer's choice.
- `rest` to `refreshing`. Trigger: the Refresh button. Moves: the same 2 moves, from the top of the list. estimated, the designer's choice.
- `refreshing` to `refreshed`. Trigger: the answer of the server. Moves: the new row shows at once. The list goes back to its top with `list-return`, and the mark fades with `mark-out`. 390 ms, ease-out. estimated.
- `refreshing` to `failed`. Trigger: a refresh that fails. Moves: the box shows at once, and the list goes back with the same values. estimated, the designer's choice. The sketch opens `failed` only by its address.
- `failed` to `refreshing`. Trigger: the button "Try again". Moves: the box goes away at once. Then the moves of the Refresh button. estimated, the designer's choice.

## Hard cases

- Short pull: `short-pull`. The mark is not complete, so the person sees that a release does nothing.
- Failed refresh: `failed`. The old rows stay, and the box says how old they are. The person can try again from the box, from the bar or with a new pull.
- No new content: the list goes back, and only the time above the rows changes.
- Empty list: the pull works on an empty list too. The empty state stays under the mark.
- Loading: `refreshing`. The rows stay on the screen. Do not replace them with quiet rows.
- Slow network: the mark turns until the answer comes. After 10 s, stop the refresh and show `failed`. The 10 s is the designer's choice.
- Second pull while the refresh runs: the list does not follow the finger, and no second refresh starts.
- Scrolled list: the pull starts a refresh only when the list is at its top. In each other place, the same move scrolls the list.
- Long text: the title of a row wraps in its row.
- Narrow screen: one column. The Refresh button stays in the bar.
- Wide screen: the column stays at most 440 px wide, in the centre.
- Touch, mouse and keyboard: a touch drag pulls the list. A mouse and a keyboard use the Refresh button in the bar, because a mouse drag selects text and a keyboard has no drag. While the refresh runs, the button is off. After the button starts a refresh, the focus is on the title.
- Screen reader: a status line says "Refreshing the list", and then the result. The box of `failed` is an alert.
- Hover and focus: each button has the hover and the focus ring of the kit.
- Reduced motion: the list still follows the finger. The list does not move after a release, and the mark does not turn. The word "Refreshing" shows next to the mark.

## Notes

- The mark grows with the pull. So the person sees how far the pull must go, with no words.
- The list moves much less than the finger. This resistance shows that the top of the list is an end.
- The rows stay on the screen while the refresh runs. The person can read the old content, and nothing jumps.
- The time above the rows is the proof of the refresh when no new content comes.
- The source records the pull with a pointer in a window on a desktop computer. A finger on a phone can give other distances. Check the 0.2 and the 40 px on a phone.
- The source shows the pull, the mark and the return of the list. The designer drew `refreshing`, `refreshed` and `failed`, and added the Refresh button, the time and the badge.
- The owner chose the extra states `short-pull` and `failed`.
- Local components: the mark of 8 lines, the list that moves, and the box of the failed refresh.
