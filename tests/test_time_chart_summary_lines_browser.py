import os
import pathlib
import re
import unittest

try:
    from playwright.sync_api import Error as PlaywrightError
    from playwright.sync_api import expect, sync_playwright
except ImportError:
    sync_playwright = None

ROOT = pathlib.Path(__file__).parents[1]
SKETCH = (ROOT / "patterns" / "analytics" / "time-chart" / "sketch-summary-lines.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"
SIZES = {390: 844, 820: 1180, 1280: 800}


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class TimeChartSummaryLinesBrowserTest(unittest.TestCase):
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

    def open(self, state, width=1280):
        context = self.browser.new_context(
            viewport={"width": width, "height": SIZES[width]},
            timezone_id="UTC",
            reduced_motion="reduce",
        )
        self.addCleanup(context.close)
        page = context.new_page()
        page.goto(f"{SKETCH}#{state}")
        section = page.locator(f'section[data-state="{state}"]')
        expect(section).to_be_visible()
        return page, section

    def summary(self, section):
        return section.get_by_role("group", name=re.compile("^Series"))

    def buttons(self, section):
        return self.summary(section).get_by_role("button")

    def plot(self, section):
        return section.get_by_role("group", name=re.compile("^Response time lines"))

    def tip(self, section):
        return section.locator(".sl_tip")

    def focus_plot(self, page, section):
        self.buttons(section).nth(3).focus()
        page.keyboard.press("Tab")
        plot = self.plot(section)
        expect(plot).to_be_focused()
        expect(plot).to_have_css("outline-style", "solid")
        return plot

    def test_plain_state_shows_summaries_and_keyboard_reads_the_chart(self):
        page, section = self.open("summary-lines")
        buttons = self.buttons(section)
        expect(buttons).to_have_count(4)
        for index, words in enumerate(("P99", "P95", "P75", "P50")):
            expect(buttons.nth(index)).to_contain_text(words)
        expect(buttons.nth(0)).to_contain_text("204")
        expect(section.locator("g.series")).to_have_count(4)
        expect(section.locator("g.series .line")).to_have_count(4)
        expect(section.locator("g.series .end")).to_have_text(["P99", "P95", "P75", "P50"])
        expect(section.locator(".grid")).to_have_count(3)
        expect(section.locator(".zero")).to_have_count(1)
        expect(section.locator(".axis_title")).to_have_text("Time (UTC)")
        for index in range(4):
            page.keyboard.press("Tab")
            expect(buttons.nth(index)).to_be_focused()
            expect(buttons.nth(index)).to_have_css("outline-style", "solid")
        page.keyboard.press("Tab")
        plot = self.plot(section)
        expect(plot).to_be_focused()
        expect(plot).to_have_css("outline-style", "solid")
        page.keyboard.press("ArrowRight")
        expect(self.tip(section)).to_contain_text("Today 13:06")
        page.keyboard.press("End")
        expect(self.tip(section)).to_contain_text("Today 13:34")
        page.keyboard.press("Escape")
        expect(self.tip(section)).to_be_hidden()
        expect(plot).to_be_focused()
        p95 = self.summary(section).get_by_role("button", name=re.compile("^P95"))
        p95.click()
        expect(p95).to_have_attribute("aria-pressed", "true")
        expect(self.summary(section)).to_have_class(re.compile(r"\bpick\b"))
        expect(section.locator('g.series[data-line="p95"]')).to_have_class(re.compile(r"\bon\b"))
        p95.click()
        expect(p95).to_have_attribute("aria-pressed", "false")
        expect(self.summary(section)).not_to_have_class(re.compile(r"\bpick\b"))
        expect(section.locator("g.series.on")).to_have_count(0)

    def test_tooltip_state_moves_by_keyboard_and_escape_hides_it(self):
        page, section = self.open("summary-lines-tooltip")
        tip = self.tip(section)
        expect(tip).to_be_visible()
        expect(tip).to_contain_text("Today 13:13")
        expect(tip).to_contain_text("198")
        expect(section.locator(".guide")).to_have_count(1)
        expect(section.locator(".dot")).to_have_count(4)
        plot = self.focus_plot(page, section)
        page.keyboard.press("ArrowRight")
        expect(tip).to_contain_text("Today 13:14")
        expect(section.locator("[data-live]")).to_contain_text("13:14: P99 210 milliseconds")
        page.keyboard.press("ArrowLeft")
        expect(tip).to_contain_text("Today 13:13")
        page.keyboard.press("Escape")
        expect(tip).to_be_hidden()
        expect(section.locator(".dot")).to_have_count(0)
        expect(plot).to_be_focused()

    def test_selected_state_focuses_one_line_and_a_second_press_restores_all(self):
        page, section = self.open("summary-lines-series-selected")
        p95 = self.summary(section).get_by_role("button", name=re.compile("^P95"))
        expect(p95).to_have_attribute("aria-pressed", "true")
        expect(self.summary(section)).to_have_class(re.compile(r"\bpick\b"))
        expect(section.locator('g.series[data-line="p95"]')).to_have_class(re.compile(r"\bon\b"))
        expect(section.locator('g.series[data-line="p95"] .line')).to_have_css("stroke-width", "2.25px")
        expect(section.locator('g.series[data-line="p99"] .line')).to_have_css("opacity", "0.18")
        plot = self.focus_plot(page, section)
        page.keyboard.press("ArrowRight")
        tip = self.tip(section)
        expect(tip).to_be_visible()
        expect(section.locator(".sl_plot .dot")).to_have_count(1)
        expect(tip.locator("li.on")).to_have_count(1)
        expect(tip.locator("li.on")).to_contain_text("P95")
        page.keyboard.press("Escape")
        expect(tip).to_be_hidden()
        expect(plot).to_be_focused()
        p95.click()
        expect(p95).to_have_attribute("aria-pressed", "false")
        expect(self.summary(section)).not_to_have_class(re.compile(r"\bpick\b"))
        expect(self.plot(section)).not_to_have_class(re.compile(r"\bpick\b"))
        expect(section.locator("g.series.on")).to_have_count(0)
        expect(section.locator('g.series[data-line="p95"] .line')).to_have_css("stroke-width", "1.5px")

    def test_empty_state_resets_through_loading_and_focuses_the_chart(self):
        page, section = self.open("summary-lines-empty")
        buttons = self.buttons(section)
        for index in range(4):
            expect(buttons.nth(index)).to_be_disabled()
            expect(buttons.nth(index)).to_contain_text("–")
        panel = section.locator(".sl_panel")
        expect(panel).to_contain_text("No response times from 13:06 to 13:34")
        expect(panel).to_contain_text("The service sent no values in this period.")
        reset = section.get_by_role("button", name="Reset period")
        page.keyboard.press("Tab")
        expect(reset).to_be_focused()
        expect(reset).to_have_css("outline-style", "solid")
        page.keyboard.press("Enter")
        status = section.get_by_role("status")
        expect(status).to_contain_text("Loading response times")
        expect(status).to_be_focused()
        plot = self.plot(section)
        expect(plot).to_be_visible(timeout=5000)
        expect(plot).to_be_focused()
        expect(plot).to_have_css("outline-style", "solid")
        expect(buttons.nth(0)).to_be_enabled()
        page.keyboard.press("ArrowRight")
        expect(self.tip(section)).to_contain_text("Today 13:06")

    def test_error_state_retries_with_the_selection_and_focuses_the_chart(self):
        page, section = self.open("summary-lines-error")
        buttons = self.buttons(section)
        for index in range(4):
            expect(buttons.nth(index)).to_be_disabled()
            expect(buttons.nth(index)).to_contain_text("–")
        p95 = self.summary(section).get_by_role("button", name=re.compile("^P95"))
        expect(p95).to_have_attribute("aria-pressed", "true")
        expect(self.summary(section)).to_have_class(re.compile(r"\bpick\b"))
        alert = section.get_by_role("alert")
        expect(alert).to_contain_text("Response times could not load")
        expect(alert).to_contain_text("Your selection of P95 is kept.")
        retry = section.get_by_role("button", name="Try again")
        page.keyboard.press("Tab")
        expect(retry).to_be_focused()
        expect(retry).to_have_css("outline-style", "solid")
        page.keyboard.press("Enter")
        status = section.get_by_role("status")
        expect(status).to_contain_text("Loading response times")
        expect(status).to_be_focused()
        plot = self.plot(section)
        expect(plot).to_be_visible(timeout=5000)
        expect(plot).to_be_focused()
        expect(plot).to_have_css("outline-style", "solid")
        expect(p95).to_have_attribute("aria-pressed", "true")
        expect(plot).to_have_class(re.compile(r"\bpick\b"))
        page.keyboard.press("ArrowRight")
        expect(self.tip(section)).to_be_visible()
        expect(section.locator(".sl_plot .dot")).to_have_count(1)

    def test_loading_state_has_no_enabled_control_or_tab_stop(self):
        page, section = self.open("summary-lines-loading")
        buttons = self.buttons(section)
        expect(buttons).to_have_count(4)
        for index in range(4):
            expect(buttons.nth(index)).to_be_disabled()
        status = section.get_by_role("status")
        expect(status).to_contain_text("Loading response times")
        expect(section.locator(".sketch-pulse")).to_have_count(3)
        expect(self.plot(section)).to_have_count(0)
        expect(section.locator("button:enabled, [tabindex='0']")).to_have_count(0)
        page.keyboard.press("Tab")
        self.assertFalse(section.evaluate("section => section.contains(document.activeElement)"))

    def test_narrow_state_puts_summaries_in_two_rows_and_chart_at_230_px(self):
        page, section = self.open("summary-lines-narrow", width=390)
        expect(section.locator(".sl_screen")).to_have_class(re.compile(r"\bnarrow\b"))
        buttons = self.buttons(section)
        rows = buttons.evaluate_all("buttons => new Set(buttons.map(button => Math.round(button.getBoundingClientRect().top))).size")
        self.assertEqual(rows, 2)
        expect(section.locator(".sl_plot svg")).to_have_attribute("height", "230")
        times = section.evaluate(
            """section => [...section.querySelectorAll('.sl_plot svg text')]
                .map(text => text.textContent).filter(text => /^\\d\\d:\\d\\d$/.test(text))"""
        )
        minutes = [int(text[:2]) * 60 + int(text[3:]) for text in times]
        steps = [later - earlier for earlier, later in zip(minutes, minutes[1:])]
        self.assertEqual(times[0], "13:06")
        self.assertEqual(times[-1], "13:34")
        self.assertTrue(steps)
        self.assertTrue(all(1 <= step <= 4 for step in steps))
        self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= window.innerWidth"))
        p95 = self.summary(section).get_by_role("button", name=re.compile("^P95"))
        p95.click()
        expect(p95).to_have_attribute("aria-pressed", "true")
        plot = self.focus_plot(page, section)
        page.keyboard.press("ArrowRight")
        tip = self.tip(section)
        expect(tip).to_be_visible()
        expect(tip).to_contain_text("Today 13:06")
        box = tip.bounding_box()
        self.assertGreaterEqual(box["x"], -1)
        self.assertLessEqual(box["x"] + box["width"], 391)
        expect(plot).to_be_focused()

    def test_focus_state_outlines_only_the_first_summary_and_tabs_to_the_chart(self):
        page, section = self.open("summary-lines-focus")
        expect(section.locator(".sl_screen")).to_have_class(re.compile(r"\bshow_focus\b"))
        buttons = self.buttons(section)
        expect(buttons.nth(0)).to_have_css("outline-style", "solid")
        for index in (1, 2, 3):
            expect(buttons.nth(index)).to_have_css("outline-style", "none")
        expect(self.plot(section)).to_have_css("outline-style", "none")
        for index in range(4):
            page.keyboard.press("Tab")
            expect(buttons.nth(index)).to_be_focused()
            expect(buttons.nth(index)).to_have_css("outline-style", "solid")
        page.keyboard.press("Tab")
        plot = self.plot(section)
        expect(plot).to_be_focused()
        expect(plot).to_have_css("outline-style", "solid")
        page.keyboard.press("ArrowRight")
        expect(self.tip(section)).to_contain_text("Today 13:06")

    def test_missing_period_state_says_no_values_on_a_missing_minute(self):
        page, section = self.open("summary-lines-missing-period")
        expect(section.locator(".gap_edge")).to_have_count(2)
        expect(section.locator(".gap_text")).to_have_text("No values")
        expect(section.locator("g.series")).to_have_count(4)
        found = section.evaluate(
            """section => ({
                edges: [...section.querySelectorAll('.gap_edge')].map(edge => Number(edge.getAttribute('x1'))),
                lines: [...section.querySelectorAll('g.series')].map(line => [...line.querySelectorAll('polyline')].map(polyline => {
                    const xs = polyline.getAttribute('points').trim().split(/\\s+/).map(point => Number(point.split(',')[0]));
                    return [Math.min(...xs), Math.max(...xs)];
                })),
            })"""
        )
        for segments in found["lines"]:
            self.assertEqual(len(segments), 2)
            self.assertLess(segments[0][1], found["edges"][0])
            self.assertGreater(segments[1][0], found["edges"][1])
        plot = self.focus_plot(page, section)
        page.keyboard.press("Home")
        expect(self.tip(section)).to_contain_text("Today 13:06")
        for _ in range(10):
            page.keyboard.press("ArrowRight")
        expect(self.tip(section)).to_be_hidden()
        expect(section.locator("[data-live]")).to_have_text("13:16: no values")
        expect(section.locator(".dot")).to_have_count(0)
        expect(plot).to_be_focused()


if __name__ == "__main__":
    unittest.main()
