# Prototype library

The library has 3 prototypes in 3 categories. A prototype is a whole recorded run of one task, drawn as one sketch for each side that takes part. A part of a page is a pattern, in [library.md](library.md). A whole page is a template, in [templates.md](templates.md).

Each prototype folder holds `prototype.md`, which names each side and each state of each side. Each side holds its sketch, `<side>.html`, and its record, `<side>.md`. A sketch opens on its first state. The address `#state-id` shows another state.

Start a review of a task that has more than one screen and more than one side from the prototype whose "Best for" line fits the task. A prototype value is a proposal to the designer, not a design-system token.

## data

| Prototype | Best for |
| --- | --- |
| [`data/csv-import`](../prototypes/data/csv-import/) | a person brings many records into a product from a CSV or spreadsheet file, such as contacts, products or members, and checks them before the import. The prototype shows the whole import, from the choice of the file to the column match, the fix of the rows with errors, and the import. The side is `prototypes/data/csv-import/importer.html` with 11 states. |

## profile

| Prototype | Best for |
| --- | --- |
| [`profile/profile-page`](../prototypes/profile/profile-page/) | a person edits their own profile page: the header image, the photo, and the profile fields with Save. The prototype shows the whole page, from the first look at the profile to a saved change and a failed save. The side is `prototypes/profile/profile-page/member.html` with 18 states. |

## support

| Prototype | Best for |
| --- | --- |
| [`support/support-chat`](../prototypes/support/support-chat/) | a support chat inside a product, where a customer asks a question in a chat window and a support agent answers from an inbox. The prototype shows both sides of the same conversation, from the first question to a rating, an answer by email and a second conversation. The sides are `prototypes/support/support-chat/agent.html` with 24 states and `prototypes/support/support-chat/customer.html` with 44 states. |
