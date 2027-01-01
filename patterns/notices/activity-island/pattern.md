# Activity island

Captured: 2026-12-28, recorded by an agent
Best for: a product that keeps one live activity in view while a person does other work, such as a call, a timer or a track that plays.
Platforms: all
Row opens: no rows.
Layer: part
Patterns: none
Related: `notices/toast` says the result of one action and goes away, and this pattern stays while the activity runs and has the controls of the activity.

## States

- `default`: a light pill at the top of a dark area shows an incoming call: a small label, the name of the caller, and 2 round buttons, Decline and Accept. 4 buttons below the area start an activity or dismiss it: Call, Timer, Music and Dismiss. Opens on: an incoming call, or click on Call.
- `compact`: the pill is small and shows only the time. Opens on: click on Dismiss, Decline or Accept, or the end of an activity.
- `timer`: the pill shows a timer icon, the label "Timer" and the time that is left, which counts down each second. Opens on: click on Timer.
- `music`: the pill shows a small picture box, the title, the artist and 4 bars that move. Opens on: click on Music.
- `error`: the pill says "Call failed" and the name, with a Retry button. Opens on: a call that fails. The source shows no error state. The designer drew it.
- `long-text`: the name of the caller has 3 lines. The pill is at most 320 px wide, and the 2 buttons keep their size. Opens on: a caller with a long name. The source shows no long name. The designer drew it.
- `narrow-screen`: the dark area is 320 px wide. The pill fills the width that it has, and the name wraps. Opens on: a narrow screen. The source shows no narrow screen. The designer drew it.
- `focus`: a ring shows around Accept. Opens on: the Tab key. The source shows no focus state. The designer drew it.
- `reduced-motion`: the track shows, and the bars do not move. Opens on: an activity when the person asks for reduced motion. The source shows no such state. The designer drew it.
- `second-activity`: 2 small pills show side by side. One has the timer icon and the time, and one has the note icon and the bars. Opens on: a second activity that starts while the first runs. The source shows no second activity. The designer drew it, as the owner chose.

## Transitions

- Each change of the activity, such as `compact` to `default`, to `timer` and to `music`. Trigger: click on Call, Timer, Music or Dismiss, or on Accept or Decline. Moves: the pill changes its width and its height with `island-size`. 800 ms with the kit spring. The new content comes down 8 px and grows from 90% of its size with `island-pop`, 800 ms with the kit spring, and it gets sharp and solid with `island-show`, 320 ms, ease-out. The old content goes at once. estimated: the recording has 10 frames a second.
- `timer`, each second. Trigger: the clock. Moves: each digit that changes comes up into its place with `digit-roll`. 500 ms, cubic-bezier(0.2, 0.8, 0.2, 1). estimated.
- `music`, all the time. Trigger: none. Moves: each of the 4 bars gets tall and short with `bar-beat`. 1100 ms for each cycle, ease-in-out, with a different delay for each bar. estimated.
- `second-activity` to `timer` or to `music`. Trigger: click on a small pill. Moves: `island-size`, from the size of that pill. estimated, the designer's choice.

## Hard cases

- Second activity: `second-activity`. Each activity keeps a small pill, and a click opens one. The pills never cover each other.
- Long text: `long-text`. The name wraps in the pill, and the pill grows down, not wider than 320 px.
- Narrow screen: `narrow-screen`. The pill never goes past the area.
- Error: `error`. The pill says what failed and gives one action.
- Focus: `focus`. Each control in the pill has a focus ring in the ink of the pill. After a change that a button below the area started, the focus stays on that button. After Accept or Decline, the focus goes to the pill.
- Screen reader: the pill is a group with the name of its activity. A status line says each new activity. The 2 round buttons have the names Decline and Accept. The bars and the digits are hidden, so the timer does not speak each second.
- Reduced motion: `reduced-motion`. The pill gets its new size at once, the content fades in 150 ms, and the bars and the digits do not move.
- Touch: each round button is 32 px with a touch area of 44 px.
- Empty: `compact`. With no activity, the pill shows the time.
- Loading, slow network and hover: the source shows no such state, and the designer drew none.

## Notes

- One place at the top holds the activity, and its size fits the content. The person learns one place to look at.
- The size change and the content change are one move. The pill grows first, and the content gets sharp inside it.
- Keep the controls of the activity in the pill, such as Accept and Decline. The person does not open a page for them.
- The pill has the page colour on a dark area. Each control in it has the ink of the pill.
- The source page has 2 more round buttons in the corner of the area that play the demo again and make it larger. The sketch leaves them out, because they are controls of the source page.
- The names of the caller, the track and the artist are the designer's own sample words.
- Local components: the pill with its 4 kinds of content.
