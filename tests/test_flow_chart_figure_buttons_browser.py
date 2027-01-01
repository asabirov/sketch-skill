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
FOLDER = ROOT / "patterns" / "analytics" / "flow-chart"
SKETCH = (FOLDER / "sketch-figure-buttons.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"
PHONE = [
    ("phone 390x844", {"viewport": {"width": 390, "height": 844}}),
    ("phone landscape 844x390", {"viewport": {"width": 844, "height": 390}}),
]
SIZES = ["820x1180", "1280x800", "1920x1080", "360x800", "466x678", "984x1016", "1536x864", "2560x1440"]
DEVICES = ["Galaxy Z Fold 7", "Galaxy Z Fold 7 Cover", "Galaxy Z Flip 7", "Galaxy Z Flip 7 Cover"]
DUO = [(f"iPhone Duo {w}x{h}", {"viewport": {"width": w, "height": h}, "device_scale_factor": 3, "is_mobile": True, "has_touch": True}) for w, h in ((466, 678), (890, 626))]
SHIFTS = """
window.__shift = 0;
window.__ready = 0;
new PerformanceObserver(list => { for (const entry of list.getEntries()) if (!entry.hadRecentInput && entry.startTime > window.__ready) window.__shift += entry.value; })
  .observe({type: 'layout-shift', buffered: true});
"""


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class FlowChartFigureButtonsBrowserTest(unittest.TestCase):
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

    def targets(self):
        targets = list(PHONE)
        if os.environ.get("UI_FULL") == "1":
            targets += [(size, {"viewport": dict(zip(("width", "height"), map(int, size.split("x"))))}) for size in SIZES]
            targets += [(name, self.playwright.devices[name]) for name in DEVICES]
            targets += DUO
        return targets

    def open(self, state, options):
        context = self.browser.new_context(**options, reduced_motion="reduce", timezone_id="UTC")
        self.addCleanup(context.close)
        context.add_init_script(SHIFTS)
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        self.errors = []
        page.on("pageerror", lambda error: self.errors.append(str(error)))
        page.goto(f"{SKETCH}#{state}")
        wait_for_geist(page)
        section = page.locator(f'section[data-state="{state}"]')
        expect(section).to_be_visible()
        # Why: under load, the observer can report a shift of the page load after this point. The start time of the entry tells the two apart.
        page.evaluate("() => new Promise(done => requestAnimationFrame(() => requestAnimationFrame(() => { window.__ready = performance.now(); window.__shift = 0; done(); })))")
        self.assert_steady(page)
        return page, section

    def assert_steady(self, page):
        facts = page.evaluate(
            """() => ({
                sideways: document.documentElement.scrollWidth - innerWidth,
                shift: window.__shift,
                fixed: [...document.querySelectorAll('*')]
                    .filter(el => getComputedStyle(el).position === 'fixed' && el.getClientRects().length)
                    .map(el => {
                        const box = el.getBoundingClientRect();
                        return {left: box.left, right: box.right, top: box.top, bottom: box.bottom, width: innerWidth, height: innerHeight};
                    }),
            })"""
        )
        self.assertEqual(facts["sideways"], 0)
        self.assertLess(facts["shift"], 0.1)
        for box in facts["fixed"]:
            self.assertGreaterEqual(box["left"], -0.5)
            self.assertLessEqual(box["right"], box["width"] + 0.5)
            self.assertGreaterEqual(box["top"], -0.5)
            self.assertLessEqual(box["bottom"], box["height"] + 0.5)
        self.assertEqual(self.errors, [])

    def press(self, page, key):
        page.keyboard.press(key)
        self.assert_steady(page)

    def click(self, page, locator):
        locator.click()
        self.assert_steady(page)

    def figure(self, section, name):
        return section.get_by_role("button", name=re.compile(name, re.IGNORECASE))

    def chart(self, section):
        return section.get_by_role("group", name=re.compile("^Flows of money"))

    def test_base_state_click_and_keyboard_navigation(self):
        for name, options in self.targets():
            with self.subTest(target=name):
                self.run_base_state_click_and_keyboard_navigation(options)

    def run_base_state_click_and_keyboard_navigation(self, options):
        page, section = self.open("figure-buttons", options)
        expect(self.chart(section)).to_be_visible()
        for name in ("Open positions", "Assets under management", "Hedged"):
            expect(self.figure(section, name)).to_be_enabled()
        self.press(page, "Tab")
        first = section.get_by_role("img", name="Inflow to Equities, $78,000")
        expect(first).to_be_focused()
        tip = section.locator(".fb_tip")
        expect(tip).to_be_visible()
        expect(tip.locator("span")).to_have_text("Inflow \u2192 Equities")
        expect(tip.locator("b")).to_have_text("$78,000")
        expect(section.locator("[data-ring] path")).to_have_count(2)
        expect(section.locator("path.band.on")).to_have_count(1)
        self.press(page, "ArrowRight")
        second = section.get_by_role("img", name="Inflow to Bonds, $46,000")
        expect(second).to_be_focused()
        expect(tip.locator("span")).to_have_text("Inflow \u2192 Bonds")
        self.press(page, "End")
        last = section.get_by_role("img", name="Cash to Reserve, $15,000")
        expect(last).to_be_focused()
        expect(tip.locator("b")).to_have_text("$15,000")
        self.press(page, "Home")
        expect(first).to_be_focused()
        self.press(page, "Escape")
        expect(tip).to_be_hidden()
        expect(section.locator("path.band.on")).to_have_count(0)
        expect(first).to_be_focused()
        positions = self.figure(section, "Open positions")
        self.click(page, positions)
        expect(positions).to_have_attribute("aria-pressed", "true")
        expect(self.figure(section, "Assets under management")).to_have_attribute("aria-pressed", "false")
        expect(page.get_by_role("status")).to_have_text("Open positions selected (sample)")
        expect(positions).to_be_focused()
        self.press(page, "Space")
        expect(positions).to_have_attribute("aria-pressed", "false")
        self.assert_steady(page)

    def test_tooltip_state_click_highlight_and_escape(self):
        for name, options in self.targets():
            with self.subTest(target=name):
                self.run_tooltip_state_click_highlight_and_escape(options)

    def run_tooltip_state_click_highlight_and_escape(self, options):
        page, section = self.open("figure-buttons-tooltip", options)
        tip = section.locator(".fb_tip")
        expect(tip).to_be_visible()
        expect(tip.locator("span")).to_have_text("Inflow \u2192 Equities")
        expect(tip.locator("b")).to_have_text("$78,000")
        first = section.get_by_role("img", name="Inflow to Equities, $78,000")
        expect(first).to_have_class(re.compile(r"\bon\b"))
        self.assertEqual(section.get_by_role("img", name="Inflow to Bonds, $46,000").evaluate("band => getComputedStyle(band).fillOpacity"), "0.03")
        band = section.get_by_role("img", name="Equities to Growth, $52,000")
        self.click(page, band)
        expect(tip.locator("span")).to_have_text("Equities \u2192 Growth")
        expect(tip.locator("b")).to_have_text("$52,000")
        expect(section.locator("path.band.on")).to_have_count(1)
        expect(band).to_have_class(re.compile(r"\bon\b"))
        expect(section.locator("[data-ring] path")).to_have_count(0)
        self.assertEqual(band.evaluate("band => getComputedStyle(band).outlineStyle"), "none")
        self.assertGreater(float(band.evaluate("band => getComputedStyle(band).fillOpacity")), 0.2)
        page.mouse.move(0, 0)
        self.assert_steady(page)
        expect(tip).to_be_visible()
        self.press(page, "ArrowRight")
        next_band = section.get_by_role("img", name="Equities to Income, $26,000")
        expect(next_band).to_be_focused()
        expect(tip.locator("span")).to_have_text("Equities \u2192 Income")
        self.press(page, "Escape")
        expect(tip).to_be_hidden()
        expect(next_band).to_be_focused()
        self.assert_steady(page)

    def test_focus_state_shows_the_band_outline_on_tab(self):
        for name, options in self.targets():
            with self.subTest(target=name):
                self.run_focus_state_shows_the_band_outline_on_tab(options)

    def run_focus_state_shows_the_band_outline_on_tab(self, options):
        page, section = self.open("figure-buttons-focus", options)
        tip = section.locator(".fb_tip")
        expect(section.locator("[data-ring] path")).to_have_count(2)
        expect(tip.locator("span")).to_have_text("Inflow \u2192 Equities")
        outlines = section.locator(".fb_stat").evaluate_all("buttons => buttons.map(button => getComputedStyle(button).outlineStyle)")
        self.assertEqual(outlines, ["none", "none", "none"])
        self.press(page, "Tab")
        first = section.get_by_role("img", name="Inflow to Equities, $78,000")
        expect(first).to_be_focused()
        expect(section.locator("[data-ring] path")).to_have_count(2)
        expect(section.locator("path.band.on")).to_have_count(1)
        self.press(page, "ArrowRight")
        second = section.get_by_role("img", name="Inflow to Bonds, $46,000")
        expect(second).to_be_focused()
        expect(section.locator("[data-ring] path")).to_have_count(2)
        expect(tip.locator("span")).to_have_text("Inflow \u2192 Bonds")
        self.press(page, "Escape")
        expect(tip).to_be_hidden()
        expect(second).to_be_focused()
        self.assert_steady(page)

    def test_empty_state_resets_period_and_moves_focus(self):
        for name, options in self.targets():
            with self.subTest(target=name):
                self.run_empty_state_resets_period_and_moves_focus(options)

    def run_empty_state_resets_period_and_moves_focus(self, options):
        page, section = self.open("figure-buttons-empty", options)
        panel = section.locator(".fb_panel")
        expect(panel).to_contain_text("No flows in this quarter")
        expect(panel).to_contain_text("No money moved between these holdings from 1 July to today.")
        expect(section.locator(".fb_stat:disabled")).to_have_count(3)
        expect(section.locator(".fb_stat b")).to_have_text(["\u2013", "\u2013", "\u2013"])
        reset = panel.get_by_role("button", name="Reset period")
        self.press(page, "Tab")
        expect(reset).to_be_focused()
        self.press(page, "Enter")
        expect(section.get_by_role("status", name="Loading flows")).to_be_visible()
        first = self.figure(section, "Open positions")
        expect(first).to_be_focused()
        expect(first).to_be_enabled()
        expect(first.locator("b")).to_have_text("204")
        expect(section.locator(".fb_top span")).to_have_text("Last 12 months")
        expect(self.chart(section)).to_be_visible()
        self.assert_steady(page)

    def test_error_state_retries_and_moves_focus(self):
        for name, options in self.targets():
            with self.subTest(target=name):
                self.run_error_state_retries_and_moves_focus(options)

    def run_error_state_retries_and_moves_focus(self, options):
        page, section = self.open("figure-buttons-error", options)
        alert = section.get_by_role("alert")
        expect(alert).to_contain_text("Flows could not load")
        expect(alert).to_contain_text("Your period, Quarter to date, is kept.")
        expect(section.locator(".fb_stat:disabled")).to_have_count(3)
        expect(section.locator(".fb_stat b")).to_have_text(["\u2013", "\u2013", "\u2013"])
        retry = alert.get_by_role("button", name="Try again")
        self.press(page, "Tab")
        expect(retry).to_be_focused()
        self.press(page, "Enter")
        expect(section.get_by_role("status", name="Loading flows")).to_be_visible()
        first = self.figure(section, "Open positions")
        expect(first).to_be_focused()
        expect(first).to_be_enabled()
        expect(section.locator(".fb_top span")).to_have_text("Quarter to date")
        expect(self.chart(section)).to_be_visible()
        self.assert_steady(page)

    def test_narrow_state_keeps_labels_press_area_and_focus_outline_whole(self):
        for name, options in self.targets():
            with self.subTest(target=name):
                self.run_narrow_state_keeps_labels_press_area_and_focus_outline_whole(options)

    def run_narrow_state_keeps_labels_press_area_and_focus_outline_whole(self, options):
        page, section = self.open("figure-buttons-narrow", options)
        screen = section.locator(".fb_screen")
        card = section.locator(".fb_card")
        expect(screen).to_have_class(re.compile(r"\bnarrow\b"))
        widths = section.locator("rect.node").evaluate_all("nodes => [...new Set(nodes.map(node => node.getAttribute('width')))]")
        self.assertEqual(widths, ["72"])
        self.assertEqual(section.locator(".fb_plot svg").get_attribute("height"), "344")
        whitespace = section.locator(".fb_stat span").evaluate_all("labels => labels.map(label => getComputedStyle(label).whiteSpace)")
        self.assertEqual(whitespace, ["normal", "normal", "normal"])
        tops = section.locator(".fb_stat b").evaluate_all("numbers => numbers.map(number => Math.round(number.getBoundingClientRect().top))")
        self.assertEqual(len(set(tops)), 1)
        screen_box, card_box = screen.bounding_box(), card.bounding_box()
        self.assertAlmostEqual(card_box["x"] - screen_box["x"], 12, delta=1)
        self.assertAlmostEqual(screen_box["x"] + screen_box["width"] - (card_box["x"] + card_box["width"]), 12, delta=1)
        self.press(page, "Tab")
        self.press(page, "Tab")
        first = self.figure(section, "Open positions")
        expect(first).to_be_focused()
        self.press(page, "Enter")
        expect(first).to_have_attribute("aria-pressed", "true")
        outline = first.evaluate(
            """button => {
                const box = button.getBoundingClientRect(), style = getComputedStyle(button);
                const reach = parseFloat(style.outlineOffset) + parseFloat(style.outlineWidth);
                return {style: style.outlineStyle, left: box.left - reach, right: box.right + reach, width: innerWidth};
            }"""
        )
        self.assertEqual(outline["style"], "solid")
        self.assertGreaterEqual(outline["left"], 0)
        self.assertLessEqual(outline["right"], outline["width"])
        self.assert_steady(page)

    def test_many_items_state_toggles_small_destinations_with_keyboard(self):
        for name, options in self.targets():
            with self.subTest(target=name):
                self.run_many_items_state_toggles_small_destinations_with_keyboard(options)

    def run_many_items_state_toggles_small_destinations_with_keyboard(self, options):
        page, section = self.open("figure-buttons-many-items", options)
        plot = section.locator(".fb_plot")
        table = section.get_by_role("table", name="Flows of the period").locator("tbody")
        expect(plot).to_contain_text("Other")
        expect(plot).to_contain_text("$11,000")
        expect(plot).to_contain_text("4 items")
        expect(table.locator("tr")).to_have_count(15)
        expect(table).to_contain_text("Other")
        expect(table).not_to_contain_text("Fees")
        expect(section.locator("rect.node")).to_have_count(8)
        button = section.get_by_role("button", name=re.compile("destinations"))
        expect(button).to_have_text("Show the 4 destinations in Other")
        height = int(section.locator(".fb_plot svg").get_attribute("height"))
        self.press(page, "Tab")
        self.press(page, "Tab")
        expect(button).to_be_focused()
        self.press(page, "Enter")
        expect(button).to_have_text("Group small destinations under Other")
        expect(button).to_be_focused()
        expect(table.locator("tr")).to_have_count(24)
        for name in ("Fees", "Tax", "Travel", "Gifts"):
            expect(plot).to_contain_text(name)
            expect(table).to_contain_text(name)
        expect(table).not_to_contain_text("Other")
        expect(section.locator("rect.node")).to_have_count(11)
        self.assertGreater(int(section.locator(".fb_plot svg").get_attribute("height")), height)
        self.press(page, "Enter")
        expect(button).to_have_text("Show the 4 destinations in Other")
        expect(button).to_be_focused()
        expect(plot).to_contain_text("Other")
        expect(table.locator("tr")).to_have_count(15)
        expect(table).to_contain_text("Other")
        expect(table).not_to_contain_text("Fees")
        expect(section.locator("rect.node")).to_have_count(8)
        self.assert_steady(page)


if __name__ == "__main__":
    unittest.main()
