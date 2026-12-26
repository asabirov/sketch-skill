import os
import pathlib
import re
import unittest

try:
    from playwright.sync_api import Error as PlaywrightError
    from playwright.sync_api import expect, sync_playwright
except ImportError:
    sync_playwright = None

from browser_fonts import GEIST_FONT_FACE, wait_for_geist

ROOT = pathlib.Path(__file__).parents[1]
SKETCH = (ROOT / "patterns" / "analytics" / "metric-detail" / "sketch.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"
SIZES = {390: 844, 1280: 800}
STATES = re.findall(r'data-state="([^"]+)"', (ROOT / "patterns" / "analytics" / "metric-detail" / "sketch.html").read_text(encoding="utf-8"))
WAIT_STATES = {"loading", "empty", "error"}
TABLE_STATES = [state for state in STATES if state not in WAIT_STATES]

LAYOUT = """section => {
    const box = part => { const rect = part.getBoundingClientRect(); return {left: rect.left, right: rect.right, top: rect.top, bottom: rect.bottom, width: rect.width, middle: (rect.left + rect.right) / 2}; };
    const scroll = section.querySelector('.data-scroll');
    return {
        scroll: {...box(scroll), left_by: scroll.scrollLeft, room: scroll.scrollWidth - scroll.clientWidth},
        labels: box(section.querySelector('.period-labels')),
        chart: box(section.querySelector('.chart-area')),
        table: box(section.querySelector('.data-table')),
        name: box(section.querySelector('thead th:first-child')),
        heads: [...section.querySelectorAll('thead th[data-column]')].map(box),
        periods: [...section.querySelectorAll('.period-target')].map(box),
        page_room: document.documentElement.scrollWidth - document.documentElement.clientWidth,
    };
}"""


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class MetricDetailBrowserTest(unittest.TestCase):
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

    def page(self, width, **options):
        context = self.browser.new_context(viewport={"width": width, "height": SIZES.get(width, 800)}, timezone_id="UTC", reduced_motion="reduce", **options)
        self.addCleanup(context.close)
        context.add_init_script(GEIST_FONT_FACE)
        return context.new_page()

    def show(self, page, state):
        page.goto(f"{SKETCH}#{state}")
        wait_for_geist(page)
        section = page.locator(f'section[data-state="{state}"]')
        expect(section).to_be_visible()
        return section

    def assert_periods_above_columns(self, found):
        self.assertEqual([len(found["periods"]), len(found["heads"])], [12, 12])
        for period, head in zip(found["periods"], found["heads"]):
            self.assertAlmostEqual(period["middle"], head["middle"], delta=1)

    def test_each_state_has_one_export_icon_at_the_end_of_the_toolbar_and_no_other_header_action(self):
        for width in SIZES:
            page = self.page(width)
            for state in STATES:
                with self.subTest(width=width, state=state):
                    section = self.show(page, state)
                    for words in ("Copy link", "Open in report tool", "Updated"):
                        expect(section.get_by_text(words)).to_have_count(0)
                    expect(section.get_by_role("navigation")).to_have_count(0)
                    expect(section.locator(".metric-head").get_by_role("button")).to_have_count(1)
                    export = section.get_by_role("button", name="Export", exact=True)
                    expect(export).to_have_count(1)
                    toolbar = section.locator(".controls:has([aria-label='Export'])")
                    end = toolbar.evaluate("bar => { const last = bar.lastElementChild.getBoundingClientRect(), own = bar.getBoundingClientRect(); return [last.right, own.right, !!bar.lastElementChild.querySelector('[aria-label=\"Export\"]')]; }")
                    self.assertAlmostEqual(end[0], end[1], delta=1)
                    self.assertTrue(end[2])
                    expect(export.locator("[data-icon='download'], svg")).to_have_count(1)
                    tip = toolbar.locator(".sketch-tooltip")
                    expect(tip).to_have_text("Export")
                    expect(tip).to_be_hidden()
                    if state != "export-menu":
                        export.hover()
                        expect(tip).to_be_visible()
                        page.mouse.move(0, 0)
                        expect(tip).to_be_hidden()
                    export.focus()
                    expect(tip).to_be_visible()
                    self.assertLessEqual(tip.evaluate("tip => tip.getBoundingClientRect().right"), width)
                    self.assertEqual(page.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth"), 0)

    def test_each_table_state_has_row_keys_and_no_legend_fill_or_line_and_64_px_above_the_table(self):
        for width in SIZES:
            page = self.page(width)
            for state in TABLE_STATES:
                with self.subTest(width=width, state=state):
                    section = self.show(page, state)
                    expect(section.locator(".sketch-key")).to_have_count(0)
                    rows = section.locator("tbody th")
                    self.assertGreater(rows.count(), 0)
                    for at in range(rows.count()):
                        expect(rows.nth(at).locator(".line-key, .dashdot-key")).to_have_count(1)
                    ink = section.evaluate("""section => {
                        const page = getComputedStyle(document.body).getPropertyValue('--sketch-page');
                        const probe = document.createElement('i'); probe.style.color = page; section.append(probe);
                        const paper = getComputedStyle(probe).color; probe.remove();
                        const table = section.querySelector('.data-table');
                        return {
                            fills: [...new Set([table, ...table.querySelectorAll('th, td')].map(cell => getComputedStyle(cell).backgroundColor))].filter(fill => fill !== 'rgba(0, 0, 0, 0)' && fill !== paper),
                            lines: [table, ...table.querySelectorAll('thead th')].map(cell => parseFloat(getComputedStyle(cell).borderTopWidth)).filter(line => line > 0),
                        };
                    }""")
                    self.assertEqual(ink, {"fills": [], "lines": []})
                    found = section.evaluate(LAYOUT)
                    self.assertAlmostEqual(found["table"]["top"] - found["labels"]["bottom"], 64, delta=1)
                    self.assertGreater(found["labels"]["top"], found["chart"]["bottom"] - 1)

    def test_all_columns_show_at_1280_px_and_62_px_columns_scroll_with_the_chart_at_390_px(self):
        for width in SIZES:
            page = self.page(width)
            for state in TABLE_STATES:
                with self.subTest(width=width, state=state):
                    section = self.show(page, state)
                    found = section.evaluate(LAYOUT)
                    self.assertEqual(found["page_room"], 0)
                    if width == 1280:
                        self.assertEqual(found["scroll"]["room"], 0)
                        self.assertLessEqual(found["heads"][-1]["right"], found["scroll"]["right"] + 1)
                        continue
                    self.assertGreater(found["scroll"]["room"], 0)
                    for head in found["heads"]:
                        self.assertAlmostEqual(head["width"], 62, delta=1)
                    section.locator(".data-scroll").evaluate("box => { box.scrollLeft = 100; }")
                    moved = section.evaluate(LAYOUT)
                    self.assertEqual(moved["scroll"]["left_by"], 100)
                    self.assertAlmostEqual(moved["name"]["left"], found["name"]["left"], delta=1)
                    for part in ("chart", "labels", "table"):
                        self.assertAlmostEqual(moved[part]["left"], found[part]["left"] - 100, delta=1, msg=part)
                    self.assertEqual(moved["page_room"], 0)

    def test_each_chart_period_is_above_the_centre_of_its_column_also_after_a_scroll(self):
        for width in SIZES:
            page = self.page(width)
            for state in TABLE_STATES:
                with self.subTest(width=width, state=state):
                    section = self.show(page, state)
                    self.assert_periods_above_columns(section.evaluate(LAYOUT))
                    for left in (100, 100000):
                        section.locator(".data-scroll").evaluate("(box, left) => { box.scrollLeft = left; }", left)
                        self.assert_periods_above_columns(section.evaluate(LAYOUT))

    def test_a_pointer_on_a_period_marks_its_column_and_never_scrolls_the_box(self):
        page = self.page(390)
        section = self.show(page, "metric")
        section.locator('.period-target[data-period="1"]').hover()
        expect(section.locator('thead [data-column="1"]')).to_have_class(re.compile(r"\bmarked\b"))
        self.assertEqual(section.locator(".data-scroll").evaluate("box => box.scrollLeft"), 0)

    def add_filter(self, page):
        page.locator('section[data-state="metric"]').get_by_role("button", name="+ Filter").click()
        page.get_by_role("button", name="Team", exact=True).click()
        expect(page.locator('section[data-state="filter-choice"]')).to_be_visible()
        page.locator('section[data-state="filter-choice"]').get_by_role("button", name="Apply").click()
        expect(page.locator('section[data-state="filter-added"]')).to_be_visible()

    def add_group(self, page, from_state="metric"):
        page.locator(f'section[data-state="{from_state}"]').get_by_role("button", name="+ Group by").click()
        page.locator('section[data-state="group-menu"]').get_by_role("button", name="Region", exact=True).click()
        expect(page.locator('section[data-state="grouped"]')).to_be_visible()

    def test_a_filter_stays_when_a_group_is_added(self):
        page = self.page(390)
        self.show(page, "metric")
        self.add_filter(page)
        self.add_group(page, from_state="filter-added")
        expect(page.locator('section[data-state="grouped"] .filter-chip')).to_be_visible()
        expect(page.locator('section[data-state="grouped"] .filter-chip [data-filter-value]')).to_have_text("Cedar")

    def test_a_group_stays_when_a_filter_is_added(self):
        page = self.page(390)
        self.show(page, "metric")
        self.add_group(page)
        page.locator('section[data-state="grouped"]').get_by_role("button", name="+ Filter").click()
        page.get_by_role("button", name="Team", exact=True).click()
        expect(page.locator('section[data-state="filter-choice"]')).to_be_visible()
        page.locator('section[data-state="filter-choice"]').get_by_role("button", name="Apply").click()
        expect(page.locator('section[data-state="filter-added"]')).to_be_visible()
        expect(page.locator('section[data-state="filter-added"] .group-chip .group-value')).to_have_text("Region: 4")

    def test_removing_a_group_brings_back_the_compare_period(self):
        page = self.page(390)
        self.show(page, "metric")
        page.locator('section[data-state="metric"] button.compare-trigger').click()
        page.get_by_role("button", name="Previous year").click()
        expect(page.locator('section[data-state="previous-year"]')).to_be_visible()
        self.add_group(page, from_state="previous-year")
        expect(page.locator('section[data-state="grouped"] [data-compare-value]')).to_have_text("")
        page.locator('section[data-state="grouped"]').get_by_role("button", name="Remove grouping").click()
        expect(page.locator('section[data-state="previous-year"]')).to_be_visible()
        expect(page.locator('section[data-state="previous-year"] [data-compare-value]')).to_have_text("Previous year")

    def configurations(self):
        sizes = [(390, 844), (844, 390)]
        if os.environ.get("UI_FULL") == "1":
            sizes += [(820, 1180), (1180, 820), (1280, 800), (1920, 1080),
                      (360, 800), (466, 678), (984, 1016), (1536, 864),
                      (2560, 1440), (1440, 900), (890, 626)]
        contexts = [(str(size), {"viewport": dict(zip(("width", "height"), size))}) for size in sizes]
        contexts += [(f"touch phone {size}", {"viewport": dict(zip(("width", "height"), size)), "is_mobile": True, "has_touch": True}) for size in sizes[:2]]
        if os.environ.get("UI_FULL") == "1":
            for name in ("Galaxy Z Fold 7", "Galaxy Z Fold 7 Cover", "Galaxy Z Flip 7", "Galaxy Z Flip 7 Cover"):
                contexts.append((name, {key: value for key, value in self.playwright.devices[name].items() if key != "default_browser_type"}))
            for width, height in ((466, 678), (890, 626)):
                contexts.append((f"iPhone Duo {width}", {"viewport": {"width": width, "height": height}, "device_scale_factor": 3, "is_mobile": True, "has_touch": True}))
        return contexts

    def test_export_the_tooltip_a_period_and_the_table_scroll_keep_the_page_steady_on_each_device(self):
        for name, options in self.configurations():
            with self.subTest(device=name):
                context = self.browser.new_context(**options, timezone_id="UTC", reduced_motion="reduce")
                self.addCleanup(context.close)
                if os.environ.get("WEB_VITALS_SCRIPT"):
                    context.add_init_script(path=os.environ["WEB_VITALS_SCRIPT"])
                    context.add_init_script("window.metric_vitals_cls = 0; addEventListener('DOMContentLoaded', () => webVitals.onCLS(metric => { window.metric_vitals_cls = metric.value; }, { reportAllChanges: true }));")
                context.add_init_script("window.metric_cls = 0; new PerformanceObserver(list => list.getEntries().forEach(e => { if (!e.hadRecentInput) window.metric_cls += e.value; })).observe({ type: 'layout-shift', buffered: true });")
                context.add_init_script(GEIST_FONT_FACE)
                page = context.new_page()
                section = self.show(page, "metric")
                touch = options.get("has_touch", False)
                title = page.locator("section:not([hidden]) h1")
                start = title.bounding_box()
                start["y"] += page.evaluate("scrollY")

                def check():
                    self.assertEqual(page.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth"), 0)
                    self.assertFalse(page.evaluate("() => !!document.activeElement.closest('section[hidden]')"))
                    self.assertLess(page.evaluate("Math.max(window.metric_cls, window.metric_vitals_cls || 0)"), 0.1)
                    now = title.bounding_box()
                    self.assertLessEqual(abs(now["x"] - start["x"]), 1)
                    self.assertLessEqual(abs(now["y"] + page.evaluate("scrollY") - start["y"]), 1)

                export = page.locator("section:not([hidden])").get_by_role("button", name="Export", exact=True)
                export.tap() if touch else export.click()
                menu = page.locator("#export-menu-options")
                expect(menu).to_be_visible()
                check()
                page.keyboard.press("Escape")
                expect(menu).to_be_hidden()
                expect(export).to_be_focused()
                check()
                expect(page.locator("section:not([hidden]) .export-action .sketch-tooltip")).to_be_visible()
                page.keyboard.press("Enter")
                expect(menu).to_be_visible()
                check()
                page.keyboard.press("Escape")
                expect(menu).to_be_hidden()
                check()
                section = page.locator("section:not([hidden])")
                period = section.locator('.period-target[data-period="1"]')
                period.tap() if touch else period.hover()
                expect(section.locator('thead [data-column="1"]')).to_have_class(re.compile(r"\bmarked\b"))
                check()
                box = section.locator(".data-scroll")
                box.focus()
                room = box.evaluate("box => box.scrollWidth - box.clientWidth")
                page.keyboard.press("ArrowRight")
                if room > 0:
                    expect(box).not_to_have_js_property("scrollLeft", 0)
                check()
                box.evaluate("box => { box.scrollLeft = box.scrollWidth; }")
                check()
                self.assert_periods_above_columns(section.evaluate(LAYOUT))
                export.tap() if touch else export.click()
                expect(menu).to_be_visible()
                csv = menu.get_by_role("button", name="CSV")
                csv.tap() if touch else csv.click()
                expect(page.locator('section[data-state="export-ready"]')).to_be_visible()
                check()

    def test_a_keyboard_open_of_the_export_menu_moves_focus_in_and_escape_returns_it_but_a_review_link_does_not(self):
        page = self.page(390)
        section = self.show(page, "export-menu")
        expect(section.locator("#export-menu-options")).to_be_visible()
        self.assertTrue(page.evaluate("() => !document.activeElement.closest('#export-menu-options')"))
        page = self.page(390)
        self.show(page, "metric")
        page.get_by_role("button", name="Export", exact=True).focus()
        page.keyboard.press("Enter")
        expect(page.locator("#export-menu-options")).to_be_visible()
        expect(page.locator("#export-menu-options .sketch-menu-item").first).to_be_focused()
        page.keyboard.press("Escape")
        expect(page.locator('section[data-state="export-menu"]').get_by_role("button", name="Export", exact=True)).to_be_focused()


if __name__ == "__main__":
    unittest.main()
