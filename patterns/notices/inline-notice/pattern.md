# Inline notice

Captured: 2026-12-01, recorded by an agent
Best for: a page that tells the person one fact about this page, with at most one action. The fact helps, and the page works without it. Do not use it for an error that stops the work, or for the result of an action.
Platforms: all
Row opens: no rows
Patterns: none
Related: `onboarding/feature-banner` presents a new feature with a picture and a filled button. `onboarding/coachmark-tip` points at one part of a screen. `notifications/updates-panel` lists the news of the whole product, and this notice gives one fact on the page that it is about. `notices/toast` is the result of one action, and it leaves. This notice stays on the page. `data/empty-state` is the body of an empty list. `analytics/usage-overview` is a page with the form line, and `settings/sign-in-methods` is a page with the form box.

## States

- `line`: one line with a wash between the title of the page and its content. It has an info icon, one sentence, one link with an arrow, and a close button at the right end. Opens on: a page that has one new fact for this person.
- `box`: one framed box in the section that it is about, between the text of the section and its list. It has a heading, 1 or 2 sentences with a "Learn more" link, and one lighter button. It has no close button. Opens on: a page where the person can make one thing better now.
- `closed`: the page with no notice. The content starts directly below the title. The source has a close button, but the capture did not click it. The sketch draws this state. Opens on: the close button of the line, or the button of the box.

## Transitions

- `line` to `closed`. Trigger: the close button. Moves: the line goes, and the content below it moves up at once. 0 ms, none. estimated. The capture did not click the close button.
- `box` to `closed`. Trigger: the button of the box. Moves: the action starts. When its condition is true, the box is gone on the next visit. 0 ms, none. estimated. The capture did not click the button.

## Hard cases

- Long text: the sentence wraps, and the link goes below it. The icon and the close button stay at the top of the line.
- Narrow screen: the line and the box take the full width. The button of the box stays below the text.
- More than one fact for one page: the page shows one notice, the most important one. A column of notices pushes the content down.
- An error that stops the work, such as a failed payment: this pattern does not apply. The person must not be able to close such a message. The source shows no warning form and no error form.
- The result of an action, such as "Saved": this pattern does not apply. A short message that goes after some seconds says it.
- Notice closed: it stays closed on each later visit of this person. estimated.
- Screen reader: the line has the role of a status, and the close button has the name "Close the notice". After the close, the focus goes to the title of the page.

## Notes

- Form `line`: use it for news that the person only reads, such as a changed limit. One sentence and one link are the maximum. The person can close it.
- Form `box`: use it for advice that the person can act on from this page. It stays until the advice no longer applies, so it has no close button.
- The notice is in the flow of the page. It covers nothing, and it does not move while the person reads.
- The line has less weight than a button: a wash and small text. The box has one lighter button, so the main action of the page stays the strongest.
- The notice says the fact, not the feeling. It has no "Good news" and no exclamation mark.
- The mark of the line is an icon and the wash together. The meaning does not come from a colour alone.
- Local components: `sketch-notice` is the line, with the same style text as in `analytics/usage-overview`. `sketch-link` is its link. `sketch-button soft` is the lighter button of the box and of the title line.
- Parts of the source that the sketch leaves out: the subjects of the source's notices and the page parts around them.
