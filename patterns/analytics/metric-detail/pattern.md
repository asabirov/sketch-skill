# Metric detail

Captured: 2026-12-01, recorded by an agent
Best for: studying one metric over time, grouped by a dimension such as region or plan.
Platforms: all
Row opens: no rows.
Patterns: analytics/time-chart; analytics/chart-data-table; analytics/add-filter-chips; analytics/compare-period; data/date-range-picker; data/empty-state
Related: `analytics/chart-data-table` draws the same chart and table link, with a row for each group. `analytics/add-filter-chips` draws the filter chips. `analytics/compare-period` sets the comparison period. `data/date-range-picker` picks the range. `data/empty-state` draws the empty and error blocks.

## States

- `metric`: the page of one metric. The head has the value "Plan value €32.00", an info button, and the chips: the range "1–12 Dec 2026", the interval "Daily", "Compare Previous period", "+ Group by", "+ Filter", and an Export button at the right end. Below the head, the chart shows the metric by day, and the table has one column for each day. Each line and each row names the current period with a solid line and the previous period with a dashed line. Opens on: the address of the page.
- `loading`: the chips stay, and grey blocks stand in the place of the chart and the table rows. Opens on: the first load, a new range or Retry.
- `empty`: the chips stay. One block has the line "No plan value in this range" and a Show button that opens a range with values. Opens on: a range with no value.
- `error`: the chips stay. One block has the line "The plan value did not load" and a Retry button. Opens on: a load that fails.
- `export-menu`: a menu below the Export button with CSV and XLSX rows and a Cancel row. Opens on: a click on Export.
- `export-ready`: the page with a toast "Export prepared (sample)". Opens on: a click on CSV or XLSX.
- `info`: a small popover with "Plan value is the monthly value of active plans." Opens on: a click on the info button.
- `grouped`: the chart and the table group the metric by region. The Group by chip shows "Region: 4" with a cross, and an applied filter chip stays. The Compare chip shows no period, and the chart and table show no previous rows. Opens on: a pick of Region in the Group by menu.
- `grouped-plan`: the chart and the table group the metric by plan. The Group by chip shows "Plan: 3" with a cross, and an applied filter chip stays. Opens on: a pick of Plan in the Group by menu.
- `group-menu`: a menu below the Group by chip with the dimensions Region and Plan. Opens on: a click on Group by.
- `filter-added`: a filter chip "Team: Cedar" sits in the head, and a chosen Group by chip stays. The chart and table show only the matching rows. Opens on: a finished filter choice.
- `period-menu`: a menu below the Compare chip with Previous period, Previous year and Custom range. Opens on: a click on Compare.
- `compare-off`: the Compare chip shows no period. The chart and the table show no previous lines or rows. Opens on: a click that removes the comparison.
- `range-menu`: a menu below the range chip with the range "1–12 Dec 2026" and a Cancel row. Opens on: a click on the range chip.
- `interval-menu`: a menu below the interval chip with Daily and Weekly and a Cancel row. Opens on: a click on the interval chip.
- `daily-picked`: the page with the Daily interval and a toast "Daily interval selected (sample)". Opens on: a pick of Daily.
- `weekly-picked`: the page with the Weekly interval and a toast "Weekly interval selected (sample)". Opens on: a pick of Weekly.
- `filter-menu`: a menu below the Filter chip with the filter dimensions. Opens on: a click on Filter.
- `filter-choice`: a list of the values of one filter dimension. Opens on: a pick of a dimension in the Filter menu.
- `filter-number`: a field for a number filter, with the value and an Apply button. Opens on: a pick of a number filter.
- `previous-year`: the Compare chip shows "Previous year", and the chart and table show the previous-year rows. Opens on: a pick of Previous year.
- `custom-range`: a small form with a start field, an end field, and Apply range and Cancel buttons. Opens on: a pick of Custom range.
- `custom-on`: the range chip shows the custom range, and the chart and table show its periods. Opens on: a finished custom range.

## Transitions

- All changes are immediate. Duration: 0 ms, estimated. Easing: none, estimated.
- `transitions.json` lists the state changes. Each one has 0 ms, because no transition animates.
- The menus, the popover and the toast show and go at once.
- In `loading`, the grey blocks stay still.

## Hard Cases

- A grouping and a comparison do not show together. While a grouping is on, the Compare chip shows no period, and the chart and table show no previous rows.
- Loading, empty and error reuse the states of `analytics/chart-data-table` and `data/empty-state`, and each has a way back.
- Export, info, grouping, filters and comparison are optional. A product can turn any of them off.

## Notes

- The value sits in the head, with one chip for each choice that changes what the whole page shows.
- A chip names its current value, and a click opens its menu. A cross on the Group by chip removes the grouping.
- Each choice keeps its value when another choice changes. The range, the interval and the compare period stay. A chosen grouping stays when a filter is added or edited, and an applied filter stays when a grouping is picked. While a grouping is on, the Compare chip shows no period; the chosen compare period comes back when the grouping is removed.
- The chart and the table share one set of columns, so each period is above its column.
- Sample actions show a toast and do not write outside the sketch.
- Local components: none.
