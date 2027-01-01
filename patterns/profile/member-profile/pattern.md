# Member profile

Captured: 2026-12-31, from a picture and a recording of the owner
Best for: a product where each member has a page that the team reads. A person decides who the member is from the banner, the picture, the role and a short text, and then reads what the member did this week or opens the projects of the member.
Platforms: all
Row opens: no rows. The tab "Projects" changes the content below the tabs in place.
Patterns: none
Related: `profile/profile-card` is the small card of a member that opens this page. `settings/members-list` is the list of the members for the person who manages the account. `data/activity-timeline` is the list of changes to one record.

## States

The source shows the states `default` and `projects`. The agent drew each other state.

- `default`: one column, 950 px wide at most. A banner picture is at the top. A round picture of the member, 120 px wide, lies over the lower edge of the banner at the left. The buttons "Share" and the filled "Edit profile" are at the right, below the banner. Then come the name, one grey line with the handle and the role, a short text, and 3 facts with an icon each: the place, a link to the site of the member, and the date that the member joined. Then come 3 counts with a grey label below each number: "Followers", "Following" and "Shipped". 2 tabs are below a thin line: "Activity" and "Projects", each with a grey count after its name. The tab "Activity" is chosen. It has the grey heading "This week" and 3 rows. Each row has an icon, one line with the verb and the name of the thing in bold, an optional grey line, and the time at the right. Opens on: a press on the name or the picture of the member, such as in `profile/profile-card`.
- `projects`: the tab "Projects" is chosen. The projects are cards in 2 columns. Each card has a cover, the name of the project and one grey line. A private project has the badge "Private", and a public project has no badge. Opens on: a press on the tab "Projects".
- `private`: the page of another member, for a person who is not in the team. The button "Edit profile" is not there. The tab "Projects" has no count, and its content is "Projects are private" and "Mara shares projects with team members only. Ask to join the team to see them." The source does not show this state. Opens on: the tab "Projects" of a member who shares the projects with the team only.
- `empty`: a new member. Each count is 0, and the tabs have no count. The tab "Activity" says "No activity this week". The tab "Projects" says "No projects yet". The source does not show this state. Opens on: the page of a member with no activity.
- `loading`: the banner, the picture and the buttons show. Grey bars are in the place of the name, the role, the text and the facts. Each count is a dash, the tabs have no count, and 3 rows of grey bars are in the place of the activity. The source does not show this state. Opens on: the page, while the data loads.
- `error`: the top of the page shows whole. In the place of the activity are the bold line "Error: The activity did not load." and the button "Try again". The source does not show this state. Opens on: an activity request that fails.
- `slow-network`: the top of the page shows whole, and 3 rows of grey bars are in the place of the activity. Below them is "Still loading the activity." with the link "Try again". The source does not show this state. Opens on: an activity request that takes longer than usual.
- `long-text`: the name has 2 lines, the role goes to its own line below the handle, the text has 2 lines, and the link breaks in the middle of a word. The buttons keep their place. The source does not show this state. Opens on: long values, such as in a different language.
- `narrow`: the banner is 130 px high and the picture is 88 px wide. The buttons stay at the right of the picture. The project cards are in one column. In a wide window, the sketch draws this state in a frame with the width of a phone. The source does not show this state. Opens on: a screen that is narrower than 520 px.
- `focus`: the outline that the Tab key gives to a control, drawn on each control at one time: the 2 buttons, the link and the 2 tabs. The source does not show this state. Opens on: the Tab key.

## Transitions

Each value is estimated. The agent read the values from the recording, which has 10 frames each second.

- `default` to `projects`. Trigger: a press on the tab "Projects". Moves: the content below the tabs fades in (animation `mp_show`, opacity). 200 ms, ease-out. estimated. The line below the chosen tab moves at once.
- `projects` to `default`. Trigger: a press on the tab "Activity". Moves: the same fade. 200 ms, ease-out. estimated.
- Each other change shows at once. 0 ms, none. estimated.
- With reduced motion, the content of a tab shows at once.

## Hard cases

- Another person's page: "Edit profile" shows only on the page of the person who is signed in. "Share" stays.
- Private projects: the tab stays, and its content says who sees the projects and how to get access. The tab does not go.
- A new member: each count shows 0, and each tab says that it has nothing.
- Slow or failed activity: the top of the page shows as soon as it loads. Only the place of the activity shows the bars, the message for a long wait, or the error with "Try again".
- A long name or role: the name goes to more lines, and the role goes to a new line below the handle. The buttons do not move.
- A long link: the address breaks inside its line and does not push the page sideways.
- Narrow screen: one column, a lower banner and a smaller picture. The 3 counts stay in one row.
- Keyboard: the 2 buttons, the link and the tabs take the Tab key. The arrow keys move between the tabs.
- A screen reader gets the banner as a picture with a name, the counts as a list of terms, and the content of each tab as a tab panel with the name of its tab.

## Notes

- The page answers 2 questions in order: who this member is, and what the member did.
- The banner and the picture are the only pictures. They give the page a face before a person reads.
- The handle and the role are 2 facts in one grey line, with space between them and no mark.
- The count of a tab is plain grey text after its name. A tab with nothing has no count.
- An activity row names the verb and the thing, not the member, because the whole page is the page of that member.
- Only the exception has a badge: a private project. A public project has none.
- Sample words replace the names that only the source has: "Mara Lind" for the name of the member, "[Company]" for the name of the company, and an example address for the site.
- "Share", "Edit profile" and the link show a toast in the sketch. The sketch does not draw the share options, the editor or the site.
- Local components: the banner is `sketch-placeholder`. The picture of the member is a local circle with 2 letters. The tabs are `sketch-tabs`, and the count is `sketch-counter`. The badge of a project is `sketch-badge soft`. The loading bars are `sketch-skeleton`. The icons for share, place, approve and ship are local glyphs.
- Parts of the source that the sketch leaves out: the colour of the picture, the colours of the icons and the grey ground of the demo page.
