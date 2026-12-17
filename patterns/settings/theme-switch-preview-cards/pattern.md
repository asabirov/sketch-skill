# Theme switch with preview cards

Captured: 2026-11-21, from public pictures
Best for: a signed-in reader chooses how the product looks in a section of its own, and sees a small picture of each choice before choosing. The choice applies at once, with no Save button. For a product that has the look only as a short choice in its account menu, use the theme submenu of `navigation/account-menu`.
Platforms: all
Row opens: no rows. The page holds settings, and it holds no records.
Patterns: none
Related: `navigation/account-menu`, the menu whose Preferences row opens this page, with a theme submenu of its own. `settings/settings`, the settings window whose theme tab holds cards with words and no picture.

## States

The pictures show the Color mode group of the source with Match system chosen. The help text names the path to the group and the 3 choices. Each other state is drawn, and its line says so.

- `system`: the Preferences page, on its Appearance section. A Color mode heading is above 3 cards in one row: Light, Match system and Dark, in this order. Each card is a small picture of a message box in that look, with the name of the choice below the card. The Match system picture is light in its left half and dark in its right half. The chosen card has a ring. Below the group, a plain box stands for the other settings of the look. Opens on: the Preferences row of the account menu, then the Appearance section. The help text says that the reader opens the account menu at the foot of the side list, then Settings, then Appearance. The pictures show this state.
- `light`: the Light card has the ring, and the page has its light look. Opens on: one click on the Light card. The pictures show no such state.
- `dark`: the Dark card has the ring, and the page has its dark look. Opens on: one click on the Dark card. The pictures show no such state.

## Transitions

The capture is public pictures, so the agent read no transition from the source. Each value is the designer's choice.

- `system`, `light` or `dark` to another of these states. Trigger: one click on a card, or an arrow key in the group. Moves: the ring goes to the chosen card at once. 0 ms, none. estimated.
- A choice that changes the look of the page. Moves: the new look grows as a circle from the middle of the chosen card to the farthest corner of the window (clip-path). 400 ms, cubic-bezier(0.23, 1, 0.32, 1). estimated. The reader can choose again during the motion.
- A choice that keeps the look of the page, such as Match system on a light device after Light: no motion. Only the ring moves.
- With reduced motion, or in a browser without view transitions, the look changes at once.
- A state that opens from its address has no motion.

## Hard cases

- One click: each card is chosen with one click, also after the reader went through each choice and came back. The owner found that a card needed 2 clicks. The cause was a copy of the cards that kept an old choice, and the sketch now sets the cards of each state again.
- No Save button: the help text names no Save button, and the pictures show none. So the choice applies at once. The sketch saves nothing.
- Failed save: not seen. A product that saves the choice on the account keeps the new look on the device, and it tries the save again later.
- Match system and the device: when the device changes between light and dark, a page on Match system changes with it at once. A page on Light or Dark does not change.
- The picture in each theme: the Light card keeps the light look and the Dark card keeps the dark look, also when the page itself is dark. Do not let the pictures follow the theme of the page.
- Keyboard: Tab goes to the chosen card. The arrow keys move the choice, and the look changes with each move. The focus ring is outside the ring of the chosen card. Not seen in the source.
- Screen reader: the pictures are hidden from it. It reads "Color mode", then the name of each card and whether it is chosen.
- Narrow screen: at 390 px the 3 cards share the width, and the pictures get smaller. Below 360 px the cards are in one column. Each state fits at 320 px. The pictures show only a wide window.
- Long name: the name below a card wraps, and the cards keep the same width.
- Slow network: not seen. The choice needs no load.

## Notes

- A picture of each choice lets a reader who does not know the words "light" and "dark" choose by eye. Keep a real piece of the product in each picture, such as its message box.
- Keep these parts when the look changes: the 3 choices in the order Light, Match system, Dark, a picture that keeps its own look in each theme, the half-and-half picture for Match system, and no Save button.
- The source has a second group below Color mode, for the font of the text, with 3 cards of the same form. It is a different setting, so the sketch draws it as a plain box. A product can use the same card form for it.
- The source has a different look for its message box and a blue ring. The sketch has one ink, so the ring is thick ink. Each card is a square block, as the owner asked.
- The owner asked for a motion for the change of the look. The circle starts at the chosen card, so the motion shows which choice changed the page.
- The sketch keeps no brand, no colour and no picture of the source. All words are sample content.
- The pictures of the source are not committed.
- This record is a part, not a page. It sits inside a settings page, such as the Appearance section of `settings/settings`, which names it in a dashed box.
