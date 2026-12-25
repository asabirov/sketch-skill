# Update available card

Captured: 2026-12-25, from a picture of the owner
Best for: a desktop app that updates itself, where the app tells a person that a new version is ready. The person starts the update, follows it, and restarts the app at a moment that suits them.
Platforms: desktop app
Row opens: no rows
Layer: part
Patterns: none
Related: `notifications/whats-new-card` is the other card of this family. This card comes before an update, and `notifications/whats-new-card` comes after it and shows what is new. The 2 cards have the same close button half outside a top corner, and each one lies over a lower corner of the app. `notifications/updates-panel` is the list of all the news that a person opens, and this card comes without a request.

## States

The picture of the owner shows the state `available`, in one frame. The agent drew each other state. The words of the drawn states come from the texts of the app, with "<App>" for the name of the product.

- `available`: the card lies over the lower right corner of the app, and the page below it stays in use. From the top, the card has a round close button half outside its top right corner, the bold title "Update Available", the grey line "<App> v1.4.322 is ready.", the smaller grey note "Your terminal sessions won't be interrupted during the update.", the underlined grey link "Release notes" and the filled button "Update" from the left edge to the right edge. The status bar of the app is below the card, at the bottom edge of the window. Opens on: the app found a newer version, and the app is in view.
- `close-hover`: the close button has a darker fill. The source does not show this state. Opens on: the pointer on the close button.
- `close-focus`: an outline goes around the close button. The source does not show this state. Opens on: the Tab key.
- `update-hover`: the fill of "Update" is lighter. The source does not show this state. Opens on: the pointer on "Update".
- `update-focus`: an outline goes around "Update". The source does not show this state. Opens on: the Tab key.
- `release-notes-hover`: "Release notes" and the line below it are as dark as the title. The source does not show this state. Opens on: the pointer on "Release notes".
- `release-notes-focus`: an outline goes around "Release notes". The source does not show this state. Opens on: the Tab key.
- `release-notes-open`: the notes of the new version show below the link, in the card. They have the bold line "New in v1.4.322" and 3 short lines, with a thin line at their left edge. The card grows up, and "Update" keeps its place. The focus stays on the link, and the same link closes the notes. The source does not show this state. Opens on: "Release notes" in `available`.
- `downloading`: the title is "Downloading Update", and the grey line is "<App> v1.4.322 is downloading." A progress bar shows the part that is downloaded, with the percent at its right end. The card has no button, and the close button stays. A screen reader gets "Downloading... 42%" as the value of the bar. The source does not show this state. Opens on: "Update" in `available`, and "Retry" in `offline`.
- `ready-to-restart`: the title is "Ready to Restart", and the grey line is "<App> v1.4.322 is downloaded. Restart when you're ready." The bottom row has the button "Later" with a light fill and the filled button "Restart now". The 2 buttons share the row. "Later" puts the card away, the same as the close button. The source does not show this state. Opens on: the end of the download, and "Later" in `restart-countdown` or `restart-waiting`.
- `restart-countdown`: the title counts down, from "Restarting in 5 s". The grey line is "<App> will save your sessions and restart after the countdown. Active agents may delay the restart." The one button is "Later" with a light fill, and it stops the restart. The focus is on "Later". The source does not show this state. Opens on: "Restart now" in `ready-to-restart`.
- `restart-waiting`: the countdown ended, and an agent is still active. The title is "Waiting for Active Agents", and the grey line is "<App> is waiting for active agents before restarting." "Later" stays and stops the restart. The source does not show this state. The agent added it, because the countdown and the wait are 2 moments with different words. Opens on: the end of the countdown while an agent is active.
- `updating`: the title is "Installing Update", and the grey line is "<App> restarts when v1.4.322 is installed." A busy bar with no value moves, and the small line below it names the step: "Preparing your update", then "Checking running <App> instances before restarting.", then "Installing...". The card has no button, and the close button stays. Then the app restarts. The source does not show this state. Opens on: the end of the wait, "Retry" in `failed` or `blocked`, and "Restart to update" in `required`.
- `failed`: the title is "Update Failed", and the grey line is "<App> stays open. No need to download again." One bold line, "Error: automatic installation failed. Retry, or install this update manually.", is directly above the 2 buttons. The buttons are "Download manually" with a light fill and an arrow out of the app, and the filled button "Retry". The source does not show this state. Opens on: an installation that fails. In the sketch, this state opens only from its address.
- `offline`: the card of `available` without the note and the link. One bold line, "Error: couldn't reach the update server. Try again in a few minutes.", is directly above the filled button "Retry". The source does not show this state. Opens on: "Update" or a download that loses the connection to the update server. In the sketch, this state opens only from its address, and "Retry" starts the download.
- `blocked`: the title is "Update Blocked", and the grey line is "Another <App> instance is still using this app." The small bold label "Instances using <App>" is above a list of 2 rows: "Other <App> window" and "Background server". The link "Show details" adds the process number of each row, such as "PID 4812", and this text: "Close any other <App> windows and stop the server from the terminal or service that started it. Connected devices will disconnect. Then retry." The link then reads "Hide details". The filled button "Retry" is at the bottom. The source does not show this state. Opens on: a restart while a different window or a server of the app still uses the app. In the sketch, this state opens only from its address.
- `required`: the app cannot continue with the old version. The card has no close button, and Escape does nothing. The title is "Update Required", and the grey line is "<App> v1.4.322 is required." The note and the link "Release notes" stay, and the filled button is "Restart to update". The source does not show this state. Opens on: a version that the app requires. In the sketch, this state opens only from its address.
- `dismissed`: the card is gone, and the app is the same as before. The version number at the right end of the status bar is a button now, with a small dot at its top right. This button opens the card again, in the state that the card had. A screen reader gets "Update available. Open the update card" after the version number. The focus is on this button. This is the only quiet form of the card. The source does not show this state. Opens on: the close button, "Later" in `ready-to-restart`, or Escape while the focus is in the card.
- `long-text`: the title has 3 lines, the grey line has 3 lines, and the note has 7 lines. The card grows up. When the card is as tall as the window allows, the text scrolls above the button, and "Update" stays in view. A thin line above the button shows that more text is below. A long version number breaks at the edge of the card. The source does not show this state. Opens on: longer words, such as in a different language, or a long version number.
- `narrow`: the card is a sheet at the bottom edge of a narrow window, as wide as the window and directly above the status bar. The close button is inside the top right corner, and the title ends before it. The sheet has no shade behind it, no handle and no drag, and the page above it stays in use. The sheet covers the tab bar of the app. In a wide window, the sketch draws this state in a frame with the width of a phone. The source does not show this state. Opens on: a window that is narrower than 600 px.

## Transitions

The source is one picture, so the agent read no transition from it. The move of the progress bar is measured from the style rules of the source app. Each other value is a default of the kit or the designer's choice.

- The app to `available`. Trigger: the app found a newer version. Moves: the card fades in and comes up 8 px (opacity, transform). 300 ms after 600 ms, cubic-bezier(0, 0, 0.2, 1). estimated. The wait lets the app come into view first.
- `available` to `release-notes-open`. Trigger: a click on "Release notes". Moves: the notes fade in (opacity). 120 ms, cubic-bezier(0.23, 1, 0.32, 1). estimated. The card grows up at once. 0 ms, none. estimated. In `required`, `long-text` and `narrow`, the notes open in place with the same motion. In `blocked`, the details open with the same motion. `transitions.json` holds this motion one time, with the label `release-notes-open`.
- `release-notes-open` to `available`. Trigger: a click on "Release notes". Moves: the notes go at once. 0 ms, none. estimated.
- `available` to `downloading`. Trigger: a click on "Update". Moves: the words of the card change at once. 0 ms, none. estimated.
- In `downloading`, the progress bar. Trigger: each new value of the download. Moves: the fill of the bar grows to the new value (width). 300 ms, ease-out. measured. The percent changes at once.
- `downloading` to `ready-to-restart`. Trigger: the end of the download. Moves: the words and the buttons change at once. 0 ms, none. estimated. If the focus was in the card, it goes to "Restart now".
- `ready-to-restart` to `restart-countdown`. Trigger: a click on "Restart now". Moves: the words and the buttons change at once. 0 ms, none. estimated. The number in the title changes one time each second.
- `restart-countdown` to `restart-waiting`, and `restart-waiting` to `updating`. Trigger: the end of the countdown, then the end of the last active agent. Moves: the words change at once. 0 ms, none. estimated.
- In `updating`, the busy bar. Trigger: the card is in this state. Moves: a short fill goes from the left end to the right end of the bar and starts again (translate). One round takes 1200 ms, linear, without end. estimated.
- `restart-countdown` and `restart-waiting` to `ready-to-restart`. Trigger: a click on "Later". Moves: the words and the buttons change at once. 0 ms, none. estimated. The focus goes to "Restart now".
- `failed` and `blocked` to `updating`, `offline` to `downloading`, and `required` to `updating`. Trigger: a click on the filled button. Moves: the words change at once. 0 ms, none. estimated.
- Each state with a close button to `dismissed`. Trigger: the close button, "Later" in `ready-to-restart`, or Escape. Moves: the card fades and goes down 24 px (opacity, translate). 120 ms, cubic-bezier(0.23, 1, 0.32, 1). estimated. Then the dot shows in the status bar at once.
- `dismissed` to the state that the card had. Trigger: a click on the version number of the status bar. Moves: the card comes in with the motion of the first line, and with no wait. 300 ms, cubic-bezier(0, 0, 0.2, 1). estimated. `transitions.json` holds this motion with the label `available`.
- `available` to each hover state and each focus state. Moves: the fill, the line and the outline show at once. 0 ms, none. estimated.
- With reduced motion, the card comes and goes at once, the progress bar jumps to its value, and the busy bar is a still wash.
- A state that opens from its address has no motion on the card, and its values are still. The busy bar of `updating` moves.
- In the sketch, a run moves the update on by time after a click. The download takes 6 steps of 600 ms, the countdown takes 5 s, the wait takes 3 s, and each step of the installation takes 1200 ms. These times are samples, and they are not transition values.
- In the sketch, no motion joins the state in the frame of a phone and a state in the wide window, because their cards are in different places.

## Hard cases

- The card covers a corner of the page and takes no room in it. The page scrolls below the card, and each control of the page stays in reach after the close button.
- The card does not take the focus when it comes. It is a dialog that does not block the page, and its title and its grey line give it a name.
- A person closes the card during the download. The download continues, and the dot stays in the status bar. The version number opens the card in the state that the update has at that moment. In the sketch, the run stops when the card goes away.
- An agent is active at the end of the countdown. The app does not restart, and the card says that it waits. "Later" stays, so the person can stop the restart.
- A step changes by time while the focus is in the card. The focus goes to the main button of the next card, so the keyboard keeps its place. If the focus is in the page, it stays there.
- The installation fails. The app stays open and keeps the download, so "Retry" does not download again. "Download manually" is the way out when the retry fails again.
- The update server does not answer. The card keeps the offer and says to try again in a few minutes. It does not show a progress bar.
- A different window or a background server of the app blocks the restart. The card names each one, and the details say how to stop them. The process numbers show only with the details.
- A required update has no close button, no "Later" and no dot in the status bar. Escape does nothing in this card.
- The words are long, or the version number is long. The text scrolls in the card, and the button stays in view. A thin line above the button shows that more text is below, and it goes at the end of the text. The card and its close button stay below the top bar of the app.
- The window is narrow. The card is a sheet above the status bar, and the title ends before the close button.
- The window is short and wide, such as 844 by 390 px. The card keeps its corner below the top bar, and its text scrolls.
- Each error line starts with the word "Error:", so the bold weight is not the only sign.
- The percent of the download and the step of the installation are text, so the bar is not the only sign.

## Notes

- The dark button of the source is the filled button of the kit. The greys of the source are the muted ink of the kit. The soft shadow of the source is the marker outline of the kit. The card has one ink, no colour and no shadow.
- The source has no sound, and this record has no sound.
- The owner chose one quiet form: the state `dismissed`. The record has no banner.
- Drawn by the agent, with the reason: the release notes open in the card, because the picture does not show where the link goes. In the card, the person keeps the place.
- Drawn by the agent, with the reason: the titles "Ready to Restart", "Restarting in 5 s", "Waiting for Active Agents", "Installing Update", "Update Failed", "Update Blocked" and "Update Required". The texts of the app give the sentences of these states and no title for them. The line "<App> restarts when v1.4.322 is installed." is also from the agent.
- Drawn by the agent, with the reason: the app behind the card, its status bar with "2 sessions" and "v1.4.321", and the words of the release notes. The picture shows only the card, so these parts are samples.
- Drawn by the agent, with the reason: the dot of the state `dismissed` is on the version number of the status bar. A dot alone has no name and is a small target, and the version number is the fact that the update changes.
- Drawn by the agent, with the reason: the sample numbers 42%, "PID 4812" and "PID 5120", and the frame of a phone for the state `narrow`.
- Left out, because only the source has them: the list of builds to choose from, the copy of an install command, the compatibility mode for a blocked download, and the limits of the release server.
