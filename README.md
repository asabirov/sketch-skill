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

1. The agent chooses a category and starts from one of its 48 templates.
2. The kit in `assets/` gives the marks, controls, themes and focus states.
3. The agent changes the template words and rows for the screen.

## What's where

| Path | Holds |
| --- | --- |
| `SKILL.md` | The entry point |
| `references/` | The sketch rules |
| `assets/` | The kit and the template gallery |
| `templates/` | The categorized template library |
| `library/` | Reusable pattern records and sketches, listed in [`docs/library.md`](docs/library.md) |

## Template categories

| Category | Templates | Best for |
| --- | ---: | --- |
| App shell | 3 | Product navigation |
| Home | 3 | Starting a task |
| Conversation | 3 | Chat screens |
| List | 5 | Browsing items |
| Catalog | 1 | Browsing add-ons |
| Projects | 1 | Opening workspaces |
| Project | 1 | Viewing one workspace |
| Search | 2 | Finding product content |
| Menu | 1 | Account actions |
| Settings | 8 | Product preferences |
| Landing | 1 | A public product page |
| Notes | 2 | Writing and reading items |
| Detail | 1 | Viewing one record |
| Form | 1 | Completing one form |
| Dashboard | 1 | Viewing key metrics |
| Chart | 5 | Showing values over time |
| Board | 1 | Moving items by stage |
| Checkout | 1 | Completing a purchase |
| Pricing | 1 | Comparing plans |
| Sign in | 1 | Signing in |
| Onboarding | 3 | Setting up a product |
| Empty | 1 | Showing no data |
| Mobile | 1 | Phone navigation |

## Pattern library

The library has 86 patterns in 9 categories. Each pattern holds a record, its transitions and a sketch. See each pattern and its "Best for" line in [`docs/library.md`](docs/library.md).

| Category | Patterns | Holds |
| --- | ---: | --- |
| Account | 5 | Sign-up, waitlist, OAuth consent, connected apps |
| Analytics | 11 | Account list, action row, balance card, breakdown table, cash flow chart, dashboard grid, filter bar, flow chart, range brush, summary card, written insights |
| Chat | 16 | Chat list, conversation pane, message or reply box with attachments, channel thread panel, create a chat, voice message, avatar badges, app in a chat |
| Content | 25 | Feeds, catalog views, comment threads, document match, fact cards, forum list, kanban, timeline, product page, leaderboard, marketplace, bulk action bar, table pager, day grid scroller |
| Navigation | 8 | User menu, foot menu, topics tree, swipe back |
| Notifications | 5 | Notification inbox, inbox popover, activity feed, follow menu, subscribe popover |
| Profile | 4 | Member profile, portfolio profile, profile card, character builder |
| Settings | 6 | Settings modal, settings, notification settings by event and by channel, theme switch, members list |
| Sheets | 6 | Bottom sheets, catalogue sheets |

## Run and verify

Open `assets/sketch-pages.html` in a browser to see the template gallery. See a picture of each template in [`docs/templates.md`](docs/templates.md).

Run the tests with `python3 -m unittest discover -s tests`. The browser tests skip until you install Playwright and its Chromium: `pip install -r requirements-dev.txt` and `python3 -m playwright install chromium`. CI sets `REQUIRE_BROWSER_TESTS=1`, so there a missing Playwright fails the tests.

A pull request gate checks each file under `library/` for a Source note or a web address. A name check runs in a private flow before a pattern reaches this repository. The repository keeps no name or hash list.

## Licence

Apache License 2.0. See `LICENSE`.
