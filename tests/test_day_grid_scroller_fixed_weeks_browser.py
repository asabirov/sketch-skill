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
from design_evidence import SIZES, assert_design, capture_hover_pressed, record_measurement

ROOT = pathlib.Path(__file__).parents[1]
SKETCH = (ROOT / "patterns" / "analytics" / "day-grid-scroller" / "sketch-fixed-weeks.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"
GRID_NAME = "Daily spending by weekday over 12 weeks. The arrow keys move from day to day."
STATES = ("fixed-weeks", "fixed-weeks-empty", "fixed-weeks-narrow", "fixed-weeks-loading",
          "fixed-weeks-error", "fixed-weeks-tooltip", "fixed-weeks-focus", "fixed-weeks-long-total")


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class DayGridScrollerFixedWeeksBrowserTest(unittest.TestCase):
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

    def open(self, state, width=390, height=844, **options):
        options.setdefault("viewport", {"width": width, "height": height})
        context = self.browser.new_context(**options, timezone_id="UTC")
        self.addCleanup(context.close)
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        page.goto(f"{SKETCH}#{state}")
        wait_for_geist(page)
        section = page.locator(f'section[data-state="{state}"]')
        expect(section).to_be_visible()
        return page, section

    def outline(self, locator):
        return locator.evaluate("el => { const s = getComputedStyle(el); return [s.outlineStyle, parseFloat(s.outlineWidth)]; }")

    def assert_no_sideways(self, page, width):
        self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), width)

    def test_fixed_weeks_shows_dates_and_the_badge_and_moves_the_focus_outline(self):
        page, section = self.open("fixed-weeks")
        grid = section.get_by_role("group", name=GRID_NAME)
        tip = section.locator(".fw_tip")
        expect(section.get_by_role("combobox")).to_have_count(0)
        expect(section.locator("[data-period]")).to_have_text("Last 12 weeks")
        expect(section.locator(".fw_date.first")).to_have_text("14 Sep")
        expect(section.locator(".fw_date.last")).to_have_text("30 Nov")
        expect(section.locator(".fw_date.mid")).to_have_count(0)
        self.assertEqual(
            section.locator(".fw_date").evaluate_all("els => els.map(el => el.textContent.trim()).filter(Boolean)"),
            ["14 Sep", "30 Nov"],
        )
        expect(section.locator(".fw_day")).to_have_text(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"])
        badge = section.get_by_role("img", name="3.6% more than the 12 weeks before")
        expect(badge).to_have_attribute("title", "3.6% more than the 12 weeks before")
        expect(badge).to_contain_text("3.6%")
        expect(tip).to_be_hidden()
        self.assertGreaterEqual(section.locator(".fw_day").first.evaluate("el => parseFloat(getComputedStyle(el).fontSize)"), 12)
        self.assertGreaterEqual(section.locator(".fw_date.first").evaluate("el => parseFloat(getComputedStyle(el).fontSize)"), 12)
        day = section.get_by_role("img", name=re.compile(r"^Fri, week 12: \$"))
        day.hover()
        expect(tip).to_be_visible()
        expect(tip).to_have_text(day.get_attribute("aria-label"))
        page.mouse.move(0, 0)
        expect(tip).to_be_hidden()
        page.mouse.click(1, 1)
        page.keyboard.press("Tab")
        expect(grid).to_be_focused()
        self.assertNotEqual(self.outline(grid)[0], "none")
        expect(section.locator(".fw_cell.on")).to_have_count(0)
        page.keyboard.press("ArrowLeft")
        expect(grid).to_be_focused()
        focused_day = section.locator(".fw_cell.on")
        expect(focused_day).to_have_count(1)
        expect(focused_day).to_have_attribute("aria-label", re.compile(r"^Sun, week 12: \$"))
        self.assertEqual(self.outline(grid)[1], 0)
        self.assertNotEqual(self.outline(focused_day)[0], "none")
        expect(tip).to_be_visible()
        expect(tip).to_have_text(focused_day.get_attribute("aria-label"))
        expect(section.get_by_role("status")).to_have_text(focused_day.get_attribute("aria-label"))
        page.keyboard.press("ArrowUp")
        expect(section.locator(".fw_cell.on")).to_have_attribute("aria-label", re.compile(r"^Sat, week 12: \$"))
        page.keyboard.press("Escape")
        expect(tip).to_be_hidden()
        expect(section.locator(".fw_cell.on")).to_have_count(0)
        expect(grid).to_be_focused()

    def test_fixed_weeks_tap_hint_stays_until_a_tap_outside_the_grid(self):
        page, section = self.open("fixed-weeks", 390, 844, has_touch=True, is_mobile=True)
        day = section.get_by_role("img", name=re.compile(r"^Fri, week 12: \$"))
        other = section.get_by_role("img", name=re.compile(r"^Mon, week 1: \$"))
        tip = section.locator(".fw_tip")
        before = page.evaluate("() => [location.href, scrollY]")
        day.tap()
        expect(tip).to_be_visible()
        expect(tip).to_have_text(day.get_attribute("aria-label"))
        other.tap()
        expect(tip).to_be_visible()
        expect(tip).to_have_text(other.get_attribute("aria-label"))
        section.get_by_role("heading", name="Daily spending").tap()
        expect(tip).to_be_hidden()
        day.tap()
        expect(tip).to_be_visible()
        expect(section.locator(".fw_cell.on")).to_have_count(0)
        self.assertEqual(self.outline(section.get_by_role("group", name=GRID_NAME))[0], "none")
        self.assertEqual(page.evaluate("() => [location.href, scrollY]"), before)

    def test_fixed_weeks_adapts_at_phone_tablet_and_laptop(self):
        for width, height in ((390, 844), (820, 1180), (1280, 800)):
            with self.subTest(width=width):
                page, section = self.open("fixed-weeks", width, height)
                card = section.locator(".fw_card").bounding_box()
                head = section.locator(".fw_head").bounding_box()
                grid = section.locator(".fw_grid").bounding_box()
                foot = section.locator(".fw_foot").bounding_box()
                key = section.locator(".fw_key").bounding_box()
                cell = section.locator(".fw_cell").first.bounding_box()
                self.assert_no_sideways(page, width)
                if width == 390:
                    self.assertGreaterEqual(grid["y"], head["y"] + head["height"] - 1)
                    self.assertAlmostEqual(cell["width"], cell["height"], delta=1)
                    self.assertGreaterEqual(foot["y"], grid["y"] + grid["height"] - 1)
                elif width == 820:
                    self.assertAlmostEqual(grid["width"], card["width"], delta=2)
                    self.assertAlmostEqual(cell["height"], 40, delta=1)
                    self.assertGreaterEqual(foot["y"], grid["y"] + grid["height"] - 1)
                    self.assertGreater(key["x"] + key["width"] / 2, card["x"] + card["width"] / 2)
                else:
                    self.assertGreater(grid["x"], head["x"] + head["width"])
                    self.assertAlmostEqual(cell["height"], 40, delta=1)
                    self.assertGreaterEqual(foot["y"], grid["y"] + grid["height"] - 1)
                    self.assertAlmostEqual(key["x"], grid["x"], delta=2)
                cells = section.locator(".fw_cell").evaluate_all("""cells => cells.map(cell => {
                    const box = cell.getBoundingClientRect();
                    return [box.width, box.height];
                })""")
                record_measurement("day-grid-fixed-weeks", width, height, "fixed-weeks", "tap_target", {
                    "width": round(min(cell[0] for cell in cells), 1),
                    "height": round(min(cell[1] for cell in cells), 1),
                })

    def test_fixed_weeks_narrow_keeps_a_390_px_column_at_a_wide_viewport(self):
        page, section = self.open("fixed-weeks-narrow", 1280, 800)
        screen = section.locator(".fw_screen")
        expect(screen).to_have_class(re.compile(r"\bnarrow\b"))
        screen_box = screen.bounding_box()
        head = section.locator(".fw_head").bounding_box()
        grid = section.locator(".fw_grid").bounding_box()
        foot = section.locator(".fw_foot").bounding_box()
        self.assertAlmostEqual(screen_box["width"], 390, delta=1)
        self.assertAlmostEqual(grid["x"], head["x"], delta=1)
        self.assertGreaterEqual(grid["y"], head["y"] + head["height"] - 1)
        self.assertGreaterEqual(foot["y"], grid["y"] + grid["height"] - 1)
        self.assert_no_sideways(page, 1280)

    def test_pages_do_not_scroll_sideways_from_320_to_1280(self):
        for width, height in ((320, 800), (390, 844), (820, 1180), (1280, 800)):
            for state in ("fixed-weeks", "fixed-weeks-long-total"):
                with self.subTest(width=width, state=state):
                    page, section = self.open(state, width, height)
                    self.assert_no_sideways(page, width)
                    dates = section.locator(".fw_date").evaluate_all("""els => els
                        .filter(el => el.textContent.trim())
                        .map(el => { const r = el.getBoundingClientRect(); return [el.textContent.trim(), r.left, r.right]; })""")
                    self.assertEqual([entry[0] for entry in dates], ["14 Sep", "30 Nov"])
                    for first, second in zip(dates, dates[1:]):
                        self.assertLess(first[2], second[1])
                    if width == 320 and state == "fixed-weeks":
                        cells = section.locator(".fw_cell").evaluate_all("""cells => cells.map(cell => {
                            const box = cell.getBoundingClientRect();
                            return [box.width, box.height];
                        })""")
                        record_measurement("day-grid-fixed-weeks", width, height, state, "tap_target", {
                            "width": round(min(cell[0] for cell in cells), 1),
                            "height": round(min(cell[1] for cell in cells), 1),
                        })
                    if width == 320:
                        period = section.locator("[data-period]").bounding_box()
                        self.assertGreaterEqual(period["x"], 0)
                        self.assertLessEqual(period["x"] + period["width"], width)

    def test_fixed_weeks_empty_loading_and_error_match_the_grid_and_load_again(self):
        for width, height in SIZES:
            with self.subTest(width=width):
                _, base = self.open("fixed-weeks", width, height)
                grid = base.locator(".fw_grid").bounding_box()
                for state, selector, name in (
                    ("fixed-weeks-empty", ".fw_none", "No spending yet"),
                    ("fixed-weeks-loading", ".fw_wait", "Loading spending"),
                    ("fixed-weeks-error", ".fw_none", "Could not load"),
                ):
                    page, section = self.open(state, width, height)
                    panel = section.locator(selector).bounding_box()
                    self.assertAlmostEqual(panel["width"], grid["width"], delta=2)
                    self.assertAlmostEqual(panel["height"], grid["height"], delta=2)
                    expect(section.locator(".fw_foot")).to_be_hidden()
                    expect(section.locator(".fw_grid")).to_have_count(0)
                    if state == "fixed-weeks-loading":
                        expect(section.get_by_role("status", name=name)).to_be_visible()
                    elif state == "fixed-weeks-error":
                        expect(section.get_by_role("alert")).to_contain_text(name)
                    else:
                        expect(section.locator(".fw_none b")).to_have_text(name)
                    if state == "fixed-weeks-empty":
                        button = section.get_by_role("button", name="Add transaction")
                        text = section.get_by_text("No spending yet", exact=True).bounding_box()
                        button_box = button.bounding_box()
                        self.assertAlmostEqual(button_box["x"], text["x"], delta=1)
                        expect(button).to_be_visible()
                    if state == "fixed-weeks-error":
                        retry = section.get_by_role("button", name="Try again")
                        self.assertIn("soft", retry.get_attribute("class"))
                        expect(section.locator("[data-change]")).to_be_hidden()
        page, section = self.open("fixed-weeks-error")
        section.get_by_role("button", name="Try again").click()
        expect(section.get_by_role("status", name="Loading spending")).to_be_focused()
        expect(section.get_by_role("group", name=GRID_NAME)).to_be_focused(timeout=4000)
        page, section = self.open("fixed-weeks-empty")
        section.get_by_role("button", name="Add transaction").click()
        expect(section.get_by_role("status", name="Loading spending")).to_be_focused()
        expect(section.get_by_role("group", name=GRID_NAME)).to_be_focused(timeout=4000)

    def test_fixed_weeks_tooltip_focus_and_long_total_states(self):
        page, section = self.open("fixed-weeks-tooltip")
        tip = section.locator(".fw_tip")
        expect(tip).to_be_visible()
        expect(tip).to_have_text(re.compile(r"^Sun, week 12: \$"))
        box = section.locator("[data-box]").bounding_box()
        tip_box = tip.bounding_box()
        self.assertGreaterEqual(tip_box["x"], box["x"] - 1)
        self.assertLessEqual(tip_box["x"] + tip_box["width"], box["x"] + box["width"] + 1)
        page, section = self.open("fixed-weeks-focus")
        grid = section.get_by_role("group", name=GRID_NAME)
        expect(grid).to_be_focused()
        day = section.locator(".fw_cell.on")
        expect(day).to_have_count(1)
        expect(day).to_have_attribute("aria-label", re.compile(r"^Sun, week 12: \$"))
        self.assertNotEqual(self.outline(day)[0], "none")
        expect(section.locator(".fw_tip")).to_be_visible()
        page, section = self.open("fixed-weeks-long-total")
        expect(section.locator("[data-total]")).to_have_text("$1,284,390")
        badge = section.get_by_role("img", name="12.4% more than the 12 weeks before")
        expect(badge).to_have_attribute("title", "12.4% more than the 12 weeks before")
        expect(badge).to_contain_text("12.4%")
        labels = section.locator(".fw_cell").evaluate_all("cells => cells.map(cell => cell.getAttribute('aria-label'))")
        day_sum = sum(int(re.search(r"\$([\d,]+)$", label).group(1).replace(",", "")) for label in labels)
        shown_total = int(section.locator("[data-total]").inner_text().replace("$", "").replace(",", ""))
        self.assertEqual(day_sum, 1284390)
        self.assertEqual(day_sum, shown_total)

    def test_design_evidence_at_three_sizes(self):
        for width, height in SIZES:
            for state in STATES:
                with self.subTest(width=width, state=state):
                    page, section = self.open(state, width, height)
                    assert_design(
                        self, page, "day-grid-fixed-weeks", state, width, height,
                        graphics=[
                            {"name": "day cell", "selector": ".fw_cell", "prop": "background"},
                            {"name": "key step", "selector": ".fw_step", "prop": "background"},
                        ],
                    )
                    if os.environ.get("EVIDENCE_DIR") and state == "fixed-weeks":
                        capture_hover_pressed(page, section.locator("[data-grid]"), "day-grid-fixed-weeks", "grid", width, height)
                        capture_hover_pressed(page, section.locator(".fw_cell").first, "day-grid-fixed-weeks", "cell", width, height)
                    if os.environ.get("EVIDENCE_DIR") and state == "fixed-weeks-empty":
                        capture_hover_pressed(page, section.get_by_role("button", name="Add transaction"), "day-grid-fixed-weeks", "add-transaction", width, height)
                    if os.environ.get("EVIDENCE_DIR") and state == "fixed-weeks-error":
                        capture_hover_pressed(page, section.get_by_role("button", name="Try again"), "day-grid-fixed-weeks", "try-again", width, height)


if __name__ == "__main__":
    unittest.main()
