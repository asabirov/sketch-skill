import os
import pathlib
import unittest

try:
    from playwright.sync_api import Error as PlaywrightError
    from playwright.sync_api import expect, sync_playwright
except ImportError:
    sync_playwright = None

ROOT = pathlib.Path(__file__).parents[1]
SKETCH = (ROOT / "patterns" / "analytics" / "chart-data-table" / "sketch.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"
SIZES = {390: 844, 820: 1180, 1280: 800}


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class ChartDataTableBrowserTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sync_playwright is None:
            skip_or_fail("the playwright package is not installed. Run: python3 -m pip install playwright")
        cls.playwright = sync_playwright().start()
        try:
            cls.browser = cls.playwright.chromium.launch()
        except PlaywrightError as error:
            cls.playwright.stop()
            skip_or_fail(f"the Playwright Chromium does not start. Run: python3 -m playwright install chromium ({error.message.splitlines()[0]})")

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.playwright.stop()

    def open(self, state, width, has_touch=False):
        context = self.browser.new_context(viewport={"width": width, "height": SIZES[width]}, has_touch=has_touch)
        self.addCleanup(context.close)
        page = context.new_page()
        page.goto(f"{SKETCH}#{state}")
        section = page.locator(f'section[data-state="{state}"]')
        expect(section).to_be_visible()
        return section

    def rows(self, section):
        return section.locator("tbody tr th")

    def scroll_left(self, section):
        return section.get_by_role("region", name="Plan value by day").evaluate("box => box.scrollLeft")

    def assert_tip_in_plot(self, section):
        tip = section.locator(".cdt_tip").bounding_box()
        plot = section.locator(".sketch-plot").bounding_box()
        self.assertGreaterEqual(tip["x"], plot["x"] - 1)
        self.assertLessEqual(tip["x"] + tip["width"], plot["x"] + plot["width"] + 1)
        self.assertGreaterEqual(tip["y"], plot["y"] - 1)
        self.assertLessEqual(tip["y"] + tip["height"], plot["y"] + plot["height"] + 1)

    def assert_tip_clear_of_the_period(self, section):
        expect(section.locator(".cdt_tip")).to_be_visible()
        covered = section.evaluate(
            """section => {
                const tip = section.querySelector('.cdt_tip').getBoundingClientRect();
                const parts = [...section.querySelectorAll('.cdt_over .cdt_point, .cdt_over .cdt_guide')];
                const covers = box => box.left < tip.right && box.right > tip.left && box.top < tip.bottom && box.bottom > tip.top;
                return parts.filter(part => covers(part.getBoundingClientRect())).map(part => part.className);
            }"""
        )
        self.assertEqual(covered, [])

    def test_a_grouping_and_a_comparison_work_together(self):
        for width in SIZES:
            with self.subTest(width=width):
                section = self.open("table", width)
                compare = section.get_by_role("button", name="Remove the comparison")
                expect(self.rows(section)).to_have_text(["Current", "Previous"])
                section.get_by_role("button", name="Group by").click()
                expect(compare).to_be_enabled()
                expect(self.rows(section)).to_have_text(["North", "Previous", "South", "Previous"])
                expect(section.get_by_role("rowheader", name="South: Previous")).to_be_visible()
                expect(section.locator("polyline")).to_have_count(4)
                expect(section.locator("polyline.cdt_previous")).to_have_count(2)
                compare.click()
                expect(self.rows(section)).to_have_text(["North", "South"])
                expect(section.locator("polyline")).to_have_count(2)
                section.get_by_role("button", name="Compare").click()
                section.get_by_role("button", name="Remove the grouping").click()
                expect(self.rows(section)).to_have_text(["Current", "Previous"])
                expect(section.get_by_role("button", name="Group by")).to_be_focused()

    def test_a_comparison_of_4_teams_draws_3_teams_and_says_so(self):
        for width in SIZES:
            with self.subTest(width=width):
                section = self.open("group-limit", width)
                note = section.get_by_text("The chart compares the 3 largest teams. The table has each team.")
                expect(note).to_be_visible()
                expect(section.locator("polyline")).to_have_count(6)
                expect(self.rows(section)).to_have_count(8)
                expect(self.rows(section).nth(6)).to_have_text("Birch")
                section.get_by_role("button", name="Remove the comparison").click()
                expect(note).to_have_count(0)
                expect(section.locator("polyline")).to_have_count(4)
                expect(self.rows(section)).to_have_text(["Cedar", "Willow", "Maple", "Birch"])

    def columns(self, section):
        return section.evaluate(
            """section => {
                const box = part => { const rect = part.getBoundingClientRect(); return {left: rect.left, right: rect.right, middle: (rect.left + rect.right) / 2}; };
                const text = part => { const range = document.createRange(); range.selectNodeContents(part); return box(range); };
                const plot = box(section.querySelector('.sketch-plot')), name = box(section.querySelector('thead th')), lines = box(section.querySelector('.sketch-line'));
                return {plot, name, lines, periods: [...section.querySelectorAll('[data-period]')].map(period => {
                    const day = period.dataset.period, head = section.querySelector(`thead [data-column="${day}"]`);
                    return {day: Number(day), name: period.getAttribute('aria-label'), period: box(period), head: box(head), date: head.textContent.replace(/\\s+/g, ' ').trim(),
                        label: text(head.firstElementChild), tick: parseFloat(getComputedStyle(head, '::before').borderLeftWidth), tick_at: getComputedStyle(head, '::before').left,
                        cells: [...section.querySelectorAll(`tbody [data-column="${day}"]`)].map(cell => ({cell: box(cell), value: box(cell.firstElementChild), text: text(cell.firstElementChild), euro: cell.textContent}))};
                })};
            }"""
        )

    def assert_each_period_is_above_its_column(self, section, days):
        found = self.columns(section)
        self.assertEqual(len(found["periods"]), days)
        self.assertAlmostEqual(found["periods"][0]["period"]["left"], found["plot"]["left"], delta=1)
        self.assertAlmostEqual(found["periods"][-1]["period"]["right"], found["plot"]["right"], delta=1)
        self.assertAlmostEqual(found["lines"]["left"], found["plot"]["left"], delta=1)
        self.assertAlmostEqual(found["lines"]["right"], found["plot"]["right"], delta=1)
        longest = max(len(row["euro"]) for at in found["periods"] for row in at["cells"])
        for at in found["periods"]:
            self.assertAlmostEqual(at["period"]["middle"], at["head"]["middle"], delta=1, msg=at["name"])
            self.assertAlmostEqual(at["period"]["left"], at["head"]["left"], delta=1, msg=at["name"])
            self.assertAlmostEqual(at["period"]["right"], at["head"]["right"], delta=1, msg=at["name"])
            self.assertGreater(len(at["cells"]), 1)
            for row in at["cells"]:
                self.assertAlmostEqual(row["cell"]["middle"], at["period"]["middle"], delta=1, msg=at["name"])
                self.assertAlmostEqual(row["value"]["middle"], at["period"]["middle"], delta=1, msg=at["name"])
                self.assertAlmostEqual(row["text"]["right"], row["value"]["right"], delta=1, msg=at["name"])
                if len(row["euro"]) == longest:
                    self.assertAlmostEqual(row["text"]["middle"], at["period"]["middle"], delta=1, msg=at["name"])
        return found

    def test_each_chart_period_is_above_the_centre_of_its_table_column(self):
        for width in SIZES:
            for state, days in {"table": 12, "grouped": 12, "group-limit": 12, "narrow": 12, "long-range": 73}.items():
                with self.subTest(width=width, state=state):
                    section = self.open(state, width)
                    found = self.assert_each_period_is_above_its_column(section, days)
                    self.assertAlmostEqual(found["plot"]["left"], found["name"]["right"], delta=1)
                    section.get_by_role("region", name="Plan value by day").evaluate("box => { box.scrollLeft = box.scrollWidth; }")
                    self.assert_each_period_is_above_its_column(section, days)
                    if state == "table":
                        section.get_by_role("button", name="Remove the comparison").click()
                        section.get_by_role("button", name="Group by").click()
                        self.assertGreater(len(self.assert_each_period_is_above_its_column(section, days)["periods"][0]["cells"]), 1)

    def test_each_column_has_its_date_and_a_tick_below_the_point_of_the_period(self):
        for state, days in {"table": 12, "long-range": 73}.items():
            for width in SIZES:
                with self.subTest(state=state, width=width):
                    section = self.open(state, width)
                    found = self.columns(section)
                    self.assertEqual(len(found["periods"]), days)
                    for at in found["periods"]:
                        self.assertTrue(at["name"].startswith(f'{at["date"]}: '))
                        self.assertRegex(at["date"], r"^\d{1,2} [A-Z][a-z]{2} 2026$")
                        self.assertAlmostEqual(at["label"]["middle"], at["period"]["middle"], delta=1)
                        self.assertGreaterEqual(at["label"]["left"], at["head"]["left"])
                        self.assertLessEqual(at["label"]["right"], at["head"]["right"])
                        self.assertEqual([at["tick"], at["tick_at"]], [1, f'{(at["head"]["right"] - at["head"]["left"]) / 2:g}px'])
                    section.locator('[data-period="0"]').hover()
                    dot = section.locator(".cdt_over .cdt_point").first.bounding_box()
                    self.assertAlmostEqual(dot["x"] + dot["width"] / 2, found["periods"][0]["period"]["middle"], delta=1)

    def test_the_plot_and_the_table_scroll_as_one_area_and_the_first_column_and_the_axis_stay(self):
        places = """section => Object.fromEntries(['.sketch-plot', 'table', 'thead th', '.cdt_corner', '.cdt_axis'].map(part => [part, section.querySelector(part).getBoundingClientRect().left]))"""
        for width, scrolls in {390: True, 820: True, 1280: False}.items():
            with self.subTest(width=width):
                section = self.open("table", width)
                area = section.get_by_role("region", name="Plan value by day")
                expect(area.locator(".sketch-plot")).to_be_visible()
                expect(area.locator("table")).to_be_visible()
                self.assertEqual(area.evaluate("box => box.scrollWidth > box.clientWidth"), scrolls)
                self.assertFalse(section.page.evaluate("document.documentElement.scrollWidth > document.documentElement.clientWidth"))
                if not scrolls:
                    continue
                before = section.evaluate(places)
                area.evaluate("box => { box.scrollLeft = 100; }")
                after = section.evaluate(places)
                self.assertEqual(self.scroll_left(section), 100)
                for part in (".sketch-plot", "table"):
                    self.assertAlmostEqual(after[part], before[part] - 100, delta=1, msg=part)
                for part in ("thead th", ".cdt_corner", ".cdt_axis"):
                    self.assertAlmostEqual(after[part], before[part], delta=1, msg=part)
        section = self.open("long-range", 1280)
        self.assertTrue(section.get_by_role("region", name="Plan value by day").evaluate("box => box.scrollWidth > box.clientWidth"))

    def test_each_value_of_the_axis_is_at_the_height_of_its_tick(self):
        for width in SIZES:
            for state in ("table", "group-limit"):
                with self.subTest(width=width, state=state):
                    section = self.open(state, width)
                    middle = "parts => parts.map(part => { const box = part.getBoundingClientRect(); return (box.top + box.bottom) / 2; })"
                    plot = section.locator(".sketch-plot").bounding_box()
                    ticks = section.locator(".sketch-plot .sketch-tick").evaluate_all("parts => parts.map(part => part.getBoundingClientRect().bottom)")
                    values = section.locator(".cdt_axis > span").evaluate_all(middle)
                    self.assertEqual([len(ticks), len(values)], [2, 3])
                    for line, value in zip([plot["y"] + plot["height"], *ticks], values):
                        self.assertAlmostEqual(value, line, delta=1.5)
                    self.assertGreaterEqual(ticks[-1] - 1, section.get_by_role("region", name="Plan value by day").bounding_box()["y"])
                    axis, area = section.locator(".cdt_axis").bounding_box(), section.get_by_role("region", name="Plan value by day").bounding_box()
                    self.assertAlmostEqual(axis["x"], area["x"] + area["width"], delta=1)

    def test_each_line_is_a_level_in_each_period_and_never_ends_with_a_rise(self):
        for state, days in {"table": 12, "grouped": 12, "group-limit": 12, "long-range": 73}.items():
            with self.subTest(state=state):
                section = self.open(state, 1280)
                lines = section.locator("polyline").evaluate_all("lines => lines.map(line => line.getAttribute('points').split(' ').map(point => point.split(',').map(Number)))")
                self.assertGreater(len(lines), 1)
                for points in lines:
                    self.assertEqual(len(points), days * 2)
                    self.assertEqual([points[0][0], points[-1][0]], [0, days * 10])
                    for day in range(days):
                        start, end = points[day * 2], points[day * 2 + 1]
                        self.assertEqual([start[0], end[0]], [day * 10, day * 10 + 10])
                        self.assertEqual(start[1], end[1])
                    self.assertEqual(points[-1][1], points[-2][1])
        section = self.open("table", 1280)
        plot = section.locator(".sketch-plot").bounding_box()
        current = section.locator("polyline").last.evaluate("line => line.getAttribute('points').split(' ').map(point => Number(point.split(',')[1]))")
        cells = section.locator("tbody tr").first.locator("td").all_text_contents()
        self.assertEqual([round((100 - level) * 0.4, 2) for level in current[::2]], [float(cell.removeprefix("€")) for cell in cells])
        section.locator('[data-period="11"]').hover()
        dot = section.locator(".cdt_over .cdt_point").last.bounding_box()
        self.assertAlmostEqual(dot["y"] + dot["height"] / 2, plot["y"] + plot["height"] * current[-1] / 100, delta=1.5)

    def test_the_first_column_has_a_name_for_what_it_holds(self):
        section = self.open("table", 1280)
        head = section.locator("thead th").first
        expect(head).to_have_text("Line")
        expect(section.get_by_role("columnheader", name="Period")).to_have_count(0)
        section.get_by_role("button", name="Group by").click()
        expect(head).to_have_text("Region")
        expect(self.open("group-limit", 1280).locator("thead th").first).to_have_text("Team")
        last = self.open("long-range", 1280).locator("thead th").last
        expect(last).to_have_text(self.open("table", 1280).locator("thead th").last.text_content())

    def test_the_pointer_shows_a_tooltip_and_never_marks_the_table(self):
        for width in SIZES:
            with self.subTest(width=width):
                section = self.open("table", width)
                tip = section.locator(".cdt_tip")
                tip_rows = tip.locator(".cdt_rows > span")
                expect(tip).to_be_hidden()
                section.locator('[data-period="11"]').scroll_into_view_if_needed()
                at_start = self.scroll_left(section)
                section.locator('[data-period="11"]').hover()
                expect(tip).to_be_visible()
                expect(tip.locator("strong")).to_have_text("Plan value")
                expect(tip_rows).to_have_count(2)
                expect(tip_rows.nth(0)).to_contain_text("12 Dec 2026")
                expect(tip_rows.nth(0)).to_contain_text("€32.00")
                expect(tip_rows.nth(1)).to_contain_text("30 Nov 2026")
                expect(tip_rows.nth(1)).to_contain_text("€20.00")
                expect(section.locator(".cdt_guide")).to_be_visible()
                expect(section.locator(".cdt_over .cdt_point")).to_have_count(2)
                expect(section.locator(".cdt_marked")).to_have_count(0)
                self.assertEqual(self.scroll_left(section), at_start)
                section.locator('[data-period="0"]').hover()
                expect(tip_rows.nth(0)).to_contain_text("1 Dec 2026")
                section.locator('thead [data-column="0"]').hover()
                expect(tip).to_be_hidden()
                expect(section.locator(".cdt_marked")).to_have_count(0)

    def test_the_tooltip_has_a_row_for_each_line_that_the_chart_draws(self):
        for width in SIZES:
            with self.subTest(width=width):
                section = self.open("group-limit", width)
                tip = section.locator(".cdt_tip")
                tip_rows = tip.locator(".cdt_rows > span")
                section.locator('[data-period="6"]').hover()
                expect(tip_rows).to_have_count(6)
                expect(tip_rows.nth(0)).to_contain_text("Cedar")
                expect(tip_rows.nth(0)).to_contain_text("7 Dec 2026")
                expect(tip_rows.nth(1)).to_contain_text("Cedar")
                expect(tip_rows.nth(1)).to_contain_text("25 Nov 2026")
                expect(tip).not_to_contain_text("Birch")
                expect(section.locator(".cdt_over .cdt_point")).to_have_count(6)
                section.get_by_role("button", name="Remove the comparison").click()
                section.locator('[data-period="6"]').hover()
                expect(tip_rows).to_have_count(4)
                expect(tip_rows.nth(3)).to_contain_text("Birch")

    def test_the_tooltip_never_covers_a_dot_of_its_period(self):
        for width in SIZES:
            for state, dots in (("table", 2), ("grouped", 4), ("group-limit", 6)):
                with self.subTest(width=width, state=state):
                    section = self.open(state, width)
                    page = section.page
                    plot = section.locator(".sketch-plot")
                    tip = section.locator(".cdt_tip")
                    section.locator("[data-row] button").last.focus()
                    for day in range(12):
                        page.keyboard.press("Tab")
                        expect(section.locator(f'[data-period="{day}"]')).to_be_focused()
                        self.assert_tip_clear_of_the_period(section)
                    for day in range(12):
                        section.locator(f'[data-period="{day}"]').hover()
                        expect(section.locator(".cdt_over .cdt_point")).to_have_count(dots)
                        for dot in section.locator(".cdt_over .cdt_point").all():
                            expect(dot).to_be_in_viewport(ratio=1)
                        self.assert_tip_clear_of_the_period(section)
                        expect(tip).to_be_in_viewport(ratio=1)
                        if width == 390:
                            self.assertLessEqual(tip.bounding_box()["y"] + tip.bounding_box()["height"], plot.bounding_box()["y"])
                        else:
                            self.assert_tip_in_plot(section)

    def test_the_tooltip_goes_below_the_plot_when_the_page_has_no_room_above(self):
        section = self.open("group-limit", 390)
        page = section.page
        plot = section.locator(".sketch-plot")
        tip = section.locator(".cdt_tip")
        page.set_viewport_size({"width": 390, "height": 420})
        plot.evaluate("plot => plot.scrollIntoView({block: 'start'})")
        section.locator('[data-period="6"]').hover()
        self.assert_tip_clear_of_the_period(section)
        self.assertGreaterEqual(tip.bounding_box()["y"], plot.bounding_box()["y"] + plot.bounding_box()["height"])

    def point_on_the_period_that_the_edge_cuts(self, section, day):
        period = section.locator(f'[data-period="{day}"]').bounding_box()
        area = section.get_by_role("region", name="Plan value by day").bounding_box()
        self.assertLess(period["x"], area["x"] + area["width"] - 8)
        self.assertGreater(period["x"] + period["width"], area["x"] + area["width"] + 8)
        return period["x"] + 6, period["y"] + period["height"] / 2

    def assert_column_in_view(self, section, day):
        column = section.locator(f'thead [data-column="{day}"]').bounding_box()
        area = section.get_by_role("region", name="Plan value by day").bounding_box()
        self.assertGreaterEqual(column["x"], section.locator("thead th").first.bounding_box()["x"] + section.locator("thead th").first.bounding_box()["width"] - 1)
        self.assertAlmostEqual(column["x"] + column["width"], area["x"] + area["width"], delta=1)

    def test_a_click_marks_the_column_and_a_second_click_or_escape_removes_the_mark(self):
        section = self.open("narrow", 390)
        page = section.page
        tip = section.locator(".cdt_tip")
        cut = section.locator('[data-period="2"]')
        column = section.locator('thead [data-column="2"]')
        x, y = self.point_on_the_period_that_the_edge_cuts(section, 2)
        page.mouse.move(x, y)
        expect(tip).to_be_visible()
        expect(section.locator(".cdt_marked")).to_have_count(0)
        self.assertEqual(self.scroll_left(section), 0)
        page.mouse.click(x, y)
        expect(cut).to_contain_class("cdt_marked")
        expect(cut).to_have_attribute("aria-pressed", "true")
        expect(column).to_contain_class("cdt_marked")
        expect(tip).to_be_visible()
        moved = self.scroll_left(section)
        self.assertGreater(moved, 0)
        self.assert_column_in_view(section, 2)
        self.assert_each_period_is_above_its_column(section, 12)
        cut.click()
        expect(section.locator(".cdt_marked")).to_have_count(0)
        expect(cut).to_have_attribute("aria-pressed", "false")
        self.assertEqual(self.scroll_left(section), moved)
        cut.click()
        expect(column).to_contain_class("cdt_marked")
        self.assertEqual(self.scroll_left(section), moved)
        page.keyboard.press("Escape")
        expect(section.locator(".cdt_marked")).to_have_count(0)
        expect(tip).to_be_hidden()
        expect(section).to_be_visible()

    def test_keyboard_focus_shows_the_tooltip_and_enter_marks_the_column(self):
        section = self.open("grouped", 1280)
        page = section.page
        tip = section.locator(".cdt_tip")
        tip_rows = tip.locator(".cdt_rows > span")
        first = section.locator('[data-period="0"]')
        section.get_by_role("button", name="Remove the grouping").focus()
        page.keyboard.press("Tab")
        expect(first).to_be_focused()
        expect(tip).to_be_visible()
        expect(tip_rows).to_have_count(4)
        expect(tip_rows.nth(0)).to_contain_text("North")
        expect(tip_rows.nth(0)).to_contain_text("€4.80")
        expect(tip_rows.nth(1)).to_contain_text("19 Nov 2026")
        expect(tip_rows.nth(1)).to_contain_text("€2.20")
        expect(section.locator(".cdt_marked")).to_have_count(0)
        page.keyboard.press("Enter")
        expect(first).to_contain_class("cdt_marked")
        expect(section.locator('thead [data-column="0"]')).to_contain_class("cdt_marked")
        page.keyboard.press("Escape")
        expect(tip).to_be_hidden()
        expect(section.locator(".cdt_marked")).to_have_count(0)
        expect(section).to_be_visible()
        page.keyboard.press("Tab")
        expect(tip_rows.nth(0)).to_contain_text("2 Dec 2026")
        page.keyboard.press("Escape")
        page.keyboard.press("Escape")
        expect(page.locator('section[data-state="table"]')).to_be_visible()

    def test_the_tooltip_of_keyboard_focus_never_covers_the_focus_ring(self):
        for width in SIZES:
            for day in (0, 6, 11):
                with self.subTest(width=width, day=day):
                    section = self.open("grouped", width)
                    section.get_by_role("button", name="Remove the grouping").focus()
                    for _ in range(day + 1):
                        section.page.keyboard.press("Tab")
                    period = section.locator(f'[data-period="{day}"]')
                    expect(period).to_be_focused()
                    expect(section.locator(".cdt_tip")).to_be_visible()
                    tip, ring = section.locator(".cdt_tip").bounding_box(), period.bounding_box()
                    area, name = section.get_by_role("region", name="Plan value by day").bounding_box(), section.locator("thead th").first.bounding_box()
                    self.assertGreaterEqual(ring["x"], name["x"] + name["width"] - 1)
                    self.assertLessEqual(ring["x"] + ring["width"], area["x"] + area["width"] + 1)
                    apart = tip["x"] >= ring["x"] + ring["width"] or tip["x"] + tip["width"] <= ring["x"]
                    above = tip["y"] + tip["height"] <= ring["y"] or tip["y"] >= ring["y"] + ring["height"]
                    self.assertTrue(apart or above, (tip, ring))
                    self.assert_tip_clear_of_the_period(section)

    def test_a_tap_shows_the_tooltip_and_marks_the_column(self):
        section = self.open("narrow", 390, has_touch=True)
        tip = section.locator(".cdt_tip")
        period = section.locator('[data-period="2"]')
        section.page.touchscreen.tap(*self.point_on_the_period_that_the_edge_cuts(section, 2))
        expect(tip).to_be_visible()
        expect(period).to_contain_class("cdt_marked")
        self.assertGreater(self.scroll_left(section), 0)
        self.assert_column_in_view(section, 2)
        section.get_by_role("heading", name="Plan value").tap()
        expect(tip).to_be_hidden()
        expect(period).to_contain_class("cdt_marked")

    def test_the_wait_states_have_one_message_and_one_way_out(self):
        section = self.open("loading", 1280)
        expect(section.get_by_role("status", name="The plan value loads")).to_be_visible()
        expect(section.locator("table")).to_have_count(0)
        section = self.open("empty", 1280)
        expect(section.get_by_text("No plan value in this range")).to_be_visible()
        expect(section.get_by_role("button", name="Show 1 to 12 Dec 2026")).to_be_visible()
        section = self.open("failed", 1280)
        expect(section.get_by_role("alert")).to_contain_text("The plan value did not load")
        section.get_by_role("button", name="Retry").click()
        page = section.page
        expect(page.get_by_role("status", name="The plan value loads")).to_be_visible()
        expect(page.locator('section[data-state="table"] table')).to_be_visible()


if __name__ == "__main__":
    unittest.main()
