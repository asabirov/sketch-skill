# Loading state

Captured: 2026-12-03, recorded by an agent. An agent added the phone states on 2026-12-31, for the page of an owner picture.
Best for: a product that reads each list from a server, where a read is fast most times and slow some times. The place of the content shows quiet rows while the read runs, and it says so when the read is slow or fails. A button that works shows it in the button, and work with a known total shows a bar.
Platforms: all
Row opens: no rows
Layer: part
Patterns: none
Related: `data/empty-state` fills the same place when the read gives no records. `notices/toast` gives the result of an action after it ends. `notices/inline-notice` gives a fact that stays on the page.

## States

- `loading`: the title of the page and its actions show at once. The place of the content has one card with 3 quiet rows. Each row has a line and a small block at its end, where a real row has its name and its status. The lines are 62%, 48% and 70% of the width. A light band moves along each line and each block. The rows have no words. A screen reader gets the name "Reading" and the name of the content. Opens on: a read with no answer for 1 s.
- `slow`: one sentence above the quiet rows says that the read still runs and takes longer than usual. The rows stay. Drawn by the agent: no source shows a slow notice on a page. The second source gives the time steps in words. Opens on: a read with no answer for 10 s.
- `loaded`: the records take the place of the quiet rows. Opens on: the answer of the server.
- `failed`: one sentence takes the place of the content. It says what failed and that the content is not current. The button "Retry" stands after the sentence. Drawn by the agent from the words of the second source, where an error message says what went wrong, and it has a button when the person can try again. Opens on: a read that fails.
- `button-working`: a button whose action takes time shows 3 small dots before its word. The dots go up and down in turn. The button keeps its word, it turns quiet, and it takes no second press. It has the same look under the pointer and under a press, and the pointer keeps its default shape. The content of the page stays. Opens on: a press on the button.
- `progress`: a row for work with a known total. Its words name the work and the units, such as "361 of 1,204 rows". A bar under the words shows the part that is done. The 3 dots stand before the words while the work runs. Opens on: work that takes 3 s or more and knows its total. In the sketch it opens 3 s after `button-working`.
- `phone-loading`: the form on a phone, for a page that is not a list. The quiet blocks have the shapes of the page that loads: one tall block for a card, 3 blocks side by side for 3 tiles, and 3 blocks for 3 rows. A quiet line above them has the 3 dots and the words "Loading account". The sketch draws only the place of the content, with no page around it. The source shows no loading state. Opens on: a read with no answer for 1 s, and the button "Retry" in `phone-failed`.
- `phone-failed`: the form on a phone. A bold line says that the account could not load, a quiet line says what to do, and the button "Retry" is below them, all in the centre. The source shows no failed read. Opens on: a read that fails.

## Transitions

- The page opens to `loading`. Trigger: 1 s with no answer. Moves: the quiet rows show at once (loading_wait 1000 ms, step-end). estimated. The parts of the first source show with no wait. The 1 s is from the words of the second source.
- In `loading` and in `slow`. Trigger: time. Moves: a light band moves along each line and each end block (loading_shimmer 1500 ms, ease-in-out, with no end). measured.
- `loading` to `slow`. Trigger: 10 s with no answer. Moves: the sentence shows at once. 0 ms, none. estimated. No source shows this change.
- `loading` to `loaded`, and `loading` to `failed`. Trigger: the answer of the server, or a failed read. Moves: the content or the sentence shows at once. 0 ms, none. estimated. The demo pages show no change from the rows to the content.
- `loaded` to `button-working`. Trigger: a press on the button. Moves: each of the 3 dots goes 4 px up and down, one dot after the other with 150 ms between them (loading_dot 1000 ms, ease-in-out, with no end). estimated. The first source draws a mark of 8 short lines that turns in 1000 ms. The owner asked for dots, so the dots are the designer's choice, and they keep the 1000 ms of the source.
- In `progress`. Trigger: time. Moves: the 3 dots before the words of the row move with the same values (loading_dot 1000 ms). estimated.
- In `progress`. Trigger: a step of the work. Moves: the bar shows the new part at once. 0 ms, none. measured. The capture pressed the step button of the demo and read no record for the bar.
- `failed` to `loading`. Trigger: the button "Retry". Moves: the values of the first read. estimated.
- `phone-failed` to `phone-loading`. Trigger: the button "Retry". Moves: a light band moves along each quiet block (loading_shimmer 1500 ms, ease-in-out, with no end), and the 3 dots go up and down in turn (loading_dot 1000 ms, ease-in-out, with no end). estimated: these are the values of the states `loading` and `button-working`.

## Hard cases

- Fast read: nothing shows for the first 1 s, so a fast page does not flash. From the words of the second source.
- The 4 time steps of the second source are: less than 1 s, show no loading state. 1 to 3 s, show a sign with no end, such as the quiet rows or the mark. 3 to 10 s, show a bar when the total is known. More than 10 s, let the work run in the background and do not block the person.
- Slow read: the `slow` state. Each source says to name the work in words when a wait is long.
- Failed read: the `failed` state. The sentence says the cause and the effect in plain words. It is an alert for a screen reader.
- Unknown number of records: the quiet rows are always 3, and the card is as wide as the real content. This is the designer's choice.
- Size of the quiet rows: each row has the size of the real row. The first source says that a block that changes its size when the data comes looks like a fault.
- Content that is not a list: the first source gives 3 shapes for a quiet block: a round end for a picture of a person, a soft corner for a button, and a square for a picture. The sketch draws only lines.
- Phone page with a card and tiles: the `phone-loading` state. Each quiet block has the size of the part that comes, so the page does not jump.
- Failed read on a phone: the `phone-failed` state. The message is short, and the button is under the thumb.
- Many parts that load: show one loading sign for the group, and give a screen reader one name for it. From the words of the second source.
- Narrow screen: the quiet rows keep their widths in percent, and the end block stays at the right. The bar is as wide as its row.
- Reduced motion: the first source says to stop the light band. The second source says to keep a small motion, so that the page does not look frozen. In the sketch the band and the dots stop, and the rows show with no wait.
- A bar with no words: do not show one. The first source says that the bar alone does not say what runs.
- The end of the work: the bar does not stay full. The row shows its result, or a toast says it. From the words of the first source.
- A read that never ends: not seen. No source shows a time limit or a cancel button.

## Notes

- Job: the person knows that the page is not broken, and the page does not flash. The wait before the first sign is the important part. Keep it when the look changes.
- 3 signs for 3 jobs. Quiet rows stand for content that comes into a known layout. The 3 dots stand for one action that runs for 1 to 3 s. A bar stands for work with a known total. Do not show the dots in the place of content.
- The title and the actions of the page do not wait for the read. Only the place of the content does.
- A button that works keeps its word and its place in the Tab order. The person sees which action runs, and a second press does nothing. The dots are a status with the name "Working" for a screen reader.
- The owner found the mark that turns dull and asked for dots that dance. The owner also asked that a button that works has no hover look. So the 3 dots take the place of the mark in the button and in the row of `progress`, and the working button does not change under the pointer or under a press.
- The quiet rows have a name for a screen reader, such as "Reading the exports". The region is busy while the read runs, and the rows are hidden from the screen reader.
- The words of the bar change with each step. Tell a screen reader the new value about one time each second, not at each step.
- Changes from the record of 2026-12-02, which had a different source, are that the rows show after 1 s, not after 400 ms. A light band moves along the rows, and the rows do not fade to and fro. A button that works turns quiet. `slow` and `progress` are new.
- In the sketch a line is the ink at a tenth, because a sketch has one ink. `loading_line`, `loading_end` and `loading_dots` are new parts for a later kit issue. The bar is the kit part `sketch-meter`.
- The sketch goes from `loading` to `slow` after 10 s. It does not go to `loaded` on its own, so a reviewer can look at the rows.
- Parts of the sources that the sketch leaves out: the mark that turns, the 3 dots that blink after a word, the stops and the colours of the bar, the larger sizes of the mark, and a full page that waits. The page of the sketch is a sample list.
- The sketch keeps no brand, colour, text or picture of the sources. The frames are not committed.
