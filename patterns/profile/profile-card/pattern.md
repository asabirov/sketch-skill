# Profile card

Captured: 2026-11-20, from public pictures.
Best for: a product where members meet in a conversation. A visitor needs a short answer to "who is this" and then continues the conversation.
Platforms: all
Row opens: no rows.
Patterns: none
Related: `profile/member-profile` is the public page of a member, with the posts of the member under the identity. The link of the card opens it.

## States

- `card`: a small card next to a name in the conversation, and the conversation stays. The card has a small banner, an avatar over the edge of the banner, the name, the member date, the role and a link to the full profile. Opens on: a click on a name in the conversation. A click outside the card or Escape closes it.
- `no-role`: the card of a member with no role. The card has no row for the role, and each other part stays. The source pictures show no such card, so the agent drew it. Opens on: a click on the name of a member who has no role.

## Transitions

The source is two pictures, and a picture shows no motion. So the sketch plays no transition, and `transitions.json` is empty.

- The conversation to `card`, and back. Trigger: a click on a name. A click outside the card or Escape closes it. Moves: the card shows and goes at once. 0 ms, none. estimated.
- `card` to the page of the member. Trigger: a click on the link of the card. Moves: not seen. The sketch shows a toast, because `profile/member-profile` draws that page.

## Hard cases

- No role: the `no-role` state. It is the designer's choice.
- Narrow screen: at 390 px the card is 300 px wide and stays inside the screen.
- A name near the bottom of the screen: the card opens above the name. The sketch does not draw this case.
- Keyboard: each name is a button. Enter or Space opens the card, the focus goes into the card, and Escape gives the focus back to the name.
- Long name: not seen.
- The member's own card, a blocked member and a slow network: not seen.

## Notes

- Job: in the middle of a conversation, the visitor learns who this is and then continues. So the profile comes to the visitor and does not replace the page. The card has no counts and no stream of posts.
- Until round `rev_e93e264e511e` this pattern was the variation `card` of `profile/member-profile`. In that round the owner chose that each layout is its own pattern.
- The source has 3 sizes: the small card next to a name, a large card over the dimmed conversation, and a panel beside a direct conversation. The sketch draws only the small card. The owner removed the large card, and the sketch never drew the panel.
- The owner removed these parts: the private note field, the activity of the member, the badge with the check mark, the friend request button and the message button. The source has each of them.
- The name in the conversation is a plain text button, not a chip. A name of a different member shows a toast, because the sketch has one sample card.
- The conversation behind the card is only a background. The sketch draws 3 messages and a message field, and they take no input.
- The sign-in prompt is a part of the pattern `profile/member-profile`. This sketch does not draw it.
- No fact of this pattern was checked in a real app.
- Keep these parts when the look changes: the conversation that stays behind the card, the card next to the name that opened it, and the link to the full profile.
- The sketch keeps no brand, colour, text or picture of the source. The sample member is fabricated.
- The source shows a handle with the name. The sketch shows the display name only, because a sample handle can be the handle of a real account.
