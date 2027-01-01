# Sketch prototypes

Use these rules for disposable layout and interaction reviews. Keep the hierarchy and the meaningful content of the supplied screen. Simplify the details that are not decided yet.

A sketch is drawn with one marker. It has one ink and the bare page, and nothing else. It has no palette and no fill behind a drawn border, so the border sits on the page and not around a card. In the dark theme, the marker is the light stroke, and the page is the part that went dark. The purpose is that a sketch cannot be mistaken for the built thing. Also, every line on the sketch is a decision about layout, not about colour.

One exception applies. An image attachment tile can show a real photo, cropped to the square, as `patterns/communication/message-box` does. Use a photo with a CC0 or public domain license, and embed it in the page.

## One marker

Set up the sketch in this sequence from the project folder:

1. Copy `"<skill-folder>/templates/<category>/<name>/sketch.html"` to `page.html`.
2. Edit `page.html`. Do not edit the installed skill.
3. Run `python3 "<skill-folder>/assets/sketch_inline.py" page.html > sketch.html`.
4. Open `sketch.html`. It holds the CSS and JS from the skill.

After you add frames or icons by script, call `initSketch()`. Run step 3 again after each edit and after you copy an earlier sketch, so that the page holds the current kit.

`assets/sketch-gallery.html` shows a sample of the parts below in use: actions, choices, fields, facts, a reference level, the inbox row, tabs, the table and the overlays. For a part it does not show, copy the markup from the rule below or from a pattern that uses it.

Kit modifier rules live in [assets/sketch.css](../assets/sketch.css).
Use a modifier to keep a different form of a shared part.
Do not copy the shared declarations into a record.
The nine pages with `data-sketch-kit` keep their existing inline kit.
The duplicate check excludes these pages in [tests/test_kit_parts.py](../tests/test_kit_parts.py).

| Part | Modifier | Result |
| --- | --- | --- |
| `sketch-button quiet` | `compact`, `expanded-wash` | Narrow padding, or a wash when expanded. |
| `sketch-button small` | `small-icon` | A 14 px icon. |
| `sketch-icon-button` | `round`, `copy-feedback` | Round quiet buttons, or copy feedback. |
| `sketch-input-group` | `spaced`, `rounded`, `full-height`, `ellipsis`, `disabled-frame` | Spacing, shape, field height, truncated text, or disabled frame. |
| `sketch-addon` | `prefix`, `plain`, `suffix`, `action`, `divided` | Prefix, plain prefix, suffix, action, or divided action. |
| `sketch-link` | `inherit`, `start` | Inherited type, or alignment at the start. |
| `sketch-row-card` | `wrap-title` | A title that wraps with its badge. |
| `sketch-tooltip-anchor` | `lowered`, `controlled` | Lower alignment, or explicit open and closed states. |
| `sketch-tooltip` | `align-start` | Left-aligned text. |
| `sketch-dot` | `corner`, `hollow` | A corner mark, or an unfilled mark. |
| `sketch-count` | `corner` | A small count in the corner. |

Use these names:

- Layout: `sketch-stack` puts children in a column, with `tight` for a smaller gap, `sketch-row` puts them in a wrapping row, and `sketch-spacer` pushes the rest of a row to the end. `sketch-muted` is secondary text.
- Region: `sketch-panel sketch-frame` draws an outline around a selected region.
- Page: `sketch-shell` is the app frame, with a `sketch-bar` header and a `sketch-nav` of links. On a phone the nav is a bottom tab bar; with `sketch-rail` it is an icon rail from 600 px. `sketch-main` centres a wide column, `sketch-narrow` a narrow one, and `sketch-grid` lays blocks out in 1, 2 then 4 columns with `--phone`, `--tablet` and `--wide`. `sketch-span` spans a grid block across the columns. `sketch-board` scrolls its columns sideways, such as a board of tickets.
- Ground and accent: `sketch-ground` fills one side of a split area, such as the document side. `sketch-accent` fills the block that needs a decision. Each fill is the ink thinned on the page, and the accent differs more from the page than the ground.
- Actions: `sketch-button`, with `secondary` for an outlined button, `soft` for a wash and no line, `quiet` for no wash until the pointer is on it, `pill` for round ends, and `small` for a compact button. `sketch-icon-button` with an `aria-label` is a 44px button that holds only an icon, with `soft` for a wash and `quiet` for a pressed icon that fills.
- Icons: `<i data-icon="name"></i>` becomes a line icon. The names are close, plus, minus, check, chevron-down, chevron-up, chevron-left, chevron-right, arrow-left, arrow-right, search, menu, more, edit, trash, archive, sliders, settings, comment, user, home, bell, inbox, calendar, copy, link, upload, download, eye, filter, external, info, warning, image, send, smile and box. Use `smile` for a reaction and `box` for an order or a parcel. In a line of words, an icon sits on the middle of the words.
- Glyphs: a pattern that needs more icons sets `window.sketch.glyphs` before the kit loads; `<i data-glyph="name"></i>` becomes that icon. The old name `window.sketchGlyphs` still works.
- Fields: `<label class="sketch-field">Name <input class="sketch-input"></label>`. The same class goes on a `select` and a `textarea`. For a choice from a list, use `<select class="sketch-input">` and do not draw your own dropdown. A `select` or a `button` with the class `sketch-input` is at most 320px wide. A text field fills the line. Its open list is drawn as a `sketch-menu`. Where the browser supports `appearance: base-select`, `sketch.css` draws the list. In every other browser, `sketch.js` opens a `sketch-menu` listbox of the options. For an error, add `aria-invalid="true"` to the input and a `sketch-error` text that starts with "Error:". Add `code` to a one-time-code field and `quiet` to a borderless select that sits on a chart. A `sketch-input-group` frames one field with a `sketch-addon` span before it or after it. Add `pill` for round ends and `stack` for a column of full lines below 600 px.
- Choices: `sketch-choice` for a checkbox or a radio, `sketch-switch` for a checkbox with `role="switch"`, `sketch-segmented` for a radio group with `light` for quiet words and `soft` for a wash, and `sketch-chip` for a button with `aria-pressed` and `soft` for a wash.
- Status: `sketch-badge` is an outlined word, and `sketch-badge strong` is a filled word. Add `soft` for a badge in a wash, and `method` for the short method word of an API reference.
- Steps: `sketch-dots` is a row of step dots, with `on` for the current one. `sketch-steps` is a numbered list of steps, with `aria-current` on the current one.
- Bars: `sketch-bars` is a small bar chart; each `i` gets its value as `--v`.
- Tabs: `sketch-tabs` holds buttons with `role="tab"` and `aria-controls`. The script shows the selected panel and moves with the arrow keys.
- Strip of tabs: `sketch-strip` is a tab bar for open pages or tools, in a `role="tablist"`. Each `sketch-strip-tab` holds a `sketch-strip-name` button with `role="tab"`, an icon and a `sketch-strip-label`, and a `sketch-strip-close` button of 44px. The strip scrolls sideways and does not wrap, so put the plus button and the end buttons outside it. A tab is from 128px to 168px wide, and it keeps 44px at its end for its close button. The script sizes the tabs, fades each end that hides tabs and keeps the open tab (`data-on`) in view. `sketch.strip.select(tab)` gives the open mark to one tab. The arrow keys and Home and End click the tab that they reach, and Delete and Backspace click its close button, so the page handles the click.
- Table: `<div class="sketch-table-box"><table class="sketch-table">`. The box scrolls the table sideways on a narrow screen. Add `num` to a `th` or a `td` to right-align a number.
  Cells share their first text baseline, including phone rows, so links and buttons align by their text.
  Name groups with a direct avatar or icon share that baseline. Controls keep their contents centred.
  See the `.sketch-table td` and phone `.sketch-table tr` rules in [assets/sketch.css](../assets/sketch.css).
  The `.sketch-table td > :not(...)` rules align name groups in [assets/sketch.css](../assets/sketch.css).
  The `.sketch-icon-button::before` rule in that file gives icon-only buttons a text baseline without moving the icon.
  A text button with a leading icon uses `sketch-table-action`, with a `sketch-action-icon` span and a `sketch-action-label` span.
  The label supplies the first baseline, including wrapped labels. The icon slot has no track height, so a tall icon cannot displace the label.
  The `.sketch-table-action` rules in [assets/sketch.css](../assets/sketch.css) centre both slots inside the control.
  An empty `sketch-action-label` keeps a text baseline through its `:empty::before` rule in [assets/sketch.css](../assets/sketch.css).
  For example: `<button class="sketch-button sketch-table-action"><span class="sketch-action-icon"><i data-icon="plus"></i></span><span class="sketch-action-label">Create</span></button>`.
- Facts: `<dl class="sketch-facts">` holds `dt` and `dd` pairs, such as "Total" and "$48.00". The `dt` is muted. A `dt` beside a control, such as a `sketch-switch`, a button, an input or a select, is centred on that control. Wrap several `sketch-facts` groups in a `sketch-facts-share` div, so they share one label column. A heading can sit between the groups.
- Thread: `sketch-thread` holds the messages as `p` elements. Add `own` to a message of the person who uses the screen.
- Avatar: `<span class="sketch-avatar" aria-hidden="true">TP</span>` shows initials in a circle for a person. Add `square` for a group. It can stand next to a message in an open conversation.
- Inbox row: `<li class="sketch-conversation">` in a `sketch-list`. Put its three children in this order: the avatar `span`, a `div` with the name link and a `p` with the last message, then a `div` with a `span` for the time and the unread count. The rules for the avatar and the time column need this order. The avatar `span` needs no `sketch-avatar` class. The message shows on one or two lines. The name and the names of a group wrap. For a subject or an order number, put a `span` between the link and the message, such as `<span><span class="sketch-muted">#1042</span> Wrong size</span>`. It shows on one line. Add `square` to the avatar for a group. The name link covers the row, and `aria-current` on it fills the row. For an unread row, put the count in a `sketch-badge strong` with `aria-hidden="true"`, and add the count to the link's `aria-label`, such as "Theo Park, 2 unread". The count makes the name bold. A read row has a regular name. The row has no chevron, because the whole row is its link.
- Inbox page: start from `patterns/layouts/app-frame/sketch.html`. It shows the app navigation behind a menu button on a phone and as a rail from 1000 px. Replace its `<main class="sketch-main">` with `<main class="sketch-split panes" style="--split:min(380px,45%) minmax(0,1fr)">`. In it, put a section with the `sketch-list` of rows, then the open conversation in a section with `sketch-from-tablet`. So a phone shows the list first. End the conversation section with the reply `form`, and give the section `grid-template-rows` with a `1fr` row for the `sketch-thread`. With `panes`, the open column fills the screen at each width, so the reply form is at its foot. From 600 px, `panes` also scrolls each column on its own, and `--split` sets the columns. Add a second `data-state` for the open conversation on a phone. In it, put `sketch-from-tablet` on the list section, and put a `sketch-phone-only` Back link to the first state above the conversation. A link that is a direct child of a `sketch-split` column is a 44 px target, with its icon beside its words. `templates/communication/conversation-channels/sketch.html` is for a team chat with channels, not for an Inbox.
- Picture: `sketch-placeholder` holds the name of a picture that is not decided.
- Theme: no class and no button. The library styles the dark theme from `html[data-theme="dark"]` (`assets/sketch.css`). When `<html>` has no `data-theme` at load, `assets/sketch.js` sets it from `?theme=light` or `?theme=dark` in the address. If the address has no such value, the script follows the system theme. The script never changes a value that the page or the address set.
- Link: `sketch-link` is a link in a line of text or below a field, on an `a` or a `button`, with an optional glyph after its words.
- Hint: `sketch-tooltip` is one short line in a filled label above its control. Put it in a `sketch-tooltip-anchor`; it shows on the pointer and on the focus. Add `below` to put it under, `start` or `end` to pin an edge.
- Coachmark tip: `sketch-tip-note` is a filled note that points at one new control until the person closes it. Put it in a `sketch-tip-anchor`.
- Notice: `sketch-notice` is one line of news with a glyph, a link and a close button.
- Loading: `sketch-skeleton` is a grey bar in place of a value that is not there yet. Add `wide` for a full line.
- Mark: `sketch-disc` is a small round mark before a word, such as a status. `sketch-dot` is a small dot for a notification; add `hollow` to keep only its rim.
- Count: `sketch-count` is the count in a tab or a menu item, on a pale ground. `sketch-counter` is a count in plain text.
- Secret: `sketch-secret` shows dots in the place of a secret value, such as a setup key or a backup code.
- Media: `sketch-media` is a frame with a `sketch-media-button` play button over its corner.
- Card row: `sketch-row-card` is a whole row that acts on one item, as an `a` or a `button`.
- Tile: `sketch-tile` is a button as a tile with a glyph, a name and an optional line. The state word stands in its top corner.
- Drawer: `sketch-drawer` is a panel that floats over the right side of the page, with `sketch-drawer-head`, `sketch-drawer-body` and `sketch-drawer-foot`. Add `open` to show it.
- Combobox: `sketch-combobox` is a field that opens a `sketch-combobox-list` of values, with a search field above the values.
- Choice card: `sketch-choice-card` is one card among a few choices. Its label covers the card, and the input is native. Add `picture` for a picture above the name and the input.
- Drop zone: `sketch-dropzone` is a zone that accepts a file.
- Drag handle: `sketch-grip` is a drag handle for a list.
- Browser frame: `sketch-browser` is a browser window drawn for a screenshot.
- Info mark: `sketch-info-button` is a small round info mark that shows a tooltip.
- Nav trigger: `sketch-nav-trigger` is a trigger that opens a nav list below it.
- Owner: `sketch-owner` is the muted owner line under the title of a system dialog.

Overlays fill their outline with the page, so the page under them does not show through:

- Popover: a `sketch-popover` with an `id`, and `data-sketch-popover="<id>"` on its trigger. It opens below the trigger and stays on the screen. If it is taller than the screen, it scrolls.
- Menu: a `sketch-menu` that holds `sketch-menu-item` buttons, opened the same way as a popover. Arrow down on a trigger of a closed menu opens the menu. The arrow keys move between the items. An open menu puts focus on its first shown item. The keys skip each item that does not show, such as an item with `hidden`.
- Dialog: a `<dialog class="sketch-dialog">` with an `id`, and `data-sketch-open="<id>"` on its trigger. Put `autofocus` on the safe action. Add `system` for a dialog drawn by the sketch, and `split` for a window with a text half and a picture half.
- Each dialog has one look at each width. It is a centred window, at most 480 px wide, with a padding of 24 px. On a phone that is 376 px wide or wider, it keeps 32 px from each side of the screen. On a screen from 344 px to 376 px wide, the window stays 312 px wide, so the foot stays in one row. On a screen narrower than 344 px, it keeps 16 px from each side. A sketch that sets its own window width uses `min(<max width>, var(--sketch-dialog-room))`. The window is as tall as its content in each browser. In an older Safari that stretches it, the kit script sets its top. When it is taller than the screen, it keeps 16 px to the top and the bottom, and it scrolls inside. The title is an `h2` of 20 px. The foot is the last `sketch-row`: a `sketch-spacer`, then the safe action, then the main action, in one row at the right. A sketch style does not change the padding, the border or the title. The dialog box shows no focus ring of its own, because it is not a control. These dialogs are the only exceptions:
  - `navigation/global-search`: at most 640 px wide. It is not centred up and down. Its top is at 12% of the screen height, at most 96 px. On a short screen it keeps 16 px to the bottom. Its search bar and its key line run from edge to edge.
  - `analytics/usage-overview` and `onboarding/explainer-dialog`: a split window that is at most 860 px wide, with a padding of 0. Each half has its own padding.
  - `pickers/rule-start-dialog`: at most 720 px wide.
  - `data/record-summary`: the page viewer is at most 1100 px wide.
  - `settings/settings` (`sketch-dialog.html`): a settings window that is at most 1040 px wide and 800 px high, with a padding of 0. Each side has its own padding and scrolls on its own.
  - `settings/notification-settings` (`sketch-by-group.html`), `data/image-upload-modal#avatar-upload` and the prototype `profile/profile-page` (`member.html`): at most 560 px wide.
  - `navigation/menu-command-palette`: at most 640 px wide. It is not centred up and down. Its top is at 10% of the screen height.
  - `agents/new-agent`: a padding of 0. Its head, body and foot have their own padding of 24 px at the sides, and lines between them.
- When its trigger opens a dialog, the dialog and its backdrop fade in over 120 ms with the `open` easing, and the window rises 8 px. They fade out over 100 ms with the `close` easing, and the window goes down 8 px. A dialog that an address opens shows and closes at once, with no motion. With reduced motion, no dialog moves.
- Backdrop: the backdrop of a dialog blurs the page and puts a light wash of the page on it. It does not darken the page. Give each other scrim, such as the scrim of a sheet or a menu panel, the class `sketch-scrim`, so that it has the same blur and wash.
- Toast: `data-sketch-toast="<text>"` on a button, or `sketchToast(text)` in a script. Escape hides it.
- A popover, a menu and a dialog close on Escape and on a `data-sketch-close` button. A popover and a menu also close on a click outside them. Focus then goes back to the trigger.

A step of a flow is a `<section data-state="<id>">`. The address `#<id>` shows that section only. These ids name the states. In a state, add `data-open` to a popover, a menu or a dialog that must show open.

The stylesheet defines these variables:

- `--sketch-ink`
- `--sketch-page`
- `--sketch-muted`, which is the ink thinned
- `--sketch-wash`, which is the ink at a tenth, for a hover
- `--sketch-stroke`
- `--sketch-space`, which is the gap of a tight stack
- `--sketch-dialog-room`, which is the dialog width that fits the screen
- `--sketch-drawer-top`, which is the top of a drawer
- `--sketch-wobble`

Draw all of your own elements, such as charts, rules, markers and icons, with these variables and nothing else.

- Use crisp Geist or system typography. Use body text of 14–16px and compact headings. The one-marker rule is about the ink, not about the lettering. Do not use a handwriting font, a paper texture or scribbles.
- Use lightly irregular single SVG frames around useful regions. Do not use nested frames, decorative dividers or section numbering. Keep everything else quiet.
- Add no colour. Show the difference between states, series or warnings with words, with weight, with a filled shape against an outlined shape, or with texture. Never use a hue, because the sketch does not have one. Name every state explicitly in words. The human must not have to decode a mark.
- Leave surfaces unfilled. A card, a panel, a dialog or a chart is its drawn outline with the page showing through it. So no block of a second colour sits behind a border. A shape filled solid with the ink is the only emphasis available. Use it rarely. A group of settings cards may sit on one light tone, 3% of the ink colour on the page colour, as the page or window ground. Each other surface stays unfilled.
- A scrolling area may hide its scroll bar when the wheel, touch and the keys all scroll it. Do not hide the scroll bar when any of the 3 does not scroll it.
- Make controls visibly clickable, with hover, pressed, disabled and keyboard-focus states. A hover rule outranks a state rule. So when you add a state that fills a control, also write the hover of that state, with its background and its text colour. Use real buttons and labelled inputs. Make each touch target at least 44px. A drawn checkbox or radio is an 18px mark. So wrap the mark and its words in a `sketch-choice` label, which is the 44px target.
- Explain the reason for a disabled control in text beside the control. A disabled button is dimmed together with the words in it. So a reason written in the button is the one line that the human cannot read.
- Follow `html[data-theme]`. A page sets it, and the library follows it. Do not add a theme button. Check both themes. The ink and the page swap, so read again anything that assumed a dark line on a light ground. Do not add a theme select menu.

## Page templates

Each `templates/<category>/<name>/sketch.html` file is one whole page. Its title is "[Screen]: [Variant]". The templates use the category names of `patterns/`, in 9 categories:

- Analytics holds chart and dashboard screens. Before you draw a chart, read [charts.md](charts.md).
- Data holds board, list, form, empty, checkout and project screens.
- Layouts, Communication and Navigation hold home, notes, conversation, menu and mobile screens.
- Account, Onboarding, Settings and Marketing hold focused flows.

Each file starts with a `<!-- Best for: ... -->` comment that says which product it fits.

The layout classes are at the end of `assets/sketch.css` (the block that starts with the `Page layouts` comment). They start at phone width and change at 600 px and at 1000 px. Set these variables in a `style` attribute:

- `sketch-grid`: `--phone`, `--tablet` and `--wide` are the number of columns at each width.
- `sketch-narrow`: `--width` is the largest width.
- `sketch-cols`: `--cols` is the columns from 1000 px. Add `flip` to put the first child last.
- `sketch-split`: `--split` is the columns from 1000 px. From 600 px to 999 px, the first column is 260 px. With `panes`, `--split` is the columns from 600 px, so give the first column a percentage limit, such as `min(380px,45%)`.
- `sketch-split-handle`: a handle on the line between 2 columns of a `sketch-split`. A person changes the width of a column with it. "A column that a person can resize" shows how.

`sketch-from-tablet` and `sketch-from-desktop` hide a region below 600 px and below 1000 px. `sketch-until-desktop` hides a region from 1000 px. Below 1000 px, a `sketch-menu-button` opens and closes the `sketch-collapse` right after it. A `sketch-meter` holds one `<i>` with a `width` in percent, and draws a usage bar.

### A column that a person can resize

Put a `sketch-split-handle` between 2 columns of a `sketch-split`. Use one handle in each split.

```html
<main class="sketch-split panes" style="--split:var(--pane, 320px) minmax(0,1fr)">
  <section style="--pane-min:240px">The list</section>
  <div class="sketch-split-handle" aria-label="Width of the list"></div>
  <section style="--pane-min:320px">The open item</section>
</main>
```

- The handle sets `--pane` on the split. `--pane` is the width in px of the column before the handle. Add `end` to the handle to set the column after it.
- If you set `--split`, write the column as `var(--pane, 320px)`. The second value is the start width. Without `--split`, the first column already uses `--pane`.
- `--pane-min` on a column is its smallest width in px. Without it, the smallest width is 240 px. The other column takes the space that is left.
- A drag moves the line. The Left and Right arrow keys move it 16 px. Home and End give the column its smallest and its largest width.
- A double click on the handle, or Enter, gives the start width.
- The script gives the handle `role="separator"` and `aria-orientation="vertical"`. It gives the width as `aria-valuenow`, and the limits as `aria-valuemin` and `aria-valuemax`. Give the handle an `aria-label`.
- The browser keeps the width for the next visit. When the window gets narrow, the column gets narrow down to its smallest width.
- The handle shows from 600 px. It does not show while a column next to it is hidden. The change of the width has no motion.
- On a touch screen, the handle is 44 px wide, so that a finger can drag it.

### A strip of log days

Use `sketch.dayStrip(root, { days, onChange })` for the shared `sketch-day-strip` component.
Each `days` entry has a UTC `date` in `YYYY-MM-DD` form and a nonnegative `count`.
Supply every day in ascending order, from the first log day to today.
The component draws bars, hollow dots, date labels, month labels, and one all-days chip.
The chip stays above the strip, including when all days are shown.
The component reserves vertical scrollbar space, so a change of results does not move the page sideways.
Each day is at least 44 px wide. The strip scrolls sideways. With no selection, it opens at its newest end. Otherwise, it shows the selected days.
A click or tap selects one day. A mouse drag selects a range. Shift with a click extends it.
A finger drag scrolls sideways. Hold for 400 ms, then drag to select a range.
Month labels stay at the left edge while their days scroll.
Left and Right move focus. Home and End reach the first and last days.
Shift with an arrow key extends the range. Enter or Space selects the focused day.
`onChange({ from, to, focus })` gives UTC date strings. Both bounds are `null` for all days.
The caller renders its own result. Pointer selection calls `onChange` on release.
The returned object has these methods:

- `setRange(from, to)` sets the ordered bounds without a callback. Pass two `null` values for all days.
- `setCounts(counts)` changes counts from an object keyed by date. Missing dates have zero actions.
- `focus(date)` focuses a day and scrolls it into view.

The implementation is in `assets/sketch.js`. Its layout is in `assets/sketch.css`.
Both `settings/audit-log` and `data/date-range-picker#day-strip` use it.

To start a sketch, choose a category and copy one template to the project. Then change the words and the rows. Run the inlining command before you open the sketch.

## Motion

The kit has seven named motions, one per job. Each motion is a call `sketch.motion(element, name)`, with `--sketch-motion-<name>-duration` and `--sketch-motion-<name>-easing` variables. `open` and `layout` also have a class, `sketch-motion-open` and `sketch-motion-layout`, for the sketches that use the class. With reduced motion, each motion ends at once.

- `open` fades a surface in, such as a dialog, a menu or a scrim.
- `close` fades a surface out.
- `dismiss` is a stronger close: the surface fades out and drops down. Use it for a sheet or a toast that a person swipes away.
- `move-in` slides a page or a panel in from the right edge, as a pushed screen does.
- `move-out` slides it out to the right edge.
- `layout` settles content into a new layout: it fades in and rises a little. Use it after a grid or an accordion changes.
- `push` is the press of a button: it presses down and back.

Example: `sketch.motion(button, "push")` presses a button and returns a promise that resolves when the press ends.

`close`, `dismiss` and `move-out` end with the element gone. When the promise resolves, set `hidden` on the element.

A kit part with its own motion, such as the switch or the drawer, uses a motion variable for its duration and easing. Put each nonessential motion inside a `@media (prefers-reduced-motion: no-preference)` block. Keep a `@media (prefers-reduced-motion: reduce)` block only for the end state of an exit motion.

A loading loop uses the kit `sketch-spin` or `sketch-pulse` class. `sketch-spin` turns a mark once in 800 ms. `sketch-pulse` thins a mark to 40% opacity and back, in 1000 ms.

## Start from a template

A sketch that starts from an empty page becomes a stack of text. The human cannot approve the layout of a stack of text. So do these steps before you draw:

1. Write the product kind and the device in one line. Example: "A phone app. A kid sees a balance and a history. A parent adds money and sets a rate."
2. Choose the template whose "Best for" line fits each kind of screen.
3. For an app with more than one main screen, choose one template for the shell and one for each kind of screen. Example: the family money app above takes `templates/navigation/mobile-tab-bar/sketch.html` for the shell, `templates/analytics/dashboard-metrics/sketch.html` for the balance, `templates/data/list-table/sketch.html` for the history and `templates/data/form-single-column/sketch.html` for a money entry.
4. Copy the templates. Then change the words and the rows. Keep their layout classes.
5. If no template fits a screen, name the closest template and the reason in the review.

Each pattern holds one `sketch.html`. A pattern with variations holds `sketch.html` for the base states and `sketch-<variation>.html` for each other variation. Offer every variation to the person and let them choose. Read the `## Variations` section of the pattern's `pattern.md` to list the variations and find the file of each one. Open the file of the variation that you copy. The `Patterns:` line of `pattern.md` names the patterns that the sketch uses.

Each prototype in `prototypes/<category>/<name>/` holds `prototype.md` and, for each side of the prototype, a sketch `<side>.html` and its record `<side>.md`. A prototype sketch has one `data-state` section for each recorded state, and the address `#state-id` shows a state. Start from a prototype when the review is of a task with more than one screen and more than one side. The list is in [prototypes.md](../docs/prototypes.md). The `Patterns:` line of `prototype.md` names the patterns that the sides use. The `Related:` line names only records that are related but not used.

A new record goes in the root that the root rule in [SKILL.md](../SKILL.md) gives. A new record names the patterns that it uses in its one `Patterns:` line. It names no kit part, because the classes of the sketch name each kit part.

## Draw the product, not the task

- Use the real content of the product: names, amounts, dates and statuses. A heading names the thing on the screen, such as "Alex". It does not name the task, such as "See your money".
- If a filter, a strip of days or a group depends on today, compute each sample date from today. A fixed date makes the sketch empty or wrong on a later day.
- Give each screen one main thing, and draw it largest. Put the other items in rows, a `sketch-table` or badges. Align numbers on the right, and give each amount its sign.
- Show how the person moves between screens: the shell, the tabs and the back links. Draw each row that opens something as a control, with a chevron. An Inbox row is the exception: the whole row is its link.
- When two roles see different screens, draw each role's own view. Show what differs between the views.
- If half of a phone screen is empty, check that the screen shows all that the person needs there.

## Keep the review tools out of the screen

Each state shows only what the person sees in the product.

- Do not draw a state switcher, a sample-data notice or a test control in a state. Send a `#state` link for each state.
- Draw an error as its own state. Do not add a button such as "Fail" to make the error.

`assets/sketch-pages.html` shows every template by category at 390, 820 and 1280 px, with the "Best for" line under each name. The gallery has no theme button. It follows `html[data-theme]` and opens each template again with `?theme=light` or `?theme=dark` when the theme changes.

## Interaction

Implement only the decision-critical paths. Include empty states, error states and a way back. Do not include inert controls that imply working behaviour. A dialog must support Escape and must return focus. Identify a simulated action in the toast that it shows, such as "Saved (sample)". Never connect a sketch action to a production write.

Use plain HTML, CSS and JavaScript. Do not use a framework, a drawing library or a font download. If the artifact is a single file, inline the copied CSS and JS, so relative asset links cannot break. Keep the decision context and the prior choices in the surrounding review, not in prototype labels.

Name each function, variable and constant that a page script defines in `snake_case`. Keep browser names and the kit names that `assets/sketch.js` defines, such as `sketchToast`, in their own form.

Send the single file with a `#state` link for each state that the human must see. Otherwise send an image or a video. Before you send the sketch, open it at iPad width and at 390 px in both themes. Then confirm the overflow, search and choice behaviour. Also confirm that a dialog returns focus.

Then inspect each state as the human sees it, and answer these questions:

1. Does the state use the layout classes of a template?
2. Is the main thing of the screen drawn largest?
3. Is each word the real content of the product?
4. Can the person see how to get to the next screen and back?
5. Is the frame free of review tools?
6. Can the human approve the layout, and not only the words?

If an answer is no, draw the state again before you send it.

## Where the colour comes back

A browser paints its own colours into a native control, and `color` does not reach most native controls. The stylesheet draws the button, the input, the checkbox and the radio. It also takes back a link and an autofilled field. It sets `accent-color`, which a range and a progress bar follow.

The rest is your task. A `meter` paints its value on its own vendor pseudo-element. So the `background` and the border that you set on the element do not reach the value. A native `dialog` arrives with a filled surface and a dark backdrop. `sketch-dialog` fills it with the page. Its backdrop blurs the page by 8 px under a wash of the page at 40%, in both themes.

Build a bar from ordinary elements and the variables, and do not fight the control. Never put a `background` or a `box-shadow` on an outlined overlay. The outline is drawn inside the box, so a fill or a shadow shows past its corners. A control that nobody thought about is where the colour comes back. So, before you show the sketch, look at it in a browser.
