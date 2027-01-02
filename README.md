# sketch-skill

[![Licence](https://img.shields.io/github/license/asabirov/sketch-skill)](LICENSE)

`asabirov/sketch-skill`: Agent skill for disposable one-ink UI sketches.

The agent draws a page with one marker. The page shows layout and behaviour, and nobody can mistake it for the finished product.

![Four sketches at four widths: a chat, a pricing page, a phone inbox in the dark theme, and a board.](assets/preview.png)

## Install

Install the latest version:

```sh
DO_NOT_TRACK=1 npx skills add https://github.com/asabirov/sketch-skill --skill sketch --agent claude-code codex --global -y
```

Update it later:

```sh
DO_NOT_TRACK=1 npx skills update sketch --global
```

`DO_NOT_TRACK=1` turns off the telemetry of the skills CLI. The CLI needs Node.js, npm and Git. `assets/sketch_inline.py` needs Python 3.

Then ask your agent to sketch a screen.

## Why it exists

An early mockup that looks finished gets feedback about colours and fonts. A sketch keeps the review on layout and behaviour. One ink, no design tokens and a fixed kit make that difference visible.

| Candidate | Why not |
| --- | --- |
| A visual design system | A sketch must not look like a product. No sketch value is a design token |
| A framework or a drawing library | A sketch is one plain HTML file that opens anywhere |

## How it works

1. The agent chooses a category and starts from one of its 40 templates, or from a pattern or a prototype of the library.
2. The kit in `assets/` gives the marks, controls, themes and focus states.
3. The agent changes the template words and rows for the screen.

## What's where

| Path | Holds |
| --- | --- |
| `SKILL.md` | The entry point |
| `references/` | The sketch rules |
| `assets/` | The kit and the gallery of the 3 roots |
| `patterns/` | Reusable pattern records and sketches, listed in [`docs/library.md`](docs/library.md). A pattern is a part of a page. |
| `templates/` | Whole pages, listed in [`docs/templates.md`](docs/templates.md). A template is one whole page. |
| `prototypes/` | Whole recorded prototypes, listed in [`docs/prototypes.md`](docs/prototypes.md). A prototype is one recorded run, with a sketch for each side. |
| `.amberstone.yaml` | The `proposal` pipeline, with its instructions, that takes a new pattern or prototype into the library |

Each root holds `{category}/` folders, and each category holds one folder for each record: `patterns/{category}/{name}/`, `templates/{category}/{name}/` and `prototypes/{category}/{name}/`.

## Template categories

| Category | Templates | Best for |
| --- | ---: | --- |
| Account | 1 | Signing in |
| Analytics | 6 | Values over time and key metrics |
| Communication | 3 | Chat screens |
| Data | 10 | Lists, tables, forms, boards and workspaces |
| Layouts | 5 | Starting a task and writing items |
| Marketing | 1 | A public product page |
| Navigation | 2 | Search, menus and phone navigation |
| Onboarding | 4 | Setting up a product |
| Settings | 8 | Product preferences |

## Pattern library

The library has 182 patterns in 16 categories. Each pattern holds a record, its transitions and a sketch. See each pattern and its "Best for" line in [`docs/library.md`](docs/library.md).

| Category | Patterns | Holds |
| --- | ---: | --- |
| Account | 7 | Sign-up, waitlist, OAuth consent |
| Agents | 1 | A form that makes a new agent with an avatar |
| Analytics | 21 | Reports, dashboards, totals, charts and a streak counter |
| Communication | 12 | Chats, an assistant, a thread panel, replies, reactions and a post editor |
| Data | 37 | Lists, catalogs, tables, panes, forms, file uploads, an image upload modal, loading states, action feedback, a pull-to-refresh, row swipe actions, a decision stack, a hold to confirm and their parts |
| Docs | 6 | Help centre and API references |
| Layouts | 4 | App frame, focus page, split panel and work panel |
| Marketing | 22 | Public pages, previews and price tables |
| Media | 1 | A video player with its controls, captions and small player |
| Navigation | 17 | Menus, a command palette, search, the side list, the large title bar, panel tabs and the top bar |
| Notices | 5 | Activity island, full-page notice, inline notice, toast and cookie bar |
| Notifications | 7 | Follow menu, subscribe popover, updates panel, inbox, notification panel, a what's new card and an update available card |
| Onboarding | 16 | Feature intro, tours, referrals, setup and first-run questions |
| Pickers | 4 | Method choice and record picker |
| Profile | 3 | Member page, profile card and character builder |
| Settings | 19 | Settings page and its sections |

## Prototype library

The library has 5 prototypes in 3 categories. Each prototype holds a record and a sketch for each side. See each prototype and its "Best for" line in [`docs/prototypes.md`](docs/prototypes.md).

| Category | Prototypes | Holds |
| --- | ---: | --- |
| Communication | 3 | A chat with channels and a thread panel, a forum of discussions, and a support chat |
| Data | 1 | A CSV import, with the column match and the fix of the rows with errors |
| Profile | 1 | A profile page, with the header image, the photo and the fields |

## Run and verify

Open `assets/sketch-pages.html` in a browser to see the gallery of the templates, the prototypes and the patterns. See a picture of each template in [`docs/templates.md`](docs/templates.md).

Run the tests with `python3 -m unittest discover -s tests`. The browser tests skip until you install Playwright and its Chromium: `pip install -r requirements-dev.txt` and `python3 -m playwright install chromium`. CI sets `REQUIRE_BROWSER_TESTS=1`, so there a missing Playwright fails the tests.

`tests/test_image_upload_modal_browser.py` runs on a phone in portrait and in landscape. With `UI_MATRIX=full`, it runs on 10 screen sizes, the Galaxy Z Fold 7 and Z Flip 7 devices with their cover screens, and an iPhone Duo of 466×678 and 890×626.

A pull request gate checks each file under `patterns/`, `templates/` and `prototypes/` for a Source note or a web address. A name check runs in a private flow before a pattern reaches this repository. The repository keeps no name or hash list.

## Licence

Apache License 2.0. See `LICENSE`.
