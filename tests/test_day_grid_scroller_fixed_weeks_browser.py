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
SKETCH = (ROOT / "patterns" / "analytics" / "day-grid-scroller" / "sketch-fixed-weeks.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"
GRID_NAME = "Daily spending by weekday over 12 weeks. The arrow keys move from day to day."
PERIOD = "Period of Daily spending"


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

    def test_fixed_weeks_shows_the_hint_on_hover_and_moves_the_focus_outline(self):
        page, section = self.open("fixed-weeks")
        grid = section.get_by_role("group", name=GRID_NAME)
        select = section.get_by_role("combobox", name=PERIOD)
        tip = section.locator(".fw_tip")
        expect(tip).to_be_hidden()
        self.assertEqual(self.outline(select)[0], "none")
        day = section.get_by_role("img", name=re.compile(r"^Fri, week 12: \$"))
        day.hover()
        expect(tip).to_be_visible()
        expect(tip).to_have_text(day.get_attribute("aria-label"))
        page.mouse.move(0, 0)
        expect(tip).to_be_hidden()
        page.keyboard.press("Tab")
        expect(select).to_be_focused()
        self.assertNotEqual(self.outline(select)[0], "none")
        page.keyboard.press("Tab")
        expect(grid).to_be_focused()
        self.assertEqual(self.outline(select)[0], "none")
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
        select.select_option("Last 4 weeks")
        expect(page.get_by_role("status").filter(has_text="Last 4 weeks")).to_have_text("Daily spending: Last 4 weeks (sample)")

    def test_fixed_weeks_shows_no_hint_on_a_tap(self):
        page, section = self.open("fixed-weeks", has_touch=True, is_mobile=True)
        day = section.get_by_role("img", name=re.compile(r"^Fri, week 12: \$"))
        before = page.evaluate("() => [location.href, scrollY]")
        day.tap()
        expect(section.locator(".fw_tip")).to_be_hidden()
        expect(section.locator(".fw_cell.on")).to_have_count(0)
        self.assertEqual(self.outline(section.get_by_role("group", name=GRID_NAME))[0], "none")
        self.assertEqual(page.evaluate("() => [location.href, scrollY]"), before)

    def test_fixed_weeks_empty_shows_the_empty_block_and_keeps_the_period_select(self):
        page, section = self.open("fixed-weeks-empty")
        select = section.get_by_role("combobox", name=PERIOD)
        expect(section.get_by_role("heading", name="Daily spending")).to_be_visible()
        expect(section.locator("[data-value]")).to_have_text("–")
        expect(section.get_by_text("No data yet", exact=True)).to_be_visible()
        expect(section.get_by_text("Add a transaction to fill this chart.", exact=True)).to_be_visible()
        expect(section.get_by_role("img")).to_have_count(0)
        expect(section.get_by_text("Less", exact=True)).to_have_count(0)
        expect(section.locator(".fw_foot")).to_have_count(0)
        expect(select).to_be_visible()
        expect(select).to_have_value("Last 12 weeks")
        self.assertEqual(self.outline(select)[0], "none")
        page.keyboard.press("Tab")
        expect(select).to_be_focused()
        self.assertNotEqual(self.outline(select)[0], "none")
        select.select_option("Last 4 weeks")
        expect(page.get_by_role("status").filter(has_text="Last 4 weeks")).to_have_text("Daily spending: Last 4 weeks (sample)")

    def test_fixed_weeks_narrow_keeps_square_days_and_the_key(self):
        _, base = self.open("fixed-weeks", 1280, 800)
        page, section = self.open("fixed-weeks-narrow", 1280, 800)
        narrow_width = section.locator(".fw_card").bounding_box()["width"]
        self.assertLess(narrow_width, base.locator(".fw_card").bounding_box()["width"])
        self.assertLessEqual(narrow_width, 390)
        expect(section.locator(".fw_cell")).to_have_count(84)
        cell = section.locator(".fw_cell").first.bounding_box()
        self.assertAlmostEqual(cell["width"], cell["height"], delta=1)
        label = section.get_by_text("Mon", exact=True).bounding_box()
        self.assertLess(label["x"], cell["x"])
        expect(section.locator(".fw_week")).to_have_count(12)
        expect(section.locator(".fw_week").last).to_have_text("12")
        key = section.locator(".fw_key")
        expect(key).to_contain_text("Less")
        expect(key).to_contain_text("More")
        self.assertLess(section.get_by_text("Week", exact=True).bounding_box()["x"], key.bounding_box()["x"])
        self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), 1280)
        grid = section.get_by_role("group", name=GRID_NAME)
        page.keyboard.press("Tab")
        page.keyboard.press("Tab")
        expect(grid).to_be_focused()
        self.assertNotEqual(self.outline(grid)[0], "none")
        page.keyboard.press("ArrowLeft")
        expect(grid).to_be_focused()
        expect(section.locator(".fw_cell.on")).to_have_attribute("aria-label", re.compile(r"^Sun, week 12: \$"))
        expect(section.locator(".fw_tip")).to_have_text(section.locator(".fw_cell.on").get_attribute("aria-label"))
        page.keyboard.press("Escape")
        expect(section.locator(".fw_tip")).to_be_hidden()
        expect(grid).to_be_focused()


if __name__ == "__main__":
    unittest.main()
