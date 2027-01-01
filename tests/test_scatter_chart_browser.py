import json
import os
import pathlib
import unittest

try:
    from playwright.sync_api import Error as PlaywrightError
    from playwright.sync_api import expect, sync_playwright
except ImportError:
    sync_playwright = None

from browser_fonts import GEIST_FONT_FACE, wait_for_geist

ROOT = pathlib.Path(__file__).parents[1]
RECORD = ROOT / "patterns" / "analytics" / "scatter-chart"
SKETCH_PATH = RECORD / "sketch.html"
SKETCH = SKETCH_PATH.as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"
STATES = ("chart", "empty", "narrow")
PHONE = ((390, 844), (844, 390))
SIZES = ((390, 844), (844, 390), (820, 1180), (1180, 820), (1280, 800), (1920, 1080), (360, 800), (466, 678), (984, 1016), (1536, 864), (2560, 1440))
DEVICES = ("Galaxy Z Fold 7", "Galaxy Z Fold 7 Cover", "Galaxy Z Flip 7", "Galaxy Z Flip 7 Cover")
DUO = ((466, 678), (890, 626))
TOUCH = {"device_scale_factor": 3, "is_mobile": True, "has_touch": True}
CLS_OBSERVER = """
window.sc_cls = 0;
new PerformanceObserver(list => {
  for (const entry of list.getEntries()) if (!entry.hadRecentInput) window.sc_cls += entry.value;
}).observe({ type: 'layout-shift', buffered: true });
"""
MEASURE = """() => {
  const section = document.querySelector('[data-state]:not([hidden])');
  const card = section.querySelector('.sc_card');
  const root = document.documentElement;
  const bad = [...section.querySelectorAll('*')]
    .filter(node => node.getClientRects().length && getComputedStyle(node).visibility !== 'hidden')
    .filter(node => { const rect = node.getBoundingClientRect(); return rect.left < -0.5 || rect.right > innerWidth + 0.5; })
    .map(node => `${node.tagName}.${node.className.baseVal ?? node.className}`);
  const box = card.getBoundingClientRect();
  return {
    state: section.dataset.state,
    sideways: root.scrollWidth > root.clientWidth || document.body.scrollWidth > innerWidth,
    cls: window.sc_cls || 0,
    bad,
    anchor: [box.left, box.top + scrollY, box.width, box.height],
    focus_hidden: !!document.activeElement?.closest('section[data-state][hidden]'),
  };
}"""


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


def screens(devices):
    if os.environ.get("UI_MATRIX") != "full":
        return [(f"{width}x{height}", {"viewport": {"width": width, "height": height}}) for width, height in PHONE]
    return (
        [(f"{width}x{height}", {"viewport": {"width": width, "height": height}}) for width, height in SIZES]
        + [(name, devices[name]) for name in DEVICES]
        + [(f"iPhone Duo {width}x{height}", {"viewport": {"width": width, "height": height}, **TOUCH}) for width, height in DUO]
    )


class ScatterChartBrowserTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sync_playwright is None:
            skip_or_fail("Playwright is not installed. Run: pip install -r requirements-dev.txt")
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

    def open(self, state, options=None, width=390, height=844):
        options = options or {"viewport": {"width": width, "height": height}}
        context = self.browser.new_context(color_scheme="light", timezone_id="UTC", **options)
        self.addCleanup(context.close)
        context.add_init_script(CLS_OBSERVER)
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.on("console", lambda message: errors.append(message.text) if message.type == "error" else None)
        self.addCleanup(lambda: self.assertEqual(errors, []))
        page.goto(f"{SKETCH}#{state}")
        wait_for_geist(page)
        page.wait_for_function("() => window.initSketch")
        section = page.locator(f'section[data-state="{state}"]')
        expect(section).to_be_visible()
        self.frames(page)
        page.evaluate("() => { window.sc_cls = 0; }")
        return page, section

    def frames(self, page):
        page.evaluate("() => new Promise(done => requestAnimationFrame(() => requestAnimationFrame(done)))")

    def anchor(self, section):
        return section.locator(".sc_card").evaluate("card => { const box = card.getBoundingClientRect(); return [box.left, box.top + scrollY, box.width, box.height]; }")

    def check(self, page, state, anchor=None):
        self.frames(page)
        seen = page.evaluate(MEASURE)
        self.assertEqual(seen["state"], state)
        self.assertFalse(seen["sideways"], f"The {state} state scrolls sideways.")
        self.assertFalse(seen["focus_hidden"], f"The {state} state keeps focus in a hidden part.")
        self.assertLess(seen["cls"], 0.1, f"The {state} state has a layout shift of {seen['cls']}.")
        self.assertEqual(seen["bad"], [], f"The {state} state has an element outside the screen.")
        if anchor is not None:
            for before, after in zip(anchor, seen["anchor"]):
                self.assertLessEqual(abs(after - before), 1, f"The {state} state moves its block.")

    def hint_text(self, section):
        return " ".join(section.locator("[data-tip]").inner_text().split())

    def test_the_record_has_the_three_states_and_no_transition_file_entries(self):
        page, _ = self.open("chart")
        self.assertEqual(page.evaluate("[...document.querySelectorAll('[data-state]')].map(part => part.dataset.state)"), list(STATES))
        self.assertEqual(json.loads((RECORD / "transitions.json").read_text(encoding="utf-8")), [])

    def test_each_state_stays_without_sideways_scroll_at_phone_tablet_laptop_and_large_screen(self):
        for width, height in ((390, 844), (844, 390), (820, 1180), (1280, 800), (1920, 1080)):
            for state in STATES:
                with self.subTest(width=width, state=state):
                    page, section = self.open(state, width=width, height=height)
                    self.check(page, state, self.anchor(section))

    def test_the_chart_draws_its_dots_key_and_data_table(self):
        page, section = self.open("chart", width=1280, height=800)
        expect(section.get_by_role("heading", name="Portfolio")).to_be_visible()
        expect(section.locator("[data-value]")).to_contain_text("7%")
        expect(section.locator(".sc_change")).to_contain_text("6.2%")
        period = section.get_by_role("combobox", name="Period of Portfolio")
        expect(period).to_be_visible()
        expect(period).to_have_value("Year to date")
        chart = section.get_by_role("group", name="Return against risk score, 10 holdings in 3 sets")
        expect(chart).to_be_visible()
        expect(chart.locator(".sc_point")).to_have_count(10)
        expect(chart.get_by_role("img", name="Stocks: risk score 24, return 5%")).to_be_visible()
        expect(section.locator(".sc_key li")).to_have_text(["Stocks 8%", "Funds 3%", "Crypto 12%"])
        expect(section.locator("table tbody tr")).to_have_count(10)
        expect(section.locator("table caption")).to_have_text("Data")

    def test_the_empty_state_replaces_the_chart_and_keeps_the_period(self):
        page, section = self.open("empty")
        expect(section.locator("[data-value]")).to_have_text("–")
        expect(section.get_by_text("No data yet")).to_be_visible()
        expect(section.get_by_text("Add a transaction to fill this chart.")).to_be_visible()
        expect(section.get_by_role("combobox", name="Period of Portfolio")).to_be_visible()
        expect(section.locator(".sc_point")).to_have_count(0)
        expect(section.locator(".sc_key")).to_have_count(0)
        expect(section.locator(".sc_names")).to_have_count(0)

    def test_the_narrow_state_draws_at_the_column_width_and_keeps_the_period_on_the_right(self):
        page, section = self.open("narrow", width=1920, height=1080)
        screen = section.locator(".sc_screen")
        expect(screen).to_have_class("sc_screen narrow")
        self.assertAlmostEqual(screen.bounding_box()["width"], 390, delta=1)
        chart_svg = section.locator("[data-chart] .sc_svg")
        chart_width = section.locator("[data-chart]").evaluate("chart => chart.clientWidth")
        self.assertAlmostEqual(float(chart_svg.get_attribute("width")), chart_width, delta=0.5)
        expect(section.locator(".sc_point")).to_have_count(10)
        self.assertEqual(section.locator(".sc_point .full").first.get_attribute("r"), "5")
        value_box = section.locator("[data-value]").bounding_box()
        period_box = section.locator("[data-period]").bounding_box()
        self.assertGreater(period_box["x"], value_box["x"])
        self.assertLessEqual(period_box["x"] + period_box["width"], screen.bounding_box()["x"] + screen.bounding_box()["width"] + 1)

    def test_a_dot_shows_its_set_and_two_numbers_with_the_pointer_the_keyboard_and_escape(self):
        page, section = self.open("chart")
        anchor = self.anchor(section)
        tip = section.locator("[data-tip]")
        stocks = section.locator(".sc_point").nth(0)
        crypto = section.locator(".sc_point").nth(8)
        funds = section.locator(".sc_point").nth(5)

        stocks.hover()
        expect(tip).to_be_visible()
        self.assertEqual(self.hint_text(section), "Stocks Return 5% Risk score 24")
        self.check(page, "chart", anchor)

        crypto.hover()
        expect(tip).to_be_visible()
        self.assertEqual(self.hint_text(section), "Crypto Return 14% Risk score 60")
        self.check(page, "chart", anchor)

        page.mouse.move(0, 0)
        expect(tip).to_be_hidden()
        self.check(page, "chart", anchor)

        stocks.hover()
        expect(tip).to_be_visible()
        page.keyboard.press("Escape")
        expect(tip).to_be_hidden()
        self.check(page, "chart", anchor)
        page.mouse.move(0, 0)
        expect(tip).to_be_hidden()

        funds.focus()
        expect(tip).to_be_visible()
        expect(funds).to_be_focused()
        self.assertEqual(self.hint_text(section), "Funds Return 2% Risk score 6")
        self.check(page, "chart", anchor)

        page.keyboard.press("Escape")
        expect(tip).to_be_hidden()
        expect(funds).to_be_focused()
        expect(funds.locator(".ring")).not_to_have_css("stroke", "none")
        expect(stocks.locator(".ring")).to_have_css("stroke", "none")
        self.check(page, "chart", anchor)

        period = section.get_by_role("combobox", name="Period of Portfolio")
        period.focus()
        expect(period).to_be_focused()
        expect(tip).to_be_hidden()
        self.check(page, "chart", anchor)

        funds.focus()
        expect(tip).to_be_visible()
        expect(funds).to_be_focused()
        self.check(page, "chart", anchor)

        page.keyboard.press("Escape")
        expect(tip).to_be_hidden()
        stocks.hover()
        expect(tip).to_be_visible()
        page.mouse.move(0, 0)
        expect(tip).to_be_hidden()
        self.check(page, "chart", anchor)

    def test_a_tap_on_a_dot_shows_its_hint_and_escape_hides_it(self):
        for width, height in PHONE:
            with self.subTest(width=width):
                options = {"viewport": {"width": width, "height": height}, "device_scale_factor": 3, "is_mobile": True, "has_touch": True}
                page, section = self.open("chart", options=options)
                anchor = self.anchor(section)
                tip = section.locator("[data-tip]")
                dot = section.locator(".sc_point").nth(8)
                dot.tap()
                expect(tip).to_be_visible()
                self.assertEqual(self.hint_text(section), "Crypto Return 14% Risk score 60")
                self.check(page, "chart", anchor)
                page.keyboard.press("Escape")
                expect(tip).to_be_hidden()
                self.check(page, "chart", anchor)

    def test_each_interaction_keeps_focus_layout_shift_and_width_steady_on_each_screen(self):
        for name, options in screens(self.playwright.devices):
            with self.subTest(screen=name):
                page, section = self.open("chart", options=options)
                anchor = self.anchor(section)
                tip = section.locator("[data-tip]")
                dot = section.locator(".sc_point").nth(0)
                period = section.get_by_role("combobox", name="Period of Portfolio")
                self.check(page, "chart", anchor)

                if options.get("has_touch"):
                    dot.tap()
                else:
                    dot.hover()
                expect(tip).to_be_visible()
                self.assertEqual(self.hint_text(section), "Stocks Return 5% Risk score 24")
                self.check(page, "chart", anchor)

                page.keyboard.press("Escape")
                expect(tip).to_be_hidden()
                self.check(page, "chart", anchor)

                period.focus()
                expect(period).to_be_focused()
                expect(tip).to_be_hidden()
                self.check(page, "chart", anchor)

                dot.focus()
                expect(dot).to_be_focused()
                expect(tip).to_be_visible()
                self.check(page, "chart", anchor)

                page.keyboard.press("Escape")
                expect(tip).to_be_hidden()
                expect(dot).to_be_focused()
                self.check(page, "chart", anchor)


if __name__ == "__main__":
    unittest.main()
