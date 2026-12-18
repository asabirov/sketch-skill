# Team spend setup

Captured: 2026-12-01, recorded by an agent
Best for: a product where a business lets its people spend with company cards, and an admin sets up the first people: who spends, what each role can see, how much each card gets, and which rules apply.
Platforms: all
Row opens: no rows
Patterns: none
Related: `onboarding/setup-steps-card` is a card that lists setup tasks, and this box does the tasks inside itself. The template `onboarding/steps` is a general setup in steps. `settings/members-list` manages the people after the setup. `settings/rule-list` is the full page of the rules that the last step starts.

## States

- `add-team`: one framed box on the page of the feature. The head names 3 steps in one line, each with a number in a circle, and the circle of step 1 is filled. The body has 2 halves. The left half has a heading, 2 lines, an e-mail field and the admin as the first person, with a "You" badge and the role on the right. The right half is a quiet ground with 2 cards that compare the 2 roles: 2 lines with a check or a cross, and a link to a demo account. The foot says "Add at least one team member to continue." beside a Next button that is off. Opens on: the first visit to the feature.
- `member-added`: the list has a second person with a role select and a remove button. Next is on, and the reason is gone. A capture has a typed address in the field, but it shows no control that adds the person. The sketch draws this state. Opens on: an e-mail address, then the Add button or Enter.
- `fund-cards`: step 2 is current, and step 1 has a check. Each new person has a monthly limit field with the currency sign inside it, and the right half has the account that pays. The foot has Back on the left and Next on the right. The 2 captures of this step show step 1, so the sketch draws this state. Opens on: Next in step 1.
- `set-policies`: step 3 is current. 3 switches set the policies, and the right half says what a cardholder sees. The foot has Back and Finish. The capture of this step shows step 1, so the sketch draws this state. Opens on: Next in step 2.

## Transitions

- The capture read no transition in this setup. Each step shows at once.

## Hard cases

- No person added: Next is off, and the foot says why in words.
- Wrong e-mail address: the field gets a thick line, and one sentence below it says the form that it needs. The sentence has its room before it shows.
- The same address two times: the sketch refuses it and says that the person is in the list. The source does not show this case.
- Long e-mail address: it breaks inside the row, and the role select goes to a second line.
- Narrow screen: the role cards go below the form, the steps wrap, and the reason stands above the buttons of the foot.
- Many people: the list has room for 3 people. A longer list makes the box taller.

## Notes

- The role cards sit beside the field where the admin chooses people. The admin sees what a teammate cannot see before the invitation goes out.
- Each role is 2 short lines with a check or a cross, so the 2 roles compare line by line.
- The action that is off has its reason beside it. The admin does not guess what is missing.
- The setup is a box inside the page of the feature, not a full-window flow. The menu stays, and the admin can leave and come back.
- The steps in the head name the whole job: people, money, policies.
- Each control works, and no step moves the foot. The 3 steps share one area with the height of the tallest step. The error sentence, the list of people and the reason in the foot keep their room while they are empty.
- An earlier sketch of this pattern added a person with the submit event of a form. The frame that shows a sketch blocks that event, so the Add button did nothing. The button and the Enter key now call one function. The same sketch showed each step at its own height, so the foot moved between the steps.
- Drawn by the agent, with the reason: the Add button inside the field, because the source shows no control that adds a person and a sketch needs one that a person can see. The states `member-added`, `fund-cards` and `set-policies`, because the captures show only step 1. The check in the circle of a finished step. The words "(not allowed)" after the line with a cross, because the source shows the difference only with a red cross and a sketch has one ink. The names and the amounts are samples.
- Left out, because only the source has them: the name of the card product in the texts.
