# Pattern library


The library has 185 patterns in 15 categories. A pattern is a part of a page. A whole page is a template, in [templates.md](templates.md). A whole recorded prototype is in [prototypes.md](prototypes.md). A category names a job of the interface, not a product area. Each pattern folder holds `pattern.md`, `transitions.json` and `sketch.html`. A pattern with variations holds one more file per variation, named `sketch-<variation>.html`. The `## Variations` section of `pattern.md` names the file of each variation. The `Patterns:` line of `pattern.md` names the patterns that the sketch uses, or says `none`. The `Platforms:` line of `pattern.md` names the platforms that the pattern fits: `mobile app`, `desktop app`, `web` or `all`.


Start a sketch from the `sketch.html` of a pattern whose "Best for" line fits the screen. A pattern value is a proposal to the designer, not a design-system token.


## account

| Pattern | Best for | Platforms |
| --- | --- | --- |
| [`account/email-code-signup`](../patterns/account/email-code-signup/) | the sign-up of a work tool that signs in with an emailed code, creates a workspace, and waits while the workspace is built. Use it for a passwordless sign-in, a "building your workspace" wait, and the new-login security email. | all |
| [`account/live-preview-signup`](../patterns/account/live-preview-signup/) | the sign-up of a team product, where each answer can show its result at once. Use it when a new team names its workspace, gives the name of the person who signs up, and gets the welcome email. | all |
| [`account/oauth-consent`](../patterns/account/oauth-consent/) | a person lets an outside app act for their account, and later takes that right back in Settings. | all |
| [`account/passkey-sign-in`](../patterns/account/passkey-sign-in/) | a product that holds money or private data, where people come back often on their own device. A passkey signs the person in with one press and the lock of the device, with no code to type. Use it when the product keeps a password as the other way. Use the template `account/sign-in-email` when the product has only a password. Use `account/email-code-signup` when the product has no password and sends a code to the e-mail. | all |
| [`account/step-up-check`](../patterns/account/step-up-check/) | a product that holds money or private data, where a signed-in person proves again who they are before a risky change, such as a new sign-in method. | all |
| [`account/two-step-sign-in`](../patterns/account/two-step-sign-in/) | a product that holds money or private data, where a correct password is not enough proof of the person. Use it as the step after a sign-in with a password, for a person who has a code app. A sign-in with a passkey does not need this step, because the device has already checked the person. Use `account/step-up-check` when the person is already in the product and starts a risky change. | all |
| [`account/waitlist`](../patterns/account/waitlist/) | a person asks for access to a new service and needs a clear result. | all |

## agents

| Pattern | Best for | Platforms |
| --- | --- | --- |
| [`agents/new-agent`](../patterns/agents/new-agent/) | an app where a person makes a new agent and gives it an avatar that tells it apart from the other agents. | all |

## analytics

| Pattern | Best for | Platforms |
| --- | --- | --- |
| [`analytics/account-list`](../patterns/analytics/account-list/) | a card on an overview page that compares the money in a few accounts, pots or wallets, and opens one of them. | all |
| [`analytics/add-filter-chips`](../patterns/analytics/add-filter-chips/) | a report reader adds a grouping, a comparison or a filter in two steps, then edits or removes its chip. | web |
| [`analytics/balance-card`](../patterns/analytics/balance-card/) | a person opens a money product to see how much money the business has now, and how the total moved over a period that they choose. | all |
| [`analytics/breakdown-table`](../patterns/analytics/breakdown-table/) | a report that splits the money in and the money out of a range into their largest parts, with each part's share of the total. | all |
| [`analytics/chart-data-table`](../patterns/analytics/chart-data-table/) | a report reader checks the exact value of each chart period without leaving the chart. | web |
| [`analytics/compare-period`](../patterns/analytics/compare-period/) | a report reader chooses an earlier period and checks its line against the current period. | web |
| [`analytics/dashboard-grid`](../patterns/analytics/dashboard-grid/) | a dashboard where each person adds, removes and reorders cards across screen widths. | all |
| [`analytics/day-grid-scroller`](../patterns/analytics/day-grid-scroller/) | a daily count over many weeks, such as activity, contributions or sales, in a grid that is wider than the screen. The reader cares most about the newest days, and goes back in time by scrolling sideways. | all |
| [`analytics/earnings-estimate-slider`](../patterns/analytics/earnings-estimate-slider/) | a page that offers a savings or an investment product, where a person wants to see what their own balance earns, and what a higher balance earns. | all |
| [`analytics/flow-chart`](../patterns/analytics/flow-chart/) | a report that shows where the money of a period came from and where it went, in one picture. | all |
| [`analytics/metric-detail`](../patterns/analytics/metric-detail/) | studying one metric over time, grouped by a dimension such as region or plan. | all |
| [`analytics/range-brush`](../patterns/analytics/range-brush/) | any chart over time where a person sets the shown range by a drag, and needs to see where that range sits in the whole time. | all |
| [`analytics/report-controls`](../patterns/analytics/report-controls/) | the top of a report page, where a person sets what the whole report shows: a saved view, filters, a date range and the direction of the money. | all |
| [`analytics/streak-counter`](../patterns/analytics/streak-counter/) | a phone app for a daily habit, where a person starts a count of days in a row, and later sees whether the count is safe, at risk or lost. | mobile app |
| [`analytics/summary-card`](../patterns/analytics/summary-card/) | a small card on an overview page that answers one question about one part of the product, such as "how much of the limit is used" or "how many bills are late", and links to the full page. | all |
| [`analytics/table-summary-graphs`](../patterns/analytics/table-summary-graphs/) | a long table of money records, where a person first wants the totals of the rows on show, and sometimes wants to see them as charts without leaving the table. | all |
| [`analytics/time-chart`](../patterns/analytics/time-chart/) | a report that shows how one value, or 2 values and their difference, moved over the periods of a range, with the totals of the range above the chart. | all |
| [`analytics/scatter-chart`](../patterns/analytics/scatter-chart/) | a small block of a dashboard or a report that compares 2 numbers of each item, such as return against risk, in a few named sets. | all |
| [`analytics/usage-meter`](../patterns/analytics/usage-meter/) | a meter of a used amount against a limit, with a box of details that opens. | all |
| [`analytics/usage-overview`](../patterns/analytics/usage-overview/) | a product that gives a business a credit line for its cards, where an admin checks how much of the limit is in use, when the next repayment leaves, and what changed the balance each month. | all |
| [`analytics/written-insights`](../patterns/analytics/written-insights/) | any page with data where a program writes its few most useful facts in plain sentences, next to a chart, a table or a list, for a reader who does not read the data. | all |

## communication

| Pattern | Best for | Platforms |
| --- | --- | --- |
| [`communication/app-in-a-chat`](../patterns/communication/app-in-a-chat/) | an assistant that puts a small working app into a conversation. Use it when a person does a short task in an app without leaving the chat, and a longer task needs the whole screen. | all |
| [`communication/assistant`](../patterns/communication/assistant/) | a business tool with an assistant that answers questions about the person's own data and does commands. One conversation shows as a full page for long work, and as a small window on each other page for a short question. | all |
| [`communication/message-box`](../patterns/communication/message-box/) | a person writes a message or a reply in a chat, comment thread, or support conversation. | all |
| [`communication/messenger`](../patterns/communication/messenger/) | an app where a person talks with people, groups and agents in separate chats. The person picks one chat from all their chats, reads it, answers, and goes back to the list. | all |
| [`communication/page-feedback`](../patterns/communication/page-feedback/) | people send feedback about the current page without leaving it. | web |
| [`communication/post-editor`](../patterns/communication/post-editor/) | a person writes a short post for a team feed, a community or a project page, and attaches files to it. | all |
| [`communication/reaction-bar`](../patterns/communication/reaction-bar/) | a product where a member answers a post or a comment with one mark, and sees which marks other members gave, without a new comment. | all |
| [`communication/reply-tree`](../patterns/communication/reply-tree/) | a product where many members answer one post, and an answer gets its own answers. A reader sees each reply, and a line shows which comment a reply answers. | all |
| [`communication/support-widget`](../patterns/communication/support-widget/) | a product whose support team answers its customers inside the product. A customer starts a chat, opens an earlier conversation or sends a ticket form, and stays on the page of the product. | all |
| [`communication/thread-panel`](../patterns/communication/thread-panel/) | a product where a message of a main column starts a thread, and the thread opens in a panel beside that column. | all |
| [`communication/voice-message`](../patterns/communication/voice-message/) | a chat where a person listens to a spoken message, and records one in place of text. | mobile app |
| [`communication/vote-control`](../patterns/communication/vote-control/) | a product where members sort the comments of a post by their worth, and a reader gives one vote to a comment or a question. | all |

## data

| Pattern | Best for | Platforms |
| --- | --- | --- |
| [`data/action-feedback`](../patterns/data/action-feedback/) | a product where a person does a small action on a record, such as follow, save or invite, and sees on the same button that the action is pending and then done. | all |
| [`data/activity-timeline`](../patterns/data/activity-timeline/) | an operator checks the order of changes to one record and adds context. | web |
| [`data/bulk-action-bar`](../patterns/data/bulk-action-bar/) | a work tool where a person gives many records of a list the same change, such as a status, an owner or a date, in one step, and then goes on with the same records. | all |
| [`data/catalog`](../patterns/data/catalog/) | a product with one set of records that people scan by picture, compare by field and follow by status. | all |
| [`data/checkout-one-page`](../patterns/data/checkout-one-page/) | a person buys a plan with seats and add-ons and pays by card on one page. The person sees the total from the first line to the button "Pay", and each change of the order changes the total in place. | all |
| [`data/date-range-picker`](../patterns/data/date-range-picker/) | a popover or a strip that sets a start date and an end date, in months or in days. | all |
| [`data/decision-stack`](../patterns/data/decision-stack/) | a product where a person goes through a short queue of records one at a time and gives each record one of 2 answers, such as skip or shortlist. | all |
| [`data/document-library`](../patterns/data/document-library/) | a business product that makes many documents for a customer over the years, such as statements, tax forms, agreements and letters. The customer comes a few times a year to get one file fast. | all |
| [`data/document-match`](../patterns/data/document-match/) | a finance product where a person matches a bank transaction with an invoice, and checks the data read from the invoice against the document, one decision at a time. | all |
| [`data/edit-dialog`](../patterns/data/edit-dialog/) | a small window that changes one value, with one field, Cancel, Save and one error line. | all |
| [`data/empty-state`](../patterns/data/empty-state/) | a list, a pane or a group with no record to show says why, and gives the next action. | all |
| [`data/fact-cards`](../patterns/data/fact-cards/) | a team product where a member scans many records by their main numbers, and then opens one record. | all |
| [`data/file-field`](../patterns/data/file-field/) | a form where a person adds one or more files to a record before saving, such as an application, a claim or a request. | all |
| [`data/filter-bar`](../patterns/data/filter-bar/) | a long list of payments, where a person narrows the list by date, by words or by amount, and sometimes by a less common field. | all |
| [`data/filter-tabs`](../patterns/data/filter-tabs/) | people narrow a long list to one status with one click. | web |
| [`data/filterable-list`](../patterns/data/filterable-list/) | a list that a person narrows with filters, puts in groups and sorts, such as the page of a business tool with each action that waits for this person: an approval, a missing receipt or a document to sign, each with its due date. The variation fixed-groups is a list of tickets in groups by who must act next. The variation stage-tabs is an inbox with one tab for each stage of a record, such as a bill. | all |
| [`data/form-add-rows`](../patterns/data/form-add-rows/) | rows that a person adds and removes in a form, with a total below them. | all |
| [`data/hold-to-confirm`](../patterns/data/hold-to-confirm/) | a product where one action is hard to take back, such as a delete, and a person confirms it with a hold on the button, and gets no dialog. | all |
| [`data/image-upload-modal`](../patterns/data/image-upload-modal/) | a person adds or replaces one image of a record or a setting, such as a logo or a cover, and each step from the choice of the file to the end of the upload stays in one window over the page. | all |
| [`data/kanban`](../patterns/data/kanban/) | a team product where a member compares the groups of its records, such as the stages, and then opens one record. | all |
| [`data/key-value-editor`](../patterns/data/key-value-editor/) | an operator maintains free key and value pairs on one record. | web |
| [`data/leaderboard`](../patterns/data/leaderboard/) | a team product where a member compares many records by their rank in one number, and then opens one record. | all |
| [`data/line-item-breakdown`](../patterns/data/line-item-breakdown/) | an operator checks how adjustments change the net amount of one record. | web |
| [`data/list-with-pane`](../patterns/data/list-with-pane/) | a list of records where a person checks one record after the other in a pane, and keeps the place in the list. | all |
| [`data/loading-state`](../patterns/data/loading-state/) | a product that reads each list from a server, where a read is fast most times and slow some times. The place of the content shows quiet rows while the read runs, and it says so when the read is slow or fails. A button that works shows it in the button, and work with a known total shows a bar. | all |
| [`data/new-item`](../patterns/data/new-item/) | a product where a person makes a new record, such as a ticket, a recipient, a payment or an invoice. The variation form asks on one page. The variation steps asks in steps. The variation live-preview shows the result beside the form. | all |
| [`data/page-drop`](../patterns/data/page-drop/) | a page of files, such as a project folder or a document store, where a person drops files anywhere on the page to upload them to the open folder. | all |
| [`data/property-sidebar`](../patterns/data/property-sidebar/) | an operator reads and copies the properties of one record beside its main content. | web |
| [`data/pull-to-refresh`](../patterns/data/pull-to-refresh/) | a phone app with a list that the server changes, where the person asks for the newest content with a pull down at the top of the list. | mobile app |
| [`data/record-page`](../patterns/data/record-page/) | a money product where a person opens one account to see what it holds, to get the numbers that a sender needs, and to check the last payments. | all |
| [`data/record-summary`](../patterns/data/record-summary/) | a team product where a member reads the main numbers of one record, then the course of one number, and then the facts. | all |
| [`data/record-table`](../patterns/data/record-table/) | a money product where a business has a few accounts, and a person checks the balance of each, moves money between them, and sets rules that move money on a schedule. | all |
| [`data/row-swipe-actions`](../patterns/data/row-swipe-actions/) | a product with a list of records, where a person does the most frequent action on one record with one move of the thumb on a touch device, or from a menu on the row on a pointer device, and does not open the record. | all |
| [`data/table-cell-edit`](../patterns/data/table-cell-edit/) | a money product where a person reads each payment in and out, and sorts each payment into a category without leaving the list. | all |
| [`data/table-pager`](../patterns/data/table-pager/) | a money product where a person reads a long list of records, such as transactions or an audit log, pages forward and back, and must know how many records the list has and where it ends. | all |
| [`data/table-settings`](../patterns/data/table-settings/) | a table reader changes visible columns and text wrapping without leaving the table. | all |
| [`data/table-view-menus`](../patterns/data/table-view-menus/) | a table of payments that a person reads in a few fixed ways, such as by month for the books or by recipient for a review. | all |

## docs

| Pattern | Best for | Platforms |
| --- | --- | --- |
| [`docs/api-code-examples`](../patterns/docs/api-code-examples/) | a developer copies a request for one API operation in the language of the developer, and sees an example of the response. | web |
| [`docs/api-endpoint-reference`](../patterns/docs/api-endpoint-reference/) | a developer reads what one API operation needs and what it returns, before the developer writes the call. | web |
| [`docs/api-navigation`](../patterns/docs/api-navigation/) | a developer finds one endpoint in an API reference with 100 endpoints or more, by group or by name. | web |
| [`docs/code-block`](../patterns/docs/code-block/) | a reader of docs or of a review sees the code of one file, sees which lines changed, and copies or downloads the file. | web |
| [`docs/docs-header`](../patterns/docs/docs-header/) | a developer reads the docs of an API and moves between the kinds of docs and between the versions of the API. | web |
| [`docs/help-center-home`](../patterns/docs/help-center-home/) | a customer looks for the help article of one task, by search or by the section of the product. | web |

## layouts

| Pattern | Best for | Platforms |
| --- | --- | --- |
| [`layouts/app-frame`](../patterns/layouts/app-frame/) | a signed-in product with sections, where a person moves between the sections all day and each page keeps the same frame. | all |
| [`layouts/focus-page`](../patterns/layouts/focus-page/) | the full page of one task, where a person sees only the task and one way out: a top line, a body, and a foot with Back and Next. | all |
| [`layouts/split-panel`](../patterns/layouts/split-panel/) | a product where a person reads one main column and opens a panel beside it for one record, and a drag on the line between them sets the width of the panel. | all |
| [`layouts/work-panel`](../patterns/layouts/work-panel/) | a product where a person works on one page and opens tools beside it, such as a terminal, a browser and notes, each in its own tab. | all |

## marketing

| Pattern | Best for | Platforms |
| --- | --- | --- |
| [`marketing/alternating-feature-bands`](../patterns/marketing/alternating-feature-bands/) | a visitor of a public product page reads 3 to 5 benefits in turn, each with its own picture as proof. | web |
| [`marketing/article-card-carousel`](../patterns/marketing/article-card-carousel/) | a reader of a publication home looks through 6 to 10 stories of one topic in one row. | web |
| [`marketing/benefit-summary-grid`](../patterns/marketing/benefit-summary-grid/) | a visitor of a public product page reads 4 to 6 short benefits of a service before the long sections. | web |
| [`marketing/closing-call-to-action`](../patterns/marketing/closing-call-to-action/) | a visitor at the end of a public product page starts with the product or talks to a person. | web |
| [`marketing/customer-logo-strip`](../patterns/marketing/customer-logo-strip/) | a visitor of a public page sees which companies use or back the product, in one glance. | web |
| [`marketing/customer-story-carousel`](../patterns/marketing/customer-story-carousel/) | a visitor of a public page reads 2 to 5 short customer stories, each with a large photo. | web |
| [`marketing/editorial-article`](../patterns/marketing/editorial-article/) | a reader of a publication reads one long story, sees who wrote it, shares it and goes on to a related story. | web |
| [`marketing/editorial-index`](../patterns/marketing/editorial-index/) | a reader of the home of a publication sees the newest story first and finds the other stories by section and by topic. | web |
| [`marketing/feature-card-grid`](../patterns/marketing/feature-card-grid/) | a visitor of a public product page compares 4 to 6 areas of a product that have the same weight. | web |
| [`marketing/feature-preview`](../patterns/marketing/feature-preview/) | a visitor of a public product page reads 3 to 5 areas of a product one at a time, each with its own preview. | web |
| [`marketing/inline-film-controls`](../patterns/marketing/inline-film-controls/) | a visitor of a public page watches a short film that starts alone with no sound, and controls it with 2 buttons. | web |
| [`marketing/paired-service-offer`](../patterns/marketing/paired-service-offer/) | a visitor of the page of an add-on product reads the offer of the add-on beside the base product that it needs. | web |
| [`marketing/press-card-grid`](../patterns/marketing/press-card-grid/) | a visitor of a public page reads what the press says about a company and opens an article. | web |
| [`marketing/pricing-feature-matrix`](../patterns/marketing/pricing-feature-matrix/) | a visitor of a public pricing page checks each feature of 3 plans, group by group. | web |
| [`marketing/pricing-plan-columns`](../patterns/marketing/pricing-plan-columns/) | a visitor of a public pricing page compares 3 plans side by side and changes the billing period. | web |
| [`marketing/product-preview-hero`](../patterns/marketing/product-preview-hero/) | a visitor of a public product page reads what one product does, sees its screen and starts with an email address. | web |
| [`marketing/question-accordion`](../patterns/marketing/question-accordion/) | a visitor reads a list of 6 to 15 questions and opens only the answers that the visitor needs. | web |
| [`marketing/scene-hero`](../patterns/marketing/scene-hero/) | a visitor of a public product page reads one promise and starts with an email address. | web |
| [`marketing/service-price-list`](../patterns/marketing/service-price-list/) | a visitor of a public product page reads the price and the delivery time of each single service. | web |
| [`marketing/split-product-hero`](../patterns/marketing/split-product-hero/) | a visitor of the page of one add-on product reads its name and its promise beside one picture, and starts with an email address. | web |
| [`marketing/trust-evidence-strip`](../patterns/marketing/trust-evidence-strip/) | a visitor of a public page reads 3 or 4 numbers that show how many people trust the product. | web |
| [`marketing/vertical-feature-story`](../patterns/marketing/vertical-feature-story/) | a visitor of a public product page follows a short story of 3 or 4 product scenes while the visitor scrolls. | web |
| [`marketing/volume-rate-table`](../patterns/marketing/volume-rate-table/) | a visitor of a public product page finds the rate for the size of the company and for one of 3 options. | web |

## navigation

| Pattern | Best for | Platforms |
| --- | --- | --- |
| [`navigation/account-menu`](../patterns/navigation/account-menu/) | a team product where a signed-in member reaches their own account: who is signed in, their settings and the way out. | all |
| [`navigation/action-menu`](../patterns/navigation/action-menu/) | a record with a few actions that a person uses less often, where one button holds them in a menu next to the record. | all |
| [`navigation/action-row`](../patterns/navigation/action-row/) | the top of an overview page, where a person starts the most common jobs of the product without a menu. | all |
| [`navigation/bottom-sheet`](../patterns/navigation/bottom-sheet/) | a phone app shows a short set of choices over the screen, such as the menu of the account, and the person goes back to the screen with one move. On a tablet and a large screen, the same menu opens beside the foot of a narrow side rail. | all |
| [`navigation/command-palette`](../patterns/navigation/command-palette/) | a tool with many commands, where a person runs a command from the keyboard by its name, without the menus. | all |
| [`navigation/context-menu-preview`](../patterns/navigation/context-menu-preview/) | a phone app with a list of records, where each record has many actions, and a person does one of them from the list and keeps the place in the list. | mobile app |
| [`navigation/editorial-header`](../patterns/navigation/editorial-header/) | a reader of a publication with 10 to 15 topics goes to one topic from each page. | web |
| [`navigation/global-search`](../patterns/navigation/global-search/) | a business tool with many kinds of record, where a person goes from any screen to a page or a record by its name, without the menus. | all |
| [`navigation/large-title-bar`](../patterns/navigation/large-title-bar/) | a phone app where each main page shows its name in large letters at the top, the name stays in view while the person scrolls, and the search is one pull away. | mobile app |
| [`navigation/panel-tabs`](../patterns/navigation/panel-tabs/) | one record or one area with a few parts of equal weight, where a person changes the part and stays on the page. | all |
| [`navigation/product-switcher`](../patterns/navigation/product-switcher/) | a suite of 2 to 4 products under one sign-in, where a person changes the product many times a day and the frame stays the same. | all |
| [`navigation/side-list`](../patterns/navigation/side-list/) | a signed-in product where a person moves between sections, child pages and groups from a list at the side of the frame. | all |
| [`navigation/sidebar-shortcuts`](../patterns/navigation/sidebar-shortcuts/) | a tool with many pages, where each person keeps frequently used pages one click away. | all |
| [`navigation/site-directory-footer`](../patterns/navigation/site-directory-footer/) | a visitor at the end of a page of a large public site finds each main page of the site in one place. | web |
| [`navigation/site-mega-menu`](../patterns/navigation/site-mega-menu/) | a visitor of a large public site finds a product, a use case, a resource or a company page from the header. | web |
| [`navigation/swipe-back`](../patterns/navigation/swipe-back/) | a phone app where a person goes into a record and comes back with one thumb, without a reach to the top of the screen. | mobile app |
| [`navigation/top-bar`](../patterns/navigation/top-bar/) | a signed-in product where a person reaches the search, the main action, the news and the account from a bar at the top of the frame. | all |

## notices

| Pattern | Best for | Platforms |
| --- | --- | --- |
| [`notices/activity-island`](../patterns/notices/activity-island/) | a product that keeps one live activity in view while a person does other work, such as a call, a timer or a track that plays. | all |
| [`notices/cookie-consent-bar`](../patterns/notices/cookie-consent-bar/) | a visitor of a public site accepts, refuses or chooses the purposes for which the site stores data, without leaving the page. | web |
| [`notices/full-page-notice`](../patterns/notices/full-page-notice/) | a product that changes something that each account must act on before a date, such as a move to a new provider. After the sign-in, one page with only the notice stands before the product. It gives the date, what the tool does, what happens without it, and one action to start. | all |
| [`notices/inline-notice`](../patterns/notices/inline-notice/) | a page that tells the person one fact about this page, with at most one action. The fact helps, and the page works without it. Do not use it for an error that stops the work, or for the result of an action. | all |
| [`notices/toast`](../patterns/notices/toast/) | a product where an action of the person takes effect at once, and the person can take it back for a short time. One short message at the foot of the screen says what just happened on this page. A failed action gets a message that stays, and an action that takes time gets one message that turns into its result. | all |

## notifications

| Pattern | Best for | Platforms |
| --- | --- | --- |
| [`notifications/follow-menu`](../patterns/notifications/follow-menu/) | a product where a member follows a product, a topic or a person with one button, and sets how many alerts come. | all |
| [`notifications/inbox`](../patterns/notifications/inbox/) | a product that sends a person many notifications each day, where the person works through them in one place: reads one, puts one off to a later time, puts one away, and comes back to the ones that were put off. | all |
| [`notifications/notification-panel`](../patterns/notifications/notification-panel/) | a product where events of a person's own work arrive while the person does a different job: a mention, a request, an approval or a finished job. The person sees at once that an event came, reads the newest events without a change of page, and goes to the record of one event. | all |
| [`notifications/subscribe-popover`](../patterns/notifications/subscribe-popover/) | a product that a person follows with no account. The person chooses where the alerts go: an email address, a phone number or a feed reader. | all |
| [`notifications/update-available-card`](../patterns/notifications/update-available-card/) | a desktop app that updates itself, where the app tells a person that a new version is ready. The person starts the update, follows it, and restarts the app at a moment that suits them. | desktop app |
| [`notifications/updates-panel`](../patterns/notifications/updates-panel/) | a product that changes often, where the people who use it each day learn what is new without a visit to a different site. A panel below its own button in the top bar lists the news of the product, the newest first. Use it for news that the maker of the product sends to each person. Do not use it for notifications, which are the events of a person's own work. | all |
| [`notifications/whats-new-card`](../patterns/notifications/whats-new-card/) | a product that people open each day, where the product tells them one time about one piece of news with a preview. The news is a new feature, and they try it, set it up or put it off. Or the news is a change that the product already made, and they accept it or turn it off. Or the news of a big release waits at the foot of the side list as a quiet card with no buttons, and a click opens a window with all the news. Or the product has no side list, and the same quiet card floats at the bottom left corner of the window, over the content. | all |

## onboarding

| Pattern | Best for | Platforms |
| --- | --- | --- |
| [`onboarding/coachmark-tip`](../patterns/onboarding/coachmark-tip/) | a product that adds a new part to a screen that people already know. One tip points at the new part until the person closes it. | all |
| [`onboarding/explainer-dialog`](../patterns/onboarding/explainer-dialog/) | a page with one rule or one number that people often do not understand, where a short explanation with the values of this account and a picture helps, and the person stays on the page. | all |
| [`onboarding/feature-banner`](../patterns/onboarding/feature-banner/) | a page that people open each day, where the product tells them one time about a new feature of this page, and they start it or close the news. | all |
| [`onboarding/feature-intro-benefits`](../patterns/onboarding/feature-intro-benefits/) | a product with a feature that works only after other people join, where the first visit must give the reasons to invite them and still show the page that the feature becomes. | all |
| [`onboarding/feature-intro-steps`](../patterns/onboarding/feature-intro-steps/) | a product with a feature that a customer did not start yet, where the first visit must say in a few seconds what the feature does and how it works, and give one action to start. | all |
| [`onboarding/feature-tour`](../patterns/onboarding/feature-tour/) | a product with a feature that has several sub pages, where a new customer must see what each sub page is for and start the first record from the page itself. | all |
| [`onboarding/first-run-questions`](../patterns/onboarding/first-run-questions/) | an app on a phone, a tablet or a wide screen that needs a few answers from a new person before its first screen can show that person's own content. | all |
| [`onboarding/first-steps-checklist`](../patterns/onboarding/first-steps-checklist/) | the first tasks of a new workspace, in one card inside the app. The card lists a few steps. One step is open, with a note and its main button. A tick moves a step to a folded list of completed steps, and a ring with a count shows the progress until the workspace is ready. | all |
| [`onboarding/path-choice-cards`](../patterns/onboarding/path-choice-cards/) | a product that can do one job in 2 different ways, where a customer must choose one way before the feature starts, such as a built-in tool or a connection to a tool that they already use. | all |
| [`onboarding/referral-page`](../patterns/onboarding/referral-page/) | a product that grows through its customers, where a customer shares one link, sees the reward for each side, and follows each invited company until the reward is paid. | all |
| [`onboarding/setup-steps-card`](../patterns/onboarding/setup-steps-card/) | a business account that needs several steps over days or weeks before a change is complete, where some steps wait for the provider and not for the person. A card on the home page says what is done, what happens now and what comes next. | all |
| [`onboarding/start-action-cards`](../patterns/onboarding/start-action-cards/) | a person starts independent tasks or learns about one product area before using it. | all |
| [`onboarding/starter-tiles`](../patterns/onboarding/starter-tiles/) | a page with helpers that a person can turn on, where the page offers 2 to 4 ready ways to start, each as a tile with a glyph, a name and one line that says what it does. | all |
| [`onboarding/team-setup-steps`](../patterns/onboarding/team-setup-steps/) | a product where a business lets its people spend with company cards, and an admin sets up the first people: who spends, what each role can see, how much each card gets, and which rules apply. | all |
| [`onboarding/tip-carousel`](../patterns/onboarding/tip-carousel/) | a guidance rail that shows one dismissible learning tip at a time. | web |
| [`onboarding/workspace-setup-steps`](../patterns/onboarding/workspace-setup-steps/) | the setup steps a new team does before the app, where a person tells who they are, invites the people they work with, connects one or more tools, says what they use the product for, and sees an optional plan offer. | all |

## pickers

| Pattern | Best for | Platforms |
| --- | --- | --- |
| [`pickers/method-choice`](../patterns/pickers/method-choice/) | a money product where a person brings money in from outside, and must choose between a few ways that differ in speed and effort. | all |
| [`pickers/option-row-cards`](../patterns/pickers/option-row-cards/) | a page where a person chooses one of a few ways to do a task, and each way opens its own screen. | all |
| [`pickers/record-picker`](../patterns/pickers/record-picker/) | a task where a person chooses records from a long set. The variation page chooses one record with a search field on a full page. The variation sheet-many chooses many records with checkboxes, in a sheet on a phone and in a dialog from 600 px. | all |
| [`pickers/rule-start-dialog`](../patterns/pickers/rule-start-dialog/) | a product where a person sets an automation, and can start it from a ready-made rule, from an empty form, or from a sentence in their own words. | all |

## profile

| Pattern | Best for | Platforms |
| --- | --- | --- |
| [`profile/character-builder`](../patterns/profile/character-builder/) | a mobile character or avatar builder where the user picks parts and sees the result at once, then saves to a profile. Use it for a profile avatar maker or a game character maker. | mobile app |
| [`profile/member-profile`](../patterns/profile/member-profile/) | a product where each member has a page that the team reads. A person decides who the member is from the banner, the picture, the role and a short text, and then reads what the member did this week or opens the projects of the member. | all |
| [`profile/profile-card`](../patterns/profile/profile-card/) | a product where members meet in a conversation. A visitor needs a short answer to "who is this" and then continues the conversation. | all |

## settings

| Pattern | Best for | Platforms |
| --- | --- | --- |
| [`settings/account-rule`](../patterns/settings/account-rule/) | a product with a few safety rules for the whole account, where an admin sees for each rule if it is on, what it does now, and changes it with care. | all |
| [`settings/active-sessions`](../patterns/settings/active-sessions/) | a product with an account, where a signed-in person sees each device that is signed in, reads where and when it was used, and signs one device or all other devices out. | all |
| [`settings/add-ons`](../patterns/settings/add-ons/) | a person looks for an add-on for a product, searches and filters a large catalog, reads about one item and adds it to their account. | all |
| [`settings/api-keys`](../patterns/settings/api-keys/) | a product with an API, where a signed-in person makes a key for a script or a tool, copies it once, sees each key with its permissions, and revokes a key that is not safe. | all |
| [`settings/audit-log`](../patterns/settings/audit-log/) | a business product where an admin checks who did what and when, for a review or after a problem. A strip of days shows when the account was busy, and the list below gives each action as a sentence. | all |
| [`settings/change-password`](../patterns/settings/change-password/) | a product with a password, where a signed-in person changes it in a small window: the old password, the new one 2 times, and one choice to log out the other devices. | all |
| [`settings/connected-accounts`](../patterns/settings/connected-accounts/) | a product with an account, where a signed-in person links their own account in another product, such as a code host or a calendar, and sees and removes each link. | all |
| [`settings/coverage-status`](../patterns/settings/coverage-status/) | a product that keeps the money of a customer under a protection limit, where the customer checks how much of the balance is protected and what to do with the part above the limit. | all |
| [`settings/fact-rows`](../patterns/settings/fact-rows/) | a business product where an admin checks the facts of the company or of their own profile, and changes one fact at a time. Some facts are fixed after the sign-up. | all |
| [`settings/integrations`](../patterns/settings/integrations/) | a business product with a short, fixed set of connections to other tools, where an admin sees which are on and finds one more to connect. For a large catalog with a search, use `settings/add-ons`. | all |
| [`settings/label-table`](../patterns/settings/label-table/) | a business tool where an admin keeps one short list of labels that the team chooses from, such as categories, tags or cost centres, and decides in which parts of the product each label shows. | all |
| [`settings/members-list`](../patterns/settings/members-list/) | a person who manages a shared account, such as a family or a small team, sees each member with a role and the last activity, invites a member with a role, decides on a request to join, and signs a member out of one device or of all devices. For the profile that other members see, use `profile/member-profile`. | all |
| [`settings/notification-settings`](../patterns/settings/notification-settings/) | a product that sends events on more than one channel and has more than 15 kinds of event. A member chooses which events notify them on each channel, and turns a channel off without losing the choices for its events. | all |
| [`settings/passkey-setup`](../patterns/settings/passkey-setup/) | a product that holds money or private data, where a signed-in person adds a passkey of this device or of a phone, so that the next sign-in needs no password and no code. | all |
| [`settings/per-section-save-settings`](../patterns/settings/per-section-save-settings/) | a settings page of a product where a person keeps their own settings. The page shows only the current values as text, and each change saves for its row, with no Save button on the page. A toast names each saved change. The page has many kinds of value: one-part text, parts, a list, a theme, a web address, check boxes, a radio group, switches, a fixed value, a secret and a danger row. | all |
| [`settings/plans-and-billing`](../patterns/settings/plans-and-billing/) | an admin of a paid account who checks the plan, the payment card, the use of the period against the plan limits and the invoices on one page, and pays a failed invoice. | all |
| [`settings/recovery-codes`](../patterns/settings/recovery-codes/) | a product with a second sign-in step, where a person gets a set of one-time backup codes, saves them, replaces them, and signs in with one code when the phone or the passkey is not there. | all |
| [`settings/rule-list`](../patterns/settings/rule-list/) | a product where the people of a business spend company money, and an admin decides which rules each payment must follow, such as a receipt, a note or a category. | all |
| [`settings/settings`](../patterns/settings/settings/) | a desktop work app with many groups of settings, where a person leaves the work for a time to find, change and check settings, then goes back to the work. | desktop app |
| [`settings/sign-in-methods`](../patterns/settings/sign-in-methods/) | a product that holds money or private data, where each person manages the ways that prove who they are: passkeys, second steps, recovery codes and the password. | all |
| [`settings/theme-switch-preview-cards`](../patterns/settings/theme-switch-preview-cards/) | a signed-in reader chooses how the product looks in a section of its own, and sees a small picture of each choice before choosing. The choice applies at once, with no Save button. For a product that has the look only as a short choice in its account menu, use the theme submenu of `navigation/account-menu`. | all |
| [`settings/two-step-setup`](../patterns/settings/two-step-setup/) | a product that holds money or private data, where a signed-in person turns on a second sign-in step with a code app: a check, a choice of method, a code to scan and a first code as the proof. | all |
