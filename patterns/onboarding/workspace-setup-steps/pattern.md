# Workspace setup steps

Captured: 2026-12-05, recorded by an agent
Best for: the setup steps a new team does before the app, where a person tells who they are, invites the people they work with, connects one or more tools, says what they use the product for, and sees an optional plan offer.
Platforms: all
Row opens: in place. A row of the plan offer opens its body under the row.
Patterns: none
Related: `account/live-preview-signup` collects the sign-up details that feed these steps, and `account/email-code-signup` signs in and creates the workspace that these steps open. The template `onboarding/steps` is the same wizard for a general setup. `onboarding/setup-steps-card` lists steps that wait for a provider over days or weeks. `onboarding/first-steps-checklist` continues the setup inside the app.

## States

- `profile`: the first step. It asks for a name, a job title and a photo, with Skip and Continue. Opens on: the workspace, directly after the sign-up.
- `invite`: the second step. It asks for the email addresses of the people the person works with, and offers a copy of the invite link. Skip goes straight to the next step, with no confirmation. Opens on: Skip or Continue of `profile`.
- `connect`: the third step. It asks the person to connect the tools the team already uses, with three lines of what a connection gives, Skip and Authenticate. The two source connect steps, a code host and a team chat, become this one step. Opens on: Skip or Send invitations of `invite`.
- `purpose`: the fourth step. It asks what the person uses the product for, with three choices: work with a team, school or a course, or something else. Next is off until a choice is made. Opens on: Skip or Authenticate of `connect`.
- `plan-offer`: the optional fifth step. It offers a paid plan, with one accordion row for each benefit, and a picture of a fixed size in each row. "Not now" and "Start the free trial" both end the setup. Opens on: Next of `purpose`.
- `complete`: the end screen. It says that the workspace is ready, and one button opens it. Opens on: "Not now" or "Start the free trial" of `plan-offer`.

## Transitions

- The name and job fields: border-color and box-shadow 80 ms ease-out on focus.
- Buttons: background-color and color 150 ms ease on hover.
- A step change: the old step content leaves in 200 ms cubic-bezier(0.4, 0, 1, 1), then the new step content enters in 750 ms with the spring, staggered 0, 80, 160 and 240 ms.
- The purpose choice and the Next button: the choice fills and the button enables at once.
- The plan offer: the page fades in 500 ms linear, the header follows in 700 ms with the spring, and the rows follow in 160 ms ease-out, staggered 0, 50 and 100 ms. A row opens its body in 300 ms linear.
- The complete screen: fades in 500 ms linear.

## Hard cases

- Narrow screen: each step is one centred column, and the choices list one below the other.
- A person who skips the invite: there is no confirmation dialog. The Skip button goes straight to the next step, and the sidebar can invite later.
- A person who connects no tool: the Skip button goes to the purpose step, and the settings can connect later.
- A person who needs no plan: "Not now" ends the setup. The plan offer is optional, and the free plan stays.
- A plan benefit not decided: each row has a picture of a fixed size, so the rows do not change height when one opens.
- Keyboard and screen reader: each step names itself "Step N of 5". The heading takes the focus when a step changes. Escape closes no dialog, because the steps are pages and not dialogs.
- Reduced motion: the movement stops. The state changes stay.

## Notes

- The five steps are one paged wizard. Each step has the same width and the same dots, so the person always knows where they are.
- The Skip button on the invite step has no confirmation, because the invite can wait until later and a dialog would slow the one task the person must finish.
- The connect step merges the two source connect steps, a code host and a team chat, into one step, because a product connects one tool at a time.
- The plan offer is a step and not a separate pattern, because it can be skipped. Its text and its rows are samples.
- Local components: none. The step dots and the plan rows are local layout. The spring is a local variable.
