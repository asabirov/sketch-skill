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
from design_evidence import SIZES, assert_design, capture_hover_pressed

ROOT = pathlib.Path(__file__).parents[1]
FOLDER = ROOT / "patterns" / "analytics" / "flow-chart"
SKETCH = (FOLDER / "sketch-figure-buttons.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"
PHONE = [
    ("phone 390x844", {"viewport": {"width": 390, "height": 844}}),
    ("phone landscape 844x390", {"viewport": {"width": 844, "height": 390}}),
]
SIZES_FULL = ["820x1180", "1280x800", "1920x1080", "360x800", "466x678", "984x1016", "1536x864", "2560x1440"]
DEVICES = ["Galaxy Z Fold 7", "Galaxy Z Fold 7 Cover", "Galaxy Z Flip 7", "Galaxy Z Flip 7 Cover"]
DUO = [(f"iPhone Duo {w}x{h}", {"viewport": {"width": w, "height": h}, "device_scale_factor": 3, "is_mobile": True, "has_touch": True}) for w, h in ((466, 678), (890, 626))]
STATES = (
    "figure-buttons", "figure-buttons-tooltip", "figure-buttons-pressed",
    "figure-buttons-empty", "figure-buttons-error", "figure-buttons-loading",
    "figure-buttons-narrow", "figure-buttons-focus", "figure-buttons-many-items",
    "figure-buttons-long-values",
)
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
            targets += [(size, {"viewport": dict(zip(("width", "height"), map(int, size.split("x"))))}) for size in SIZES_FULL]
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
        return section.get_by_role("button", name=re.compile("^" + re.escape(name) + r"( \$|$)", re.IGNORECASE))

    def focus_page(self, page):
        page.mouse.click(1, 1)

    def chart(self, section):
        return section.get_by_role("group", name=re.compile("^Flows of money"))

    def table_rows(self, section):
        return section.evaluate("""section => [...section.querySelectorAll('table.sketch-chart-data tbody tr')].map(row =>
            [...row.children].map(cell => cell.textContent.trim()))""")

    def test_no_state_shows_a_period_text_or_a_toast(self):
        for state in STATES:
            with self.subTest(state=state):
                page, section = self.open(state, PHONE[0][1])
                title = section.get_by_role("heading", name="Where the fund flows")
                expect(title).to_be_visible()
                self.assertTrue(title.evaluate("el => el.parentElement.firstElementChild === el && el.nextElementSibling.tagName !== 'SPAN'"))
                text = section.inner_text()
                for gone in ("Quarter to date", "Last 12 months", "1 July"):
                    self.assertNotIn(gone, text)
                expect(section.locator(".fb_top")).to_have_count(0)
        page, section = self.open("figure-buttons", PHONE[0][1])
        self.figure(section, "Open positions").click()
        expect(self.figure(section, "Open positions")).to_have_attribute("aria-pressed", "true")
        expect(page.locator(".sketch-toast")).to_have_count(0)

    def test_base_state_click_and_keyboard_navigation(self):
        for name, options in self.targets():
            with self.subTest(target=name):
                self.run_base_state_click_and_keyboard_navigation(options)

    def run_base_state_click_and_keyboard_navigation(self, options):
        page, section = self.open("figure-buttons", options)
        expect(self.chart(section)).to_be_visible()
        for name, value in (("Open positions", "$124,000"), ("Income and reserve", "$87,000")):
            button = self.figure(section, name)
            expect(button).to_be_enabled()
            expect(button.locator("b")).to_have_text(value)
        expect(section.locator(".fb_stat span")).to_have_text(["Open positions", "Income and reserve"])
        line_count = """elements => elements.map(el => {
            const range = document.createRange();
            range.selectNodeContents(el);
            return new Set([...range.getClientRects()].map(r => Math.round(r.top))).size;
        })"""
        self.assertEqual(section.locator(".fb_stat span").evaluate_all(line_count), [1, 1])
        label_tops = section.locator(".fb_stat span").evaluate_all("labels => labels.map(label => Math.round(label.getBoundingClientRect().top))")
        self.assertEqual(len(set(label_tops)), 1)
        self.focus_page(page)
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
        expect(self.figure(section, "Income and reserve")).to_have_attribute("aria-pressed", "false")
        expect(positions).to_be_focused()
        expect(section.locator(".fb_plot")).to_have_class(re.compile(r"\bpick\b"))
        expect(section.locator(".band.fig")).to_have_count(2)
        self.press(page, "Space")
        expect(positions).to_have_attribute("aria-pressed", "false")
        expect(section.locator(".fb_plot")).not_to_have_class(re.compile(r"\bpick\b"))
        expect(section.locator(".band.fig")).to_have_count(0)
        self.assert_steady(page)

    def test_figure_buttons_cover_at_least_two_boxes_and_equal_the_sum_of_their_boxes(self):
        def parse(amount):
            return int(amount.replace("$", "").replace(",", ""))
        page, section = self.open("figure-buttons", self.targets()[0][1])
        rows = self.table_rows(section)
        into = {}
        for a, b, v in rows:
            into[b] = into.get(b, 0) + parse(v)
        expect(section.locator(".fb_stat")).to_have_count(2)
        cases = (
            ("Open positions", ("Equities", "Bonds"), lambda a, b: a == "Inflow" and b in ("Equities", "Bonds"), 2),
            ("Income and reserve", ("Income", "Reserve"), lambda a, b: b in ("Income", "Reserve"), 4),
        )
        for name, boxes, match, bands in cases:
            self.assertGreaterEqual(len(boxes), 2)
            expected = sum(into[box] for box in boxes)
            shown = parse(self.figure(section, name).locator("b").inner_text())
            self.assertEqual(shown, expected)
            self.assertEqual(sum(parse(v) for a, b, v in rows if match(a, b)), expected)
            button = self.figure(section, name)
            self.click(page, button)
            expect(button).to_have_attribute("aria-pressed", "true")
            expect(section.locator(".band.fig")).to_have_count(bands)
            pale = section.locator(".band:not(.fig)").evaluate_all("bands => bands.map(band => parseFloat(getComputedStyle(band).fillOpacity))")
            self.assertTrue(all(abs(opacity - 0.03) < 0.01 for opacity in pale))
            self.click(page, button)
            expect(button).to_have_attribute("aria-pressed", "false")
            expect(section.locator(".band.fig")).to_have_count(0)

        for expanded in (False, True):
            with self.subTest(expanded=expanded):
                page, section = self.open("figure-buttons-many-items", self.targets()[0][1])
                if expanded:
                    section.get_by_role("button", name="Expand Other").click()
                    expect(section.get_by_role("button", name="Group small")).to_be_visible()
                boxes = dict(section.locator("rect.node").evaluate_all("""nodes => nodes.map(rect => {
                    const nameText = rect.nextElementSibling;
                    const lines = [...nameText.querySelectorAll('tspan')];
                    const name = lines.length ? lines.map(line => line.textContent).join(' ') : nameText.textContent;
                    return [name.trim(), nameText.nextElementSibling.textContent.trim()];
                })"""))
                for name, covered in (("Open positions", ("Equities", "Bonds")), ("Income and reserve", ("Income", "Reserve"))):
                    expected = sum(parse(boxes[box]) for box in covered)
                    shown = parse(self.figure(section, name).locator("b").inner_text())
                    self.assertEqual(shown, expected, f"{name} expanded={expanded}: figure {shown}, boxes {boxes}")

    def test_pressed_state_counts_the_bands_of_its_figure(self):
        page, section = self.open("figure-buttons-pressed", self.targets()[0][1])
        positions = self.figure(section, "Open positions")
        expect(positions).to_have_attribute("aria-pressed", "true")
        expect(self.figure(section, "Income and reserve")).to_have_attribute("aria-pressed", "false")
        expect(section.locator(".fb_plot")).to_have_class(re.compile(r"\bpick\b"))
        expect(section.locator(".band.fig")).to_have_count(2)
        expect(section.locator(".band:not(.fig)")).to_have_count(7)
        pale = section.locator(".band:not(.fig)").evaluate_all("bands => bands.map(band => parseFloat(getComputedStyle(band).fillOpacity))")
        self.assertTrue(all(abs(opacity - 0.03) < 0.01 for opacity in pale))
        self.click(page, positions)
        expect(positions).to_have_attribute("aria-pressed", "false")
        expect(section.locator(".band.fig")).to_have_count(0)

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
        self.assertEqual(outlines, ["none", "none"])
        self.focus_page(page)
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

    def test_empty_state_names_the_result_and_has_no_period_button(self):
        for name, options in self.targets():
            with self.subTest(target=name):
                self.run_empty_state_names_the_result_and_has_no_period_button(options)

    def run_empty_state_names_the_result_and_has_no_period_button(self, options):
        page, section = self.open("figure-buttons-empty", options)
        panel = section.locator(".fb_panel")
        expect(panel).to_contain_text("No flows yet")
        expect(panel).not_to_contain_text("No money moved between these holdings from 1 July to today.")
        expect(section.locator(".fb_stats")).to_have_count(0)
        expect(section.locator(".fb_stat")).to_have_count(0)
        expect(section.get_by_role("button", name=re.compile("Show last|Reset"))).to_have_count(0)
        expect(section.locator("button:enabled")).to_have_count(0)
        expect(section.locator(".fb_plot")).to_have_count(0)
        self.focus_page(page)
        self.press(page, "Tab")
        self.assertFalse(section.evaluate("section => section.contains(document.activeElement)"))
        self.assert_steady(page)

    def test_error_state_has_one_line_soft_retry_and_moves_focus(self):
        for name, options in self.targets():
            with self.subTest(target=name):
                self.run_error_state_has_one_line_soft_retry_and_moves_focus(options)

    def run_error_state_has_one_line_soft_retry_and_moves_focus(self, options):
        page, section = self.open("figure-buttons-error", options)
        alert = section.get_by_role("alert")
        expect(alert.locator("b")).to_have_text("Could not load")
        expect(alert.locator("p")).to_have_count(0)
        expect(section.locator(".fb_stats")).to_have_count(0)
        expect(section.locator(".fb_stat")).to_have_count(0)
        retry = alert.get_by_role("button", name="Try again")
        self.assertIn("soft", retry.get_attribute("class"))
        self.focus_page(page)
        self.press(page, "Tab")
        expect(retry).to_be_focused()
        self.press(page, "Enter")
        expect(section.get_by_role("status", name="Loading flows")).to_be_visible()
        first = self.figure(section, "Open positions")
        expect(first).to_be_focused()
        expect(first).to_be_enabled()
        expect(self.chart(section)).to_be_visible()
        self.assert_steady(page)

    def test_empty_and_error_panels_center_their_message_and_button(self):
        for state in ("figure-buttons-empty", "figure-buttons-error"):
            for width, height in ((390, 844), (820, 1180), (1280, 800)):
                with self.subTest(state=state, width=width):
                    _, section = self.open(state, {"viewport": {"width": width, "height": height}})
                    panel = section.locator(".fb_panel")
                    panel_box = panel.bounding_box()
                    group = panel.evaluate("""panel => {
                        const parts = [...panel.children].map(el => el.getBoundingClientRect());
                        return [Math.min(...parts.map(r => r.left)), Math.max(...parts.map(r => r.right)),
                            Math.min(...parts.map(r => r.top)), Math.max(...parts.map(r => r.bottom))];
                    }""")
                    self.assertAlmostEqual((group[0] + group[1]) / 2, panel_box["x"] + panel_box["width"] / 2, delta=1.5)
                    self.assertAlmostEqual((group[2] + group[3]) / 2, panel_box["y"] + panel_box["height"] / 2, delta=1.5)

    def test_all_boxes_have_the_same_fill_and_loading_columns_sit_on_the_box_columns(self):
        for width, height in SIZES:
            with self.subTest(width=width):
                page, section = self.open("figure-buttons", {"viewport": {"width": width, "height": height}})
                fills = section.locator("rect.node").evaluate_all("nodes => nodes.map(node => getComputedStyle(node).fill)")
                self.assertEqual(len(fills), 7)
                self.assertEqual(len(set(fills)), 1)
                columns = section.locator("rect.node").evaluate_all("""nodes => {
                    const seen = new Map();
                    nodes.forEach(node => {
                        const r = node.getBoundingClientRect();
                        seen.set(Math.round(r.left), Math.round(r.width));
                    });
                    return [...seen.entries()].sort((a, b) => a[0] - b[0]);
                }""")
                page, loading = self.open("figure-buttons-loading", {"viewport": {"width": width, "height": height}})
                blocks = loading.locator(".fb_wait > div").evaluate_all("""blocks => blocks.map(block => {
                    const r = block.getBoundingClientRect();
                    return [Math.round(r.left), Math.round(r.width)];
                }).sort((a, b) => a[0] - b[0])""")
                self.assertEqual(blocks, columns)

    def test_loading_state_shows_the_chart_shape_with_no_enabled_control(self):
        for name, options in self.targets():
            with self.subTest(target=name):
                page, section = self.open("figure-buttons-loading", options)
                status = section.get_by_role("status", name="Loading flows")
                expect(status).to_be_visible()
                expect(status.locator(".sketch-skeleton")).to_have_count(7)
                expect(status).to_have_class(re.compile(r"\bsketch-pulse\b"))
                expect(section.locator(".fb_stat:disabled")).to_have_count(2)
                expect(section.locator(".fb_stat b")).to_have_text(["\u2013", "\u2013"])
                expect(section.locator(".fb_plot")).to_have_count(0)
                expect(section.locator("button:enabled, [tabindex='0']")).to_have_count(0)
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
        self.assertEqual(whitespace, ["nowrap", "nowrap"])
        expect(section.locator(".fb_stat span")).to_have_text(["Open positions", "Income and reserve"])
        tops = section.locator(".fb_stat b").evaluate_all("numbers => numbers.map(number => Math.round(number.getBoundingClientRect().top))")
        self.assertEqual(len(set(tops)), 1)
        screen_box, card_box = screen.bounding_box(), card.bounding_box()
        self.assertAlmostEqual(card_box["x"] - screen_box["x"], 12, delta=1)
        self.assertAlmostEqual(screen_box["x"] + screen_box["width"] - (card_box["x"] + card_box["width"]), 12, delta=1)
        self.focus_page(page)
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
        button = section.locator("[data-more]")
        expect(button).to_have_text("Expand Other")
        height = int(section.locator(".fb_plot svg").get_attribute("height"))
        self.focus_page(page)
        self.press(page, "Tab")
        self.press(page, "Tab")
        expect(button).to_be_focused()
        self.press(page, "Enter")
        expect(button).to_have_text("Group small")
        expect(button).to_be_focused()
        expect(table.locator("tr")).to_have_count(24)
        for name in ("Fees", "Tax", "Travel", "Gifts"):
            expect(plot).to_contain_text(name)
            expect(table).to_contain_text(name)
        expect(table).not_to_contain_text("Other")
        expect(section.locator("rect.node")).to_have_count(11)
        self.assertGreater(int(section.locator(".fb_plot svg").get_attribute("height")), height)
        self.press(page, "Enter")
        expect(button).to_have_text("Expand Other")
        expect(button).to_be_focused()
        expect(plot).to_contain_text("Other")
        expect(table.locator("tr")).to_have_count(15)
        expect(table).to_contain_text("Other")
        expect(table).not_to_contain_text("Fees")
        expect(section.locator("rect.node")).to_have_count(8)
        self.assert_steady(page)

    def test_tap_on_a_box_lists_its_flows_in_the_hint_row(self):
        options = {"viewport": {"width": 390, "height": 844}, "has_touch": True, "is_mobile": True}
        page, section = self.open("figure-buttons", options)
        tip = section.locator(".fb_tip")
        before = float(section.locator(".fb_plot svg").get_attribute("height"))
        bonds = section.locator('rect.node[data-node="bo"]')
        bonds.tap()
        expect(tip).to_be_visible()
        expect(tip).to_have_class(re.compile(r"\blist\b"))
        expect(tip.locator(".fb_flow")).to_have_count(3)
        expect(tip).to_contain_text("Inflow \u2192 Bonds $46,000")
        expect(tip).to_contain_text("Bonds \u2192 Income $19,000")
        expect(tip).to_contain_text("Bonds \u2192 Reserve $27,000")
        self.assertGreater(float(section.locator(".fb_plot svg").get_attribute("height")), before)
        wrap = section.locator(".fb_wrap").bounding_box()
        tip_box = tip.bounding_box()
        self.assertGreaterEqual(tip_box["x"], wrap["x"] - 1)
        self.assertLessEqual(tip_box["x"] + tip_box["width"], wrap["x"] + wrap["width"] + 1)
        bonds.tap()
        expect(tip).to_be_hidden()
        self.assertAlmostEqual(float(section.locator(".fb_plot svg").get_attribute("height")), before, delta=1)
        bonds.tap()
        expect(tip).to_be_visible()
        section.get_by_role("heading", name="Where the fund flows").tap()
        expect(tip).to_be_hidden()
        self.assertAlmostEqual(float(section.locator(".fb_plot svg").get_attribute("height")), before, delta=1)
        self.assert_steady(page)

    def test_a_figure_press_clears_a_box_hint_and_redraws_the_chart(self):
        page, section = self.open("figure-buttons", {"viewport": {"width": 390, "height": 844}})
        tip = section.locator(".fb_tip")
        base_height = float(section.locator(".fb_plot svg").get_attribute("height"))
        self.click(page, section.locator('rect.node[data-node="bo"]'))
        expect(tip).to_be_visible()
        expect(tip).to_have_class(re.compile(r"\blist\b"))
        self.assertGreater(float(section.locator(".fb_plot svg").get_attribute("height")), base_height)
        positions = self.figure(section, "Open positions")
        self.click(page, positions)
        expect(positions).to_have_attribute("aria-pressed", "true")
        expect(tip).to_be_hidden()
        self.assertAlmostEqual(float(section.locator(".fb_plot svg").get_attribute("height")), base_height, delta=1)
        page.set_viewport_size({"width": 400, "height": 844})
        expect(tip).to_be_hidden()
        self.assertAlmostEqual(float(section.locator(".fb_plot svg").get_attribute("height")), base_height, delta=1)
        self.assert_steady(page)

    def test_pages_do_not_scroll_sideways_at_320_px(self):
        for state in STATES:
            with self.subTest(state=state):
                page, _ = self.open(state, {"viewport": {"width": 320, "height": 800}})
                self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), 320)

    def test_long_values_state_wraps_box_names_and_fits_every_width(self):
        for width, height in SIZES:
            with self.subTest(width=width):
                page, section = self.open("figure-buttons-long-values", {"viewport": {"width": width, "height": height}})
                expect(section.locator(".fb_stat b")).to_have_text(["$960,000", "$676,000"])
                line_count = """elements => elements.map(el => {
                    const range = document.createRange();
                    range.selectNodeContents(el);
                    return new Set([...range.getClientRects()].map(r => Math.round(r.top))).size;
                })"""
                self.assertEqual(section.locator(".fb_stat b").evaluate_all(line_count), [1, 1])
                names = section.locator(".fb_plot text").evaluate_all("""texts => texts.map(text => {
                    const lines = [...text.querySelectorAll('tspan')];
                    return lines.length ? lines.map(line => line.textContent).join(' ') : text.textContent;
                }).join(' | ')""")
                for name in ("Inflow from investors", "Global equities", "Fixed income", "Cash reserves",
                             "Long-term growth", "Income funds", "Reserve account"):
                    self.assertIn(name, names)
                fits = section.evaluate("""section => {
                    const nodes = [...section.querySelectorAll('rect.node')].map(rect => ({
                        x: Number(rect.getAttribute('x')), y: Number(rect.getAttribute('y')),
                        w: Number(rect.getAttribute('width')), h: Number(rect.getAttribute('height')),
                    }));
                    const text = [...section.querySelectorAll('.fb_plot text')].map(el => {
                        const box = el.getBBox(), cx = box.x + box.width / 2, cy = box.y + box.height / 2;
                        const node = nodes.find(n => cx >= n.x - 1 && cx <= n.x + n.w + 1 && cy >= n.y - 1 && cy <= n.y + n.h + 1);
                        return {text: el.textContent, box: [box.x, box.y, box.x + box.width, box.y + box.height], node};
                    });
                    return text.filter(item => item.node && (
                        item.box[0] < item.node.x - 1 || item.box[2] > item.node.x + item.node.w + 1 ||
                        item.box[1] < item.node.y - 1 || item.box[3] > item.node.y + item.node.h + 1
                    )).map(item => item.text);
                }""")
                self.assertEqual(fits, [])
                self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), width)

    def test_design_evidence_at_three_sizes(self):
        def reopen(page, section, state):
            page.goto(f"{SKETCH}#{state}")
            page.reload()
            wait_for_geist(page)
            expect(section).to_be_visible()

        for width, height in SIZES:
            for state in STATES:
                with self.subTest(width=width, state=state):
                    page, section = self.open(state, {"viewport": {"width": width, "height": height}})
                    if state == "figure-buttons-pressed":
                        band_selector = ".band.fig"
                    elif state in ("figure-buttons-tooltip", "figure-buttons-focus"):
                        band_selector = ".band.on"
                    else:
                        band_selector = ".band"
                    assert_design(
                        self, page, "flow-chart-figure-buttons", state, width, height,
                        graphics=[
                            {"name": "band edge", "selector": band_selector, "prop": "stroke"},
                            {"name": "box edge", "selector": "rect.node", "prop": "stroke"},
                        ],
                        target_selectors=["rect.node"],
                    )
                    if os.environ.get("EVIDENCE_DIR"):
                        if state == "figure-buttons":
                            reopen(page, section, state)
                            capture_hover_pressed(page, self.figure(section, "Open positions"), "flow-chart-figure-buttons", "figure", width, height)
                            reopen(page, section, state)
                            capture_hover_pressed(page, section.locator("path.band").first, "flow-chart-figure-buttons", "band", width, height)
                            reopen(page, section, state)
                            capture_hover_pressed(page, section.locator("rect.node").first, "flow-chart-figure-buttons", "node", width, height)
                        if state == "figure-buttons-error":
                            capture_hover_pressed(page, section.get_by_role("button", name="Try again"), "flow-chart-figure-buttons", "try-again", width, height)
                        if state == "figure-buttons-many-items":
                            capture_hover_pressed(page, section.get_by_role("button", name="Expand Other"), "flow-chart-figure-buttons", "expand-other", width, height)
                            reopen(page, section, state)
                            section.get_by_role("button", name="Expand Other").click()
                            group_small = section.get_by_role("button", name="Group small")
                            expect(group_small).to_be_visible()
                            capture_hover_pressed(page, group_small, "flow-chart-figure-buttons", "group-small", width, height)


if __name__ == "__main__":
    unittest.main()
