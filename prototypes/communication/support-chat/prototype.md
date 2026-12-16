# Support chat

Best for: a support chat inside a product, where a customer asks a question in a chat window and a support agent answers from an inbox. The prototype shows both sides of the same conversation, from the first question to a rating, an answer by email and a second conversation.
Sides: 2. The agent side has 24 states and the customer side has 44 states.
Related: `communication/support-widget`, the pattern of the chat window of a support team. `communication/message-box`, the box that writes a reply. `data/filterable-list`, the pattern of the filter bar of the inbox. `data/list-with-pane`, the pattern of the quiet filter buttons.

A prototype is a whole recorded run, with one sketch for each side. Each state is one recorded picture or one step between pictures. Use a prototype to review the order of the steps and what each side sees at each step. Use a pattern to draw one part of a page, and a template to draw one whole page.

## Sides

| Side | Sketch | Record | States |
| --- | --- | --- | ---: |
| The agent answers from the inbox | `agent.html` | `agent.md` | 24 |
| The customer asks in the chat window | `customer.html` | `customer.md` | 44 |

Each sketch is one page. It opens on its first state, and the address `#state-id` shows any other state. The record of a side holds its decisions, the recorded motion of each state, the controls that work, the layout at each width and the checks.

## How the sides meet

The agent sees what the customer does, and the customer sees what the agent does. The sides use one set of sample words: the customer `mira@example.com`, the workspace "Northwind" and the agent "Alex Kim".

| Moment | Customer state | Agent state |
| --- | --- | --- |
| The customer sends the first question | `c07-message-sent-0s6` | `a02-inbox-new-conversation-arrived` |
| The agent answers | `c12-reply-arrives-0s5` | `a05-reply-sent` |
| The customer sends a picture | `c16-attachment-sent` | `a07-customer-message-with-picture` |
| The agent snoozes the conversation | `c20-customer-while-snoozed` | `a13-snoozed` |
| The agent closes the conversation | `c21-after-agent-closed` | `a15-closed-toast` |
| The customer writes again | `c22-customer-reopens-closed` | `a19-reopened-by-customer` |
| The customer rates the conversation | `c28-rating-submitted` | `a42-rating-received` |
| The agent answers while the customer is away | `c40-customer-left-site` | `a43-reply-to-away-customer` |
| The customer answers by email | `c43-email-reply-sent` | `a44-email-answer-arrives` |
| The customer starts a second conversation | `c44-new-conversation-sent` | `a45-second-conversation-arrives` |

## Agent side states

1. `a01-inbox-all`
2. `a02-inbox-new-conversation-arrived`
3. `a03-conversation-open`
4. `a04-reply-box-typed`
5. `a05-reply-sent`
6. `a06-customer-typing`
7. `a07-customer-message-with-picture`
8. `a07b-second-reply-sent`
9. `a08-reply-type-menu`
10. `a09-note-typed`
11. `a10-note-added`
12. `a10a-customer-details`
13. `a11-assign-menu`
14. `a12-snooze-menu`
15. `a13-snoozed`
16. `a14-unsnoozed-by-customer-reply`
17. `a15-closed-toast`
18. `a19-reopened-by-customer`
19. `a40-reopened-conversation-open`
20. `a41-closed-with-rating-request`
21. `a42-rating-received`
22. `a43-reply-to-away-customer`
23. `a44-email-answer-arrives`
24. `a45-second-conversation-arrives`

## Customer side states

1. `c01-launcher-closed`
2. `c02-new-conversation-empty`
3. `c03-conversation-options-menu`
4. `c04-expanded-window`
5. `c05-messages-list-empty`
6. `c06-composer-typed`
7. `c07-message-sent-0s6`
8. `c07a-article-links`
9. `c07b-article-open`
10. `c07c-article-back`
11. `c08-after-send-3s`
12. `c09-email-form-filled`
13. `c10-email-submitted`
14. `c11-agent-typing`
15. `c12-reply-arrives-0s5`
16. `c13-reply-arrived`
17. `c14-attachment-staged`
18. `c15-attachment-sending`
19. `c16-attachment-sent`
20. `c16a-options-in-conversation`
21. `c16b-search-open`
22. `c16c-search-typed`
23. `c16d-search-closed`
24. `c16e-transcript-downloaded`
25. `c17-notification-while-closed`
26. `c18-opened-from-notification`
27. `c18b-new-divider-back-hover`
28. `c19-messages-list-one`
29. `c20-customer-while-snoozed`
30. `c21-after-agent-closed`
31. `c22-customer-reopens-closed`
32. `c23-rating-arrives-1s`
33. `c24-rating-prompt`
34. `c25-rating-hover`
35. `c26-rating-chosen`
36. `c27-rating-comment-typed`
37. `c28-rating-submitted`
38. `c40-customer-left-site`
39. `c41-reply-email`
40. `c42-email-reply-typed`
41. `c43-email-reply-sent`
42. `c44-new-conversation-sent`
43. `c45-messages-list-two`
44. `c46-older-conversation-open`
