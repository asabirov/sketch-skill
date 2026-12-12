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

1. The agent chooses a category and starts from one of its 37 templates, or from a pattern or a prototype of the library.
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
| Board | 1 | Moving items by stage |
| Chart | 4 | Showing values over time |
| Checkout | 1 | Completing a purchase |
| Conversation | 3 | Chat screens |
| Dashboard | 1 | Viewing key metrics |
| Empty | 2 | Showing no data |
| Form | 1 | Completing one form |
| Home | 3 | Starting a task |
| List | 3 | Browsing items |
| Marketing | 1 | A public product page |
| Menu | 1 | Account actions and search |
| Mobile | 1 | Phone navigation |
| Notes | 1 | Writing and reading items |
| Onboarding | 3 | Setting up a product |
| Project | 1 | Viewing one workspace |
| Projects | 1 | Opening workspaces |
| Settings | 8 | Product preferences |
| Sign in | 1 | Signing in |

## Pattern library

The library has 157 patterns in 15 categories. Each pattern holds a record, its transitions and a sketch. See each pattern and its "Best for" line in [`docs/library.md`](docs/library.md).

| Category | Patterns | Holds |
| --- | ---: | --- |
| Account | 7 | Sign-up, waitlist, OAuth consent |
| Agents | 1 | A form that makes a new agent with an avatar |
| Analytics | 15 | Reports, dashboards, totals and charts |
| Communication | 12 | Chats, an assistant, a thread panel, replies, reactions and a post editor |
| Data | 29 | Lists, catalogs, tables, panes, forms, file uploads, an image upload modal, loading states and their parts |
| Docs | 5 | Help centre and API references |
| Layouts | 3 | App frame, focus page and split panel |
| Marketing | 23 | Public pages, previews and price tables |
| Navigation | 13 | Menus, search, the side list and the top bar |
| Notices | 4 | Full-page notice, inline notice, toast and cookie bar |
| Notifications | 5 | Follow menu, subscribe popover, updates panel, inbox and notification panel |
| Onboarding | 13 | Feature intro, tours, referrals and setup |
| Pickers | 4 | Method choice and record picker |
| Profile | 4 | Member page, profile card, avatar upload and character builder |
| Settings | 19 | Settings page and its sections |

## Prototype library

The library has 5 prototypes in 4 categories. Each prototype holds a record and a sketch for each side. See each prototype and its "Best for" line in [`docs/prototypes.md`](docs/prototypes.md).

| Category | Prototypes | Holds |
| --- | ---: | --- |
| Communication | 2 | A chat with channels and a thread panel, and a forum of discussions |
| Data | 1 | A CSV import, with the column match and the fix of the rows with errors |
| Profile | 1 | A profile page, with the header image, the photo and the fields |
| Support | 1 | A support chat, with the customer side and the agent side |

## Run and verify

Open `assets/sketch-pages.html` in a browser to see the gallery of the templates, the prototypes and the patterns. See a picture of each template in [`docs/templates.md`](docs/templates.md).

Run the tests with `python3 -m unittest discover -s tests`. The browser tests skip until you install Playwright and its Chromium: `pip install -r requirements-dev.txt` and `python3 -m playwright install chromium`. CI sets `REQUIRE_BROWSER_TESTS=1`, so there a missing Playwright fails the tests.

`tests/test_image_upload_modal_browser.py` runs on a phone in portrait and in landscape. With `UI_MATRIX=full`, it runs on 10 screen sizes, the Galaxy Z Fold 7 and Z Flip 7 devices with their cover screens, and an iPhone Duo of 466×678 and 890×626.

A pull request gate checks each file under `patterns/`, `templates/` and `prototypes/` for a Source note or a web address. A name check runs in a private flow before a pattern reaches this repository. The repository keeps no name or hash list.

## Licence

Apache License 2.0. See `LICENSE`.
