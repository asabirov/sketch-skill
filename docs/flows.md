# Flow library

The library has 1 flow in 1 category. A flow is a whole recorded run of one task, drawn as one sketch for each side that takes part. A part of a page is a pattern, in [library.md](library.md). A whole page is a template, in [templates.md](templates.md).

Each flow folder holds `flow.md`, which names each side and each state of each side. Each side holds its sketch, `<side>.html`, and its record, `<side>.md`. A sketch opens on its first state. The address `#state-id` shows another state.

Start a review of a task that has more than one screen and more than one side from the flow whose "Best for" line fits the task. A flow value is a proposal to the designer, not a design-system token.

## support

| Flow | Best for |
| --- | --- |
| [`support/support-chat`](../flows/support/support-chat/) | a support chat inside a product, where a customer asks a question in a chat window and a support agent answers from an inbox. The flow shows both sides of the same conversation, from the first question to a rating, an answer by email and a second conversation. The sides are `flows/support/support-chat/agent.html` with 24 states and `flows/support/support-chat/customer.html` with 44 states. |
