# Pattern library

The library has 168 patterns in 15 categories. A category names a job of the interface, not a product area. Each pattern folder holds `pattern.md`, `transitions.json` and `sketch.html`.

Start a sketch from the `sketch.html` of a pattern whose "Best for" line fits the screen. A pattern value is a proposal to the designer, not a design-system token.

## account

| Pattern | Best for |
| --- | --- |
| [`account/email-code-signup`](../library/account/email-code-signup/) | the sign-up of a work tool that signs in with an emailed code, creates a workspace, and then runs a short paged onboarding. Use it for a passwordless sign-in, a "building your workspace" wait, and a 5-step setup pager with skip on each step. |
| [`account/live-preview-signup`](../library/account/live-preview-signup/) | the sign-up of a team product, where each answer can show its result at once. Use it when a new team names its workspace, says what it uses the product for, and takes its first steps in the app. |
| [`account/oauth-consent`](../library/account/oauth-consent/) | a person lets an outside app act for their account, and later takes that right back in Settings. |
| [`account/passkey-sign-in`](../library/account/passkey-sign-in/) | a product that holds money or private data, where people come back often on their own device. A passkey signs the person in with one press and the lock of the device, with no code to type. Use it when the product keeps a password as the other way. Use the template `sign-in/email` when the product has only a password. Use `account/email-code-signup` when the product has no password and sends a code to the e-mail. |
| [`account/step-up-check`](../library/account/step-up-check/) | a product that holds money or private data, where a signed-in person proves again who they are before a risky change, such as a new sign-in method. |
| [`account/two-step-sign-in`](../library/account/two-step-sign-in/) | a product that holds money or private data, where a correct password is not enough proof of the person. Use it as the step after a sign-in with a password, for a person who has a code app. A sign-in with a passkey does not need this step, because the device has already checked the person. Use `account/step-up-check` when the person is already in the product and starts a risky change. |
| [`account/waitlist`](../library/account/waitlist/) | a person asks for access to a new service and needs a clear result. |

## analytics

| Pattern | Best for |
| --- | --- |
| [`analytics/account-list`](../library/analytics/account-list/) | a card on an overview page that compares the money in a few accounts, pots or wallets, and opens one of them. |
| [`analytics/balance-card`](../library/analytics/balance-card/) | a person opens a money product to see how much money the business has now, and how the total moved over a period that they choose. |
| [`analytics/breakdown-table`](../library/analytics/breakdown-table/) | a report that splits the money in and the money out of a range into their largest parts, with each part's share of the total. |
| [`analytics/cashflow-chart`](../library/analytics/cashflow-chart/) | a report that shows whether each month or quarter earned or burned money, and how the money in and the money out moved. |
| [`analytics/dashboard-grid`](../library/analytics/dashboard-grid/) | a dashboard home where each person chooses which cards to see, their order and their size, and the same layout must hold from a phone to a wide screen. |
| [`analytics/day-grid-scroller`](../library/analytics/day-grid-scroller/) | a daily count over many weeks, such as activity, contributions or sales, in a grid that is wider than the screen. The reader cares most about the newest days, and goes back in time by scrolling sideways. |
| [`analytics/earnings-estimate-slider`](../library/analytics/earnings-estimate-slider/) | a page that offers a savings or an investment product, where a person wants to see what their own balance earns, and what a higher balance earns. |
| [`analytics/flow-chart`](../library/analytics/flow-chart/) | a report that shows where the money of a period came from and where it went, in one picture. |
| [`analytics/range-brush`](../library/analytics/range-brush/) | any chart over time where a person sets the shown range by a drag, and needs to see where that range sits in the whole time. |
| [`analytics/report-controls`](../library/analytics/report-controls/) | the top of a report page, where a person sets what the whole report shows: a saved view, filters, a date range and the direction of the money. |
| [`analytics/summary-card`](../library/analytics/summary-card/) | a small card on an overview page that answers one question about one part of the product, such as "how much of the limit is used" or "how many bills are late", and links to the full page. |
| [`analytics/table-summary-graphs`](../library/analytics/table-summary-graphs/) | a long table of money records, where a person first wants the totals of the rows on show, and sometimes wants to see them as charts without leaving the table. |
| [`analytics/usage-meter`](../library/analytics/usage-meter/) | a meter of a used amount against a limit, with a box of details that opens. |
| [`analytics/usage-overview`](../library/analytics/usage-overview/) | a product that gives a business a credit line for its cards, where an admin checks how much of the limit is in use, when the next repayment leaves, and what changed the balance each month. |
| [`analytics/written-insights`](../library/analytics/written-insights/) | any page with data where a program writes its few most useful facts in plain sentences, next to a chart, a table or a list, for a reader who does not read the data. |

## communication

| Pattern | Best for |
| --- | --- |
| [`communication/accepted-answer`](../library/communication/accepted-answer/) | a question forum where one comment is the accepted answer, and a reader who scrolls the thread finds that comment at once. |
| [`communication/answer-excerpt`](../library/communication/answer-excerpt/) | a question forum with long threads, where a reader gets the accepted answer directly under the question and does not read each comment. |
| [`communication/answered-mark`](../library/communication/answered-mark/) | a question forum where a reader wants to know first if a question has an accepted answer, and who gave it. |
| [`communication/app-in-a-chat`](../library/communication/app-in-a-chat/) | an assistant that puts a small working app into a conversation. Use it when a person does a short task in an app without leaving the chat, and a longer task needs the whole screen. |
| [`communication/assistant-dock`](../library/communication/assistant-dock/) | a business tool with an assistant that answers questions about the person's own data. The assistant is a small window on each page, so a question does not take the person away from the page. |
| [`communication/assistant-history`](../library/communication/assistant-history/) | an assistant where a person starts many short conversations and sometimes needs an old answer again. One button of the assistant page opens the past conversations with a search, and the page keeps its place. |
| [`communication/assistant-page`](../library/communication/assistant-page/) | a business tool with an assistant that answers questions about the person's own data and does commands. The assistant has its own page for long work, and the empty page gives the person one clear place to start. |
| [`communication/avatar-badges`](../library/communication/avatar-badges/) | a chat product where a person sees at a glance which chat is the main one and which chats have new messages. |
| [`communication/channel-thread-panel`](../library/communication/channel-thread-panel/) | a team chat with busy channels, where a person sees which message has a thread, reads its last reply without leaving the channel, and reads and answers the thread while the channel keeps its place. |
| [`communication/chat-list`](../library/communication/chat-list/) | a phone app where a person picks one chat from all their chats, or finds a chat by its text. |
| [`communication/comment-row`](../library/communication/comment-row/) | a product where members write comments on a post or a question, and a reader sees who wrote each comment, when, and with which role. |
| [`communication/comment-sort`](../library/communication/comment-sort/) | a product where a post gets many comments, and a reader chooses the order: the oldest first, the newest first, or the most votes first. |
| [`communication/comment-thread`](../library/communication/comment-thread/) | a product where members discuss one post. A reader follows each line of talk, answers in the right place and reacts without a new comment. |
| [`communication/conversation-pane`](../library/communication/conversation-pane/) | a chat app where one-to-one and small group conversations get their own page. Use it for a list of conversations beside the open conversation, with a reading pane and a composer. |
| [`communication/create-a-chat`](../library/communication/create-a-chat/) | a phone app where a person makes a new chat and gives it an avatar that tells it apart from the other chats. |
| [`communication/forum-list`](../library/communication/forum-list/) | a product where each post starts a discussion that members come back to. A member finds a discussion or starts one. |
| [`communication/message-box`](../library/communication/message-box/) | A person writes a message or a reply in a chat, comment thread, or support conversation. |
| [`communication/reaction-bar`](../library/communication/reaction-bar/) | a product where a member answers a post or a comment with one mark, and sees which marks other members gave, without a new comment. |
| [`communication/reply-list`](../library/communication/reply-list/) | a product where members answer a comment, and each answer stays next to its comment. A reader sees the newest answers first and gets the earlier ones when the talk matters. |
| [`communication/reply-tree`](../library/communication/reply-tree/) | a product where many members answer one post, and an answer gets its own answers. A reader sees each reply, and a line shows which comment a reply answers. |
| [`communication/short-post-feed`](../library/communication/short-post-feed/) | a product where members post short messages many times a day and the feed has no end. A member sees what happens now and decides on each post in a few seconds. |
| [`communication/starter-prompts`](../library/communication/starter-prompts/) | an assistant in a business tool, where a new person does not know what to ask. An empty conversation shows some example questions about the person's own data, and one click asks one of them. |
| [`communication/sticky-thread-head`](../library/communication/sticky-thread-head/) | a product with long threads. A reader far down the page sees which thread it is and its state, and goes to the top in one step. |
| [`communication/support-widget`](../library/communication/support-widget/) | a product whose support team answers its customers inside the product. A customer starts a chat, opens an earlier conversation or sends a ticket form, and stays on the page of the product. |
| [`communication/thread-card`](../library/communication/thread-card/) | a team chat with busy channels. In the channel, a person sees which message has a thread, how active the thread is, and its last reply. |
| [`communication/thread-closed-note`](../library/communication/thread-closed-note/) | a product where a thread can stop: it goes quiet and is put away, or a moderator stops it. A reader sees at the message field why they cannot write, and what opens the thread again. |
| [`communication/update-feed`](../library/communication/update-feed/) | a product where groups post updates, and a member keeps up with them in one stream. The member reads each post in full and answers without leaving the stream. |
| [`communication/voice-message`](../library/communication/voice-message/) | a chat where a person listens to a spoken message, and records one in place of text. |
| [`communication/vote-control`](../library/communication/vote-control/) | a product where members sort the comments of a post by their worth, and a reader gives one vote to a comment or a question. |

## data

| Pattern | Best for |
| --- | --- |
| [`data/bulk-action-bar`](../library/data/bulk-action-bar/) | a work tool where a person gives many records of a list the same change, such as a status, an owner or a date, in one step, and then goes on with the same records. |
| [`data/card-strips`](../library/data/card-strips/) | a team product where a member wants a look at each group of records before a choice. |
| [`data/catalog`](../library/data/catalog/) | a product with one set of records that people scan by picture, compare by field and follow by status. |
| [`data/catalog-with-sets`](../library/data/catalog-with-sets/) | a product with a large catalog of offers or items, such as partner offers, courses, templates or goods. A person looks for one item by name or by category, or takes a ready set of items for a common need. |
| [`data/date-range-picker`](../library/data/date-range-picker/) | a popover or a strip that sets a start date and an end date. |
| [`data/document-inbox`](../library/data/document-inbox/) | a business that gets bills from suppliers, where a person collects the bills in one place and moves each bill from received to approved, scheduled and paid. |
| [`data/document-library`](../library/data/document-library/) | a business product that makes many documents for a customer over the years, such as statements, tax forms, agreements and letters. The customer comes a few times a year to get one file fast. |
| [`data/document-match`](../library/data/document-match/) | a finance product where a person matches a bank transaction with an invoice, and checks the data read from the invoice against the document, one decision at a time. |
| [`data/empty-state`](../library/data/empty-state/) | a tool with many list pages that are empty for a new account. Each empty page says what shows there later and gives the first action, with as much help as the list needs. |
| [`data/fact-cards`](../library/data/fact-cards/) | a team product where a member scans many records by their main numbers, and then opens one record. |
| [`data/filter-bar`](../library/data/filter-bar/) | a long list of payments, where a person narrows the list by date, by words or by amount, and sometimes by a less common field. |
| [`data/filterable-list`](../library/data/filterable-list/) | a business tool that asks its people for small actions, such as an approval, a missing receipt or a document to sign. One page lists each action that waits for this person, with its due date. |
| [`data/kanban`](../library/data/kanban/) | a team product where a member compares the groups of its records, such as the stages, and then opens one record. |
| [`data/leaderboard`](../library/data/leaderboard/) | a team product where a member compares many records by their rank in one number, and then opens one record. |
| [`data/list-with-pane`](../library/data/list-with-pane/) | a product that gives payment cards to the people of a business, where a cardholder or an admin checks one card: its spend against its limit, its number, and the controls to freeze it or change the limit. |
| [`data/ranked-groups`](../library/data/ranked-groups/) | a team product where a member compares groups of records by one number first, and then wants the best records of each group. |
| [`data/record-page`](../library/data/record-page/) | a money product where a person opens one account to see what it holds, to get the numbers that a sender needs, and to check the last payments. |
| [`data/record-summary`](../library/data/record-summary/) | a team product where a member reads the main numbers of one record, then the course of one number, and then the facts. |
| [`data/record-table`](../library/data/record-table/) | a money product where a business has a few accounts, and a person checks the balance of each, moves money between them, and sets rules that move money on a schedule. |
| [`data/sort-heads`](../library/data/sort-heads/) | a team product where a member compares 2 or more numbers of many records at the same time, and then opens one record. |
| [`data/table-cell-edit`](../library/data/table-cell-edit/) | a money product where a person reads each payment in and out, and sorts each payment into a category without leaving the list. |
| [`data/table-pager`](../library/data/table-pager/) | a money product where a person reads a long list of records, such as transactions or an audit log, pages forward and back, and must know how many records the list has and where it ends. |
| [`data/table-view-menus`](../library/data/table-view-menus/) | a table of payments that a person reads in a few fixed ways, such as by month for the books or by recipient for a review. |
| [`data/wide-grid`](../library/data/wide-grid/) | a team product where a member chooses one group of records, and then scans all records of that group. |

## docs

| Pattern | Best for |
| --- | --- |
| [`docs/api-code-examples`](../library/docs/api-code-examples/) | a developer copies a request for one API operation in the language of the developer, and sees an example of the response. |
| [`docs/api-endpoint-reference`](../library/docs/api-endpoint-reference/) | a developer reads what one API operation needs and what it returns, before the developer writes the call. |
| [`docs/api-navigation`](../library/docs/api-navigation/) | a developer finds one endpoint in an API reference with 100 endpoints or more, by group or by name. |
| [`docs/docs-header`](../library/docs/docs-header/) | a developer reads the docs of an API and moves between the kinds of docs and between the versions of the API. |
| [`docs/help-center-home`](../library/docs/help-center-home/) | a customer looks for the help article of one task, by search or by the section of the product. |

## layouts

| Pattern | Best for |
| --- | --- |
| [`layouts/app-frame`](../library/layouts/app-frame/) | a business suite with many sections, where a person moves between sections all day and reaches the search, the main job, the news and their account from each page. |
| [`layouts/task-page`](../library/layouts/task-page/) | the full page of one task, where a person works from a top line through a body to a foot with Back and Next. |

## marketing

| Pattern | Best for |
| --- | --- |
| [`marketing/alternating-feature-bands`](../library/marketing/alternating-feature-bands/) | a visitor of a public product page reads 3 to 5 benefits in turn, each with its own picture as proof. |
| [`marketing/article-card-carousel`](../library/marketing/article-card-carousel/) | a reader of a publication home looks through 6 to 10 stories of one topic in one row. |
| [`marketing/benefit-summary-grid`](../library/marketing/benefit-summary-grid/) | a visitor of a public product page reads 4 to 6 short benefits of a service before the long sections. |
| [`marketing/closing-call-to-action`](../library/marketing/closing-call-to-action/) | a visitor at the end of a public product page starts with the product or talks to a person. |
| [`marketing/customer-logo-strip`](../library/marketing/customer-logo-strip/) | a visitor of a public page sees which companies use or back the product, in one glance. |
| [`marketing/customer-story-carousel`](../library/marketing/customer-story-carousel/) | a visitor of a public page reads 2 to 5 short customer stories, each with a large photo. |
| [`marketing/editorial-article`](../library/marketing/editorial-article/) | a reader of a publication reads one long story, sees who wrote it, shares it and goes on to a related story. |
| [`marketing/editorial-index`](../library/marketing/editorial-index/) | a reader of the home of a publication sees the newest story first and finds the other stories by section and by topic. |
| [`marketing/feature-card-grid`](../library/marketing/feature-card-grid/) | a visitor of a public product page compares 4 to 6 areas of a product that have the same weight. |
| [`marketing/feature-preview`](../library/marketing/feature-preview/) | a visitor of a public product page reads 3 to 5 areas of a product one at a time, each with its own preview. |
| [`marketing/inline-film-controls`](../library/marketing/inline-film-controls/) | a visitor of a public page watches a short film that starts alone with no sound, and controls it with 2 buttons. |
| [`marketing/paired-service-offer`](../library/marketing/paired-service-offer/) | a visitor of the page of an add-on product reads the offer of the add-on beside the base product that it needs. |
| [`marketing/press-card-grid`](../library/marketing/press-card-grid/) | a visitor of a public page reads what the press says about a company and opens an article. |
| [`marketing/pricing-feature-matrix`](../library/marketing/pricing-feature-matrix/) | a visitor of a public pricing page checks each feature of 3 plans, group by group. |
| [`marketing/pricing-plan-columns`](../library/marketing/pricing-plan-columns/) | a visitor of a public pricing page compares 3 plans side by side and changes the billing period. |
| [`marketing/product-preview-hero`](../library/marketing/product-preview-hero/) | a visitor of a public product page reads what one product does, sees its screen and starts with an email address. |
| [`marketing/question-accordion`](../library/marketing/question-accordion/) | a visitor reads a list of 6 to 15 questions and opens only the answers that the visitor needs. |
| [`marketing/scene-hero`](../library/marketing/scene-hero/) | a visitor of a public product page reads one promise and starts with an email address. |
| [`marketing/service-price-list`](../library/marketing/service-price-list/) | a visitor of a public product page reads the price and the delivery time of each single service. |
| [`marketing/split-product-hero`](../library/marketing/split-product-hero/) | a visitor of the page of one add-on product reads its name and its promise beside one picture, and starts with an email address. |
| [`marketing/trust-evidence-strip`](../library/marketing/trust-evidence-strip/) | a visitor of a public page reads 3 or 4 numbers that show how many people trust the product. |
| [`marketing/vertical-feature-story`](../library/marketing/vertical-feature-story/) | a visitor of a public product page follows a short story of 3 or 4 product scenes while the visitor scrolls. |
| [`marketing/volume-rate-table`](../library/marketing/volume-rate-table/) | a visitor of a public product page finds the rate for the size of the company and for one of 3 options. |

## navigation

| Pattern | Best for |
| --- | --- |
| [`navigation/account-menu`](../library/navigation/account-menu/) | a team product where a signed-in member reaches their own account: who is signed in, their settings and the way out. |
| [`navigation/action-menu`](../library/navigation/action-menu/) | a money product with a few ways to move money, where a person starts any of them from each page. |
| [`navigation/action-row`](../library/navigation/action-row/) | the top of an overview page, where a person starts the most common jobs of the product without a menu. |
| [`navigation/bottom-sheet`](../library/navigation/bottom-sheet/) | a phone app shows a short set of choices over the screen, and the person goes back to the screen with one move. |
| [`navigation/editorial-header`](../library/navigation/editorial-header/) | a reader of a publication with 10 to 15 topics goes to one topic, or searches all stories, from each page. |
| [`navigation/global-search`](../library/navigation/global-search/) | a business tool with many kinds of record, where a person goes from any screen to a page or a record by its name, without the menus. |
| [`navigation/product-switcher`](../library/navigation/product-switcher/) | a suite of 2 to 4 products under one sign-in, where a person changes the product many times a day and the frame stays the same. |
| [`navigation/side-list`](../library/navigation/side-list/) | a signed-in product where a person moves between sections, child pages and groups from a list at the side of the frame. |
| [`navigation/sidebar-bookmarks`](../library/navigation/sidebar-bookmarks/) | a tool with many pages and records, where each person keeps the few pages of their own day one click away in the side list. |
| [`navigation/site-directory-footer`](../library/navigation/site-directory-footer/) | a visitor at the end of a page of a large public site finds each main page of the site in one place. |
| [`navigation/site-mega-menu`](../library/navigation/site-mega-menu/) | a visitor of a large public site finds a product, a use case, a resource or a company page from the header. |
| [`navigation/swipe-back`](../library/navigation/swipe-back/) | a phone app where a person goes into a record and comes back with one thumb, without a reach to the top of the screen. |
| [`navigation/top-bar`](../library/navigation/top-bar/) | a signed-in product where a person reaches the search, the main action, the news and the account from a bar at the top of the frame. |
| [`navigation/topics-tree`](../library/navigation/topics-tree/) | a chat product that sorts the messages of a channel into topics, where a person goes to one topic of one channel. |

## notices

| Pattern | Best for |
| --- | --- |
| [`notices/cookie-consent-bar`](../library/notices/cookie-consent-bar/) | a visitor of a public site accepts, refuses or chooses the purposes for which the site stores data, without leaving the page. |
| [`notices/full-page-notice`](../library/notices/full-page-notice/) | a product that changes something that each account must act on before a date, such as a move to a new provider. After the sign-in, one page with only the notice stands before the product. It gives the date, what the tool does, what happens without it, and one action to start. |
| [`notices/inline-notice`](../library/notices/inline-notice/) | a page that tells the person one fact about this page, with at most one action. The fact helps, and the page works without it. Do not use it for an error that stops the work, or for the result of an action. |

## notifications

| Pattern | Best for |
| --- | --- |
| [`notifications/follow-menu`](../library/notifications/follow-menu/) | a product where a member follows a product, a topic or a person with one button, and sets how many alerts come. |
| [`notifications/subscribe-popover`](../library/notifications/subscribe-popover/) | a product that a person follows with no account. The person chooses where the alerts go: an email address, a phone number or a feed reader. |
| [`notifications/updates-panel`](../library/notifications/updates-panel/) | a product that changes often, where the people who use it each day learn what is new without a visit to a different site. A panel below its own button in the top bar lists the news of the product, the newest first. Use it for news that the maker of the product sends to each person. Do not use it for notifications, which are the events of a person's own work. |

## onboarding

| Pattern | Best for |
| --- | --- |
| [`onboarding/coachmark-tip`](../library/onboarding/coachmark-tip/) | a product that adds a new part to a screen that people already know. One tip points at the new part until the person closes it. |
| [`onboarding/explainer-dialog`](../library/onboarding/explainer-dialog/) | a page with one rule or one number that people often do not understand, where a short explanation with the values of this account and a picture helps, and the person stays on the page. |
| [`onboarding/feature-banner`](../library/onboarding/feature-banner/) | a page that people open each day, where the product tells them one time about a new feature of this page, and they start it or close the news. |
| [`onboarding/feature-intro-benefits`](../library/onboarding/feature-intro-benefits/) | a product with a feature that works only after other people join, where the first visit must give the reasons to invite them and still show the page that the feature becomes. |
| [`onboarding/feature-intro-steps`](../library/onboarding/feature-intro-steps/) | a product with a feature that a customer did not start yet, where the first visit must say in a few seconds what the feature does and how it works, and give one action to start. |
| [`onboarding/feature-tour`](../library/onboarding/feature-tour/) | a product with a feature that has several sub pages, where a new customer must see what each sub page is for and start the first record from the page itself. |
| [`onboarding/path-choice-cards`](../library/onboarding/path-choice-cards/) | a product that can do one job in 2 different ways, where a customer must choose one way before the feature starts, such as a built-in tool or a connection to a tool that they already use. |
| [`onboarding/referral-page`](../library/onboarding/referral-page/) | a product that grows through its customers, where a customer shares one link, sees the reward for each side, and follows each invited company until the reward is paid. |
| [`onboarding/setup-steps-card`](../library/onboarding/setup-steps-card/) | a business account that needs several steps over days or weeks before a change is complete, where some steps wait for the provider and not for the person. A card on the home page says what is done, what happens now and what comes next. |
| [`onboarding/starter-tiles`](../library/onboarding/starter-tiles/) | a page with helpers that a person can turn on, where the page offers 2 to 4 ready ways to start, each as a tile with a glyph, a name and one line that says what it does. |
| [`onboarding/team-setup-steps`](../library/onboarding/team-setup-steps/) | a product where a business lets its people spend with company cards, and an admin sets up the first people: who spends, what each role can see, how much each card gets, and which rules apply. |

## pickers

| Pattern | Best for |
| --- | --- |
| [`pickers/method-choice`](../library/pickers/method-choice/) | a money product where a person brings money in from outside, and must choose between a few ways that differ in speed and effort. |
| [`pickers/option-row-cards`](../library/pickers/option-row-cards/) | a page where a person chooses one of a few ways to do a task, and each way opens its own screen. |
| [`pickers/record-picker`](../library/pickers/record-picker/) | a phone app where a person looks through a set of records, makes the set smaller, and does one action on a record. |
| [`pickers/rule-start-dialog`](../library/pickers/rule-start-dialog/) | a product where a person sets an automation, and can start it from a ready-made rule, from an empty form, or from a sentence in their own words. |

## profile

| Pattern | Best for |
| --- | --- |
| [`profile/character-builder`](../library/profile/character-builder/) | a mobile character or avatar builder where the user picks parts and sees the result at once, then saves to a profile. Use it for a profile avatar maker or a game character maker. |
| [`profile/member-profile`](../library/profile/member-profile/) | a product where each member has a public page. A visitor decides who a member is, reads what the member posted and goes to the pages of the member on other sites. |
| [`profile/portfolio-profile`](../library/profile/portfolio-profile/) | a product where the value of a member is the work that the member published. A visitor finds the work of a member and decides whether to follow or hire the member. |
| [`profile/profile-card`](../library/profile/profile-card/) | a product where members meet in a conversation. A visitor needs a short answer to "who is this" and then continues the conversation. |

## settings

| Pattern | Best for |
| --- | --- |
| [`settings/account-rule`](../library/settings/account-rule/) | a product with a few safety rules for the whole account, where an admin sees for each rule if it is on, what it does now, and changes it with care. |
| [`settings/add-ons`](../library/settings/add-ons/) | a person looks for an add-on for a product, searches and filters a large catalog, reads about one item and adds it to their account. |
| [`settings/audit-log`](../library/settings/audit-log/) | a business product where an admin checks who did what and when, for a review or after a problem. A strip of days shows when the account was busy, and the list below gives each action as a sentence. |
| [`settings/change-password`](../library/settings/change-password/) | a product with a password, where a signed-in person changes it in a small window: the old password, the new one 2 times, and one choice to log out the other devices. |
| [`settings/connected-apps`](../library/settings/connected-apps/) | a signed-in reader sees each outside app that uses their account, with its access, the connect date and the last use, and disconnects one app after a confirmation. For a short list of the clients of a workspace inside a settings window, use `account/oauth-consent`. |
| [`settings/coverage-status`](../library/settings/coverage-status/) | a product that keeps the money of a customer under a protection limit, where the customer checks how much of the balance is protected and what to do with the part above the limit. |
| [`settings/fact-rows`](../library/settings/fact-rows/) | a business product where an admin checks the facts of the company or of their own profile, and changes one fact at a time. Some facts are fixed after the sign-up. |
| [`settings/integrations`](../library/settings/integrations/) | a business product with a short, fixed set of connections to other tools, where an admin sees which are on and finds one more to connect. For a large catalog with a search, use `settings/add-ons`. |
| [`settings/label-table`](../library/settings/label-table/) | a business tool where an admin keeps one short list of labels that the team chooses from, such as categories, tags or cost centres, and decides in which parts of the product each label shows. |
| [`settings/members-list`](../library/settings/members-list/) | a person who manages a shared account, such as a family or a small team, sees each member with a role and the last activity, invites a member with a role, decides on a request to join, and signs a member out of one device or of all devices. For the profile that other members see, use `profile/member-profile`. |
| [`settings/notification-settings`](../library/settings/notification-settings/) | a product that sends events on more than one channel and has more than 15 kinds of event. A member chooses which events notify them on each channel, and turns a channel off without losing the choices for its events. |
| [`settings/passkey-setup`](../library/settings/passkey-setup/) | a product that holds money or private data, where a signed-in person adds a passkey of this device or of a phone, so that the next sign-in needs no password and no code. |
| [`settings/plans-and-billing`](../library/settings/plans-and-billing/) | a product family where one account can pay for more than one product, and an admin checks which plans are active, what each costs, and which other product can start. |
| [`settings/recovery-codes`](../library/settings/recovery-codes/) | a product with a second sign-in step, where a person gets a set of one-time backup codes, saves them, replaces them, and signs in with one code when the phone or the passkey is not there. |
| [`settings/rule-list`](../library/settings/rule-list/) | a product where the people of a business spend company money, and an admin decides which rules each payment must follow, such as a receipt, a note or a category. |
| [`settings/settings`](../library/settings/settings/) | a desktop work app with many groups of settings, where a person leaves the work for a time to find, change and check settings, then goes back to the work. |
| [`settings/sign-in-methods`](../library/settings/sign-in-methods/) | a product that holds money or private data, where each person manages the ways that prove who they are: passkeys, second steps, recovery codes and the password. |
| [`settings/theme-switch-preview-cards`](../library/settings/theme-switch-preview-cards/) | a signed-in reader chooses how the product looks in a section of its own, and sees a small picture of each choice before choosing. The choice applies at once, with no Save button. For a product that has the look only as a short choice in its account menu, use the theme submenu of `navigation/account-menu`. |
| [`settings/two-step-setup`](../library/settings/two-step-setup/) | a product that holds money or private data, where a signed-in person turns on a second sign-in step with a code app: a check, a choice of method, a code to scan and a first code as the proof. |

## tasks

| Pattern | Best for |
| --- | --- |
| [`tasks/edit-dialog`](../library/tasks/edit-dialog/) | a small window that changes one value, with one field, Cancel, Save and one error line. |
| [`tasks/form-with-live-preview`](../library/tasks/form-with-live-preview/) | a product that lets a business ask its customers for money, where a person writes an invoice and must see the document, the page that the payer opens and the e-mail before anything is sent. |
| [`tasks/line-items`](../library/tasks/line-items/) | rows that a person adds and removes in a form, with a total below them. |
| [`tasks/task-form`](../library/tasks/task-form/) | a customer portal of a support team, where a customer sends a new ticket with a subject, a description and a few fields that the team chose, and sees help articles before the customer sends it. |
| [`tasks/task-steps`](../library/tasks/task-steps/) | a payment to another party, where a person must set the method, the amount, the date and the notes, and check each fact before the money leaves. |

