# Flow chart

Captured: 2026-11-25, recorded by an agent
Best for: a report that shows where the money of a period came from and where it went, in one picture.
Platforms: all
Row opens: no rows.
Patterns: none
Related: `analytics/time-chart` shows the same money by period. `analytics/breakdown-table` lists the same sources and uses with their shares.

## Scenarios

- See the largest sources of the money in, and the largest uses, at one look.
- See how much of the money in the business kept.
- Check the amount and the share of one source or one use.
- Read a long list of sources without overlapping labels.

## States

- `flow`: the sources of the money in stand on the left, each with its name and amount. One bar for all the money in stands at the middle. The uses stand on the right, and the last one is the money that the business kept. A band joins each source and each use to the middle, and the width of a band is its amount. Opens on: the address of the page, or Flow in a chart switch.
- `band-picked`: one band is darker, the other bands fade, and a dark tooltip gives its name, its amount and its share of the money in. Opens on: the pointer or the keyboard focus on a band.
- `node-picked`: the same as `band-picked`, from the label of a source or a use. Opens on: the pointer on a label.
- `many-items`: the items too small for their own label go into one Other node on their side. Opens on: a range with many small sources or uses.
- `loading`: a pulsing block. Opens on: a new range or the first load.
- `empty`: one line of text and a way to the last 12 months, which shows `loading` and then the flow. The source shows no empty flow. Opens on: a range without money in or out.

## Transitions

- Any view to `flow`. Trigger: the chart shows. Moves: the chart fades in (opacity). 300 ms, ease-out. Measured for the change of view in the source. The source also fades in its labels and nodes in 180 ms, ease-out.
- `flow` to `band-picked`. Trigger: the pointer or the focus on a band. Moves: the other bands fade (opacity). 150 ms, ease-out. The source shows no hover on a band. estimated.
- `loading` to `flow`. Trigger: the data arrives. Moves: the block pulses (opacity) until then. 1000 ms, ease. measured.

## Hard cases

- Many small items: an item smaller than one line of label goes into Other. One small item alone stays itself.
- A use larger than all the money in, such as a loan payment from savings: the middle bar is the money in, so show the extra as its own source, such as "From savings".
- Negative kept amount: the business spent more than came in. The Kept node goes, and a "From savings" source takes its place on the left.
- Narrow screen: at 390 px each label takes 2 lines, the chart is taller, and the Other node takes the items that are smaller than 2 lines.
- Touch screen: a tap on a band or a label shows its tooltip. On a narrow screen, the tooltip shows below the chart, so it covers no label.
- Keyboard: each band takes the focus, and its label says its name, amount and share.

## Variations

### `figure-buttons` — Boxes in 3 columns with figure buttons below
File: sketch-figure-buttons.html

Scenario: a person who manages a fund looks at how the money of the quarter went through the holdings to its destinations, and reads the 2 key figures of the quarter.

Captured: 2026-12-31

#### States

- `figure-buttons`: a card with no frame, with the title "Where the fund flows" and no period text. The chart has 3 columns of boxes. The first column is one box, Inflow. The second column has 3 holdings, and the third column has 3 destinations. All boxes have the same fill. Each box holds its name and its amount. A pale band joins 2 boxes, and the width of a band is its amount. Below the chart, 2 figures stand in one row: "Open positions" at the left and "Income and reserve" at the right. Each figure is a button with a small label above a large number, covers at least 2 boxes, and its amount equals the sum of the boxes it covers: $124,000 and $87,000. The text of the first figure starts on the left edge of the title and the boxes, and the text of the last figure ends on their right edge. The press area of a figure is 8 px wider than its text on each side. Opens on: the address of the page.
- `figure-buttons-tooltip`: the band from Inflow to Equities is darker, and the other bands fade. A dark hint in a row above the chart says "Inflow → Equities" and "$78,000", so it covers no box. After a click or a tap, the band has a stronger fill in its own curved shape and no outline. A tap on a box lists the flows of that box in the hint row, and a second tap on the box clears the list. Opens on: the pointer, a click or the keyboard focus on a band, or a tap on a box.
- `figure-buttons-pressed`: the "Open positions" figure has a pale ground and is pressed. The 2 bands it counts have a stronger fill, and the other 7 bands are pale. The amount of the figure is $124,000. A second press clears the press and shows each band again. Opens on: a press on a figure.
- `figure-buttons-empty`: a pale block in the place of the chart holds the centred message "No flows yet". The figure row is absent. Opens on: a period in which no money moved.
- `figure-buttons-error`: the pale block says only "Could not load", above a soft Try again button. The figure row is absent. Opens on: a failed load.
- `figure-buttons-loading`: the 2 figures show a dash and take no press. A pulsing block in the place of the chart holds its shape with skeleton boxes and the status "Loading flows". The 3 skeleton columns sit at the places and widths of the 3 box columns. Opens on: the first load or a new period.
- `figure-buttons-narrow`: the card in a column of 390 px. The chart is 300 px high, and the boxes are 72 px wide. The 2 figure labels and the 2 numbers stay on one line. In a window of 390 px, the column keeps 12 px at each side, so the press area and the focus outline of a figure stay whole. Opens on: a narrow column.
- `figure-buttons-focus`: the keyboard focus is on the chart. Its band from Inflow to Equities is darker and has a 3 px ink focus ring in the shape of the band, and its hint shows in the row above the chart. No figure button shows an outline. Opens on: the Tab key.
- `figure-buttons-many-items`: the third column has 3 destinations and a pale box, Other, with its amount "$11,000" and "4 items". The figures show $124,000 and $81,000. A button below the chart, "Expand Other", gives each small destination its own box, Fees, Tax, Travel and Gifts. The same button then says "Group small". The chart gets higher and the table lists each small destination. Opens on: a period with more destinations than fit.
- `figure-buttons-long-values`: long box names such as "Inflow from investors", "Global equities" and "Reserve account", and large amounts such as "$1,148,000". The names wrap inside their boxes, the figures show $960,000 and $676,000, and the card does not scroll sideways at 390, 820 or 1280 px. Opens on: a period with long names and large amounts.

#### Transitions

Each duration is estimated.

- `figure-buttons` to `figure-buttons-tooltip`. Trigger: the pointer or the keyboard focus on a band, or a tap on a box. Moves: the band gets darker, and the other bands and their lines fade (fill opacity, stroke opacity). 150 ms, ease. estimated. The hint shows at once.
- A click or a tap on a band. Moves: the fill of the band gets stronger (fill opacity). 150 ms, ease. estimated. The band keeps its highlight and its hint when the pointer leaves, until the focus moves.
- `figure-buttons-tooltip` to `figure-buttons`. Trigger: the pointer leaves a band that has no focus, the focus leaves the chart, Escape, or a second tap on a box. Moves: the bands and their lines go back (fill opacity, stroke opacity). 150 ms, ease. estimated. The hint hides at once.
- `figure-buttons` to `figure-buttons-pressed`, and back. Trigger: a press on a figure, or Enter or Space on it. Moves: the counted bands keep a stronger fill and the other bands fade (fill opacity), over 150 ms, ease. estimated. The figure gets its pale ground at once, and a second press clears it.
- `figure-buttons-error` to `figure-buttons-loading`. Trigger: Try again. Moves: a block of grey skeleton boxes pulses (opacity) over 1000 ms, ease-in-out. The sketch holds the load for 1200 ms, then shows the chart and puts the focus on the first figure. estimated.
- `figure-buttons-loading` to `figure-buttons`. Trigger: the load ends. Moves: the chart shows at once. estimated.
- With reduced motion, a band changes at once and the loading block does not pulse.

#### Hard Cases

- Bands that cross: a thinner band draws above a wider band, so the pointer can reach each band. A band that is too thin for a finger is reached by a tap on its box, which lists its flows in the hint row.
- Keyboard: the chart is one Tab stop. The arrow keys move from band to band in the order of the data, and Home and End go to the first band and the last band. After a click on a band, the arrow keys go on from that band. The label of a band says its 2 boxes and its amount.
- Touch screen: a tap on a band shows its hint. A tap on a box lists all its flows in the hint row, and a second tap on the box or a tap outside hides the list. The boxes are at least 44 by 44 px.
- Hint near an edge: the hint stays inside the width of the chart. It stands in the fixed row above the boxes, so it covers no box.
- A small destination: a box is never lower than its 2 lines of text. The scale of the bands comes from the boxes that are higher than that.
- Many destinations: the destinations that are too small for a box of their own go into Other. The button below the chart shows them, and the chart gets higher.
- Narrow screen: the 2 figure labels stay on one line at 390 px, and the numbers stay on one line at the bottom of the row. At 320 px a long label can wrap.
- Long values: box names wrap inside their boxes, and the figures use thousands separators.
- No data and failed load: the figure row is absent, because a figure of an empty period misleads. While loading, the 2 figures stay in place with a dash, so the card keeps its height.

#### Notes

- Use this variation when the amount goes through one level of groups before its destinations. Use the base states for money in and money out around one bar.
- A box holds its own name and amount, so the chart needs no key and no axis.
- All boxes have the same fill, so no column looks selected.
- A figure is a button because a press on it does something. The press counts the bands of that figure, and the amount of each figure equals the sum of the boxes it covers. Each figure covers at least 2 boxes. In a product, the press can filter the chart or open the detail of the figure.
- The labels are in sentence case and name the group of boxes that each figure covers.
- The names, and the amounts are sample content.

## Notes

- The middle bar makes the picture easy to read: everything on the left adds up to it, and everything on the right comes out of it.
- Keep the kept amount as the last use, so the picture also answers "how much did the business keep".
- The source groups the uses by recipient, with a second level for expenses and transfers. The sketch shows one level, because a sketch is about the layout.
- Left out, because only the source has them: the names of the source's customers and suppliers, and the colours of the bands.
