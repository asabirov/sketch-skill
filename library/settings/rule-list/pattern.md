# Spend policies

Captured: 2026-12-01, recorded by an agent
Best for: a product where the people of a business spend company money, and an admin decides which rules each payment must follow, such as a receipt, a note or a category.
Row opens: in place. The capture did not click Enable, so this value is the designer's choice. The sketch opens the field of a rule in a small dialog over the list.
Related: `onboarding/starter-tiles` is the box of tiles above the title. `account/oauth-consent` is the page of the outside service that follows Connect. `settings/notification-settings` is a list of settings with one control in each row. `tasks/edit-dialog` is the small dialog that changes one value. `onboarding/team-setup-steps` starts these rules in its last step. `settings/settings` is a general settings page.

## States

- `policies`: a framed box stands above the title. It has the heading "Enable receipt matching" and 2 tiles side by side. Each tile has a glyph, a name and one sentence. Below it are the title, 2 tabs for card spend and reimbursements, and one row for each rule. A row has a glyph, the name of the rule in bold, one muted sentence when the rule needs it, and a soft Enable button on the right. Each rule is off. Opens on: the policies item of the feature menu.
- `rule-setup`: a small dialog with the name of the rule as its title, the one field of the rule, Cancel and Save. The source has Enable, but the capture did not click it, because the click can turn the rule on. The sketch draws this state. Opens on: Enable.
- `rule-enabled`: the row shows the word On after the name, the value of the rule in words below the name, and Edit in place of Enable. The source shows no rule that is on. The sketch draws this state. Opens on: Save.
- `mailbox-setup`: a small dialog with the title "Connect your mailbox", 2 sentences that say what the mail service asks for, Cancel and Connect. The source has the tile, but no capture shows a click on it, because the click can start a connection of the owner's mailbox. The sketch draws this state. Opens on: the first tile.
- `text-setup`: the same dialog with the name of the second tile as its title, 2 sentences, Cancel and Turn on. No capture shows a click on this tile. The sketch draws this state. Opens on: the second tile.
- `matching-on`: the first tile shows the word On in its top corner. The tile keeps its size and its text. A click on it opens the dialog with Turn off in place of Connect. The source shows no tile that is on. The sketch draws this state. Opens on: Connect or Turn on.

## Transitions

- The capture read no transition on this page. Each change shows at once.

## Hard cases

- No rule on: the page is the list of rules, each with Enable. It needs no empty state.
- Rule that changes other settings: its row says so in one muted sentence, such as "Overrides the controls of each single card". The sentence stays when the rule is on, after the value.
- Rule that is on: Edit opens the same dialog with the saved value, and a Turn off button on the left.
- Rule with a unit: the field has the unit inside it, before the value for money and after the value for days.
- Narrow screen: the 2 tiles stand one above the other, and each row keeps its button on the right.
- Tile that is on: it stays in the box with the word On, and its dialog has Turn off on the left. The 2 tiles work alone, so the two can be on.
- Connection to an outside service: Connect leaves the product for the consent page of the mail service. The sketch does not draw that page and turns the tile on at once.
- Long rule name: the name takes 2 lines, and the button stays on the centre line.

## Notes

- Each rule is one row with one button. The admin reads the whole policy as a short list.
- A rule that is off costs one line. The page does not show fields for rules that nobody uses.
- The muted sentence shows only where a rule has an effect that the name does not say.
- The 2 tabs keep the rules of 2 kinds of spend apart, with the same rows in each.
- The box of tiles offers 2 ways to start the job that the first rule needs. It stands above the title, so the admin sees it before the rules.
- Each row has the height of 2 lines, and Enable and Edit have one width. A rule that goes on moves no other part.
- The buttons are soft: a pale fill and no border. The page has no loud button, because no rule is more important than the others.
- An earlier sketch of this pattern opened a form below the row, which moved the rows below it. It had bordered buttons, no box of tiles, glyphs that the source does not use, and a rule in the second tab that no capture shows. These parts are corrected or removed.
- The owner asked what a click on a tile does. An earlier sketch showed only a short message. Each tile now opens a dialog and can go on and off.
- Drawn by the agent, with the reason: the states `rule-setup` and `rule-enabled`, and the field, the label and the value of each rule, because the capture could not click Enable in a read-only run. The states `mailbox-setup`, `text-setup` and `matching-on`, with the dialog of a tile, its sentences, its buttons and the word On, because no capture shows a click on a tile and a click can change the account. The 2 rules of the second tab, because the capture did not open that tab. They repeat the first 2 rules of the first tab.
- Left out, because only the source has them: the name of the mail service in the first tile, and the product name in the rule texts.
