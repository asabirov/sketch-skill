# Referral page

Captured: 2026-12-01, recorded by an agent
Best for: a product that grows through its customers, where a customer shares one link, sees the reward for each side, and follows each invited company until the reward is paid.
Row opens: no rows. A row of the list is the status of one invite, and it does not open. The designer chose it, because the source pictures show no row.
Related: `account/waitlist` gives a person a link to share before they have an account. This page is for a customer with an account, and it follows each invite to its reward. `data/empty-state` holds the forms of an empty list, and this page uses its form `ghost-rows`. `data/sort-heads` has the column heads that sort.

## States

- `empty`: the title, then 2 columns. The left column is a filled card with the amount of the reward in large digits, its cents in small raised digits, and its name. The right column has a short heading, 2 reasons with an icon each, and the link in a labelled field with a copy button inside its end. A filled button next to the field invites by e-mail, with a mail icon after its words. Below, the head of the list with the company, the start date with a sort mark, the status and the reward. The list is empty, and a plain box stands for its pale rows. A line at the foot of the page links to the terms. Opens on: the link of the settings.
- `copied`: the copy button shows a check mark in place, and a toast says that the link is copied. The capture did not press the button, so the agent drew this state. Opens on: the copy button.
- `invite`: a small window with one field for e-mail addresses, a short text that the person can read before it goes, and "Send" and "Cancel". The capture did not press the button, so the agent drew this state. Opens on: the invite button.
- `list`: the list has one row for each invited company, with its start date, a status word and the reward. A paid reward shows the amount, and a reward that waits shows what is missing. The source pictures show no such state, so the agent drew it. The sort mark of the start date turns the order of the rows. Opens on: the first accepted invite.

## Transitions

- `empty` to `copied`. Trigger: a click on the copy button. Moves: the icon changes to a check mark at once, and it changes back after about 2 s. 0 ms, none. estimated. The capture did not press the button.
- `empty` to `invite`, and back. Trigger: a click on the invite button, on "Cancel", or Escape. Moves: the window shows and goes at once. 0 ms, none. estimated.

## Hard cases

- A reward with a condition: the reason line gives the condition in plain words, such as the first payment within 90 days. The status of a row says which part is still missing.
- An invite that ended: the row stays with the status "Ended", so the person does not wait for it.
- A long link: the field cuts the link at its end, and the copy button still copies all of it.
- Narrow screen: the reward card goes above the reasons, and the invite button goes below the link field.
- Many invites: the list is sorted by the start date, the newest first.

## Notes

- The reward is the largest thing on the page, and it is a number. The 2 reasons say what each side gets, and the second reason is for the friend.
- The link is in view, in a field that looks like something to copy. A person does not have to open a share window to get it.
- The list makes the reward believable. Each invite has a status, so the person sees that the product keeps the count.
- Nothing moves when a state changes: the check mark takes the place of the copy icon, the message is a toast, the window lies over the page, and the columns of the list keep their width when the first rows arrive.
- Local components: `sketch-input-group` is the link field with the copy button inside it. The glyphs `money`, `truck` and `mail` are the icons of the 2 reasons and of the invite button.
- Parts of the source that the sketch leaves out: the pattern of the source's reward card and the name of its agreement.
