# Profile page

Best for: a person edits their own profile page: the header image, the photo, and the profile fields with Save. The prototype shows the whole page, from the first look at the profile to a saved change and a failed save.
Sides: 1. The member side has 18 states.
Related: `profile/avatar-upload`, the pattern of the photo. `data/file-field`, the pattern of the file checks and the progress. `profile/member-profile`, the page of a member that other people see.

A prototype is a whole run of one task, with one sketch for each side. Each state is one picture or one step between pictures. Use a prototype to review the order of the steps and what each side sees at each step. Use a pattern to draw one part of a page, and a template to draw one whole page.

This prototype is drawn from the patterns of the file upload, not recorded from one app. The owner asked for it in the review of the file upload patterns, to see the patterns work together on one page.

## Sides

| Side | Sketch | Record | States |
| --- | --- | --- | ---: |
| The member edits their own profile | `member.html` | `member.md` | 18 |

The sketch is one page. It opens on its first state, and the address `#state-id` shows any other state. The record of the side holds its decisions, the motion of each state, the controls that work, the layout at each width and the checks.

## Member side states

1. `profile`
2. `no-images`
3. `cover-drag-over`
4. `cover-reject`
5. `cover-reposition`
6. `cover-uploading`
7. `cover-upload-failed`
8. `cover-edit`
9. `cover-removed`
10. `photo-drag-over`
11. `photo-crop`
12. `photo-uploading`
13. `photo-removed`
14. `edited`
15. `field-errors`
16. `saving`
17. `saved`
18. `save-error`
