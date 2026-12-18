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

    def open(self, state, width):
        context = self.browser.new_context(viewport={"width": width, "height": SIZES[width]})
        self.addCleanup(context.close)
        page = context.new_page()
        page.goto(f"{SKETCH}#{state}")
        section = page.locator(f'section[data-state="{state}"]')
        expect(section).to_be_visible()
        return section

    def rows(self, section):
        return section.locator("tbody tr th")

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

    def test_the_pointer_never_scrolls_the_table_and_a_click_does(self):
        section = self.open("narrow", 390)
        box = section.get_by_role("region", name="Plan value by day")
        last = section.get_by_role("button", name="12 Dec 2026", exact=False)
        last.hover()
        expect(last).to_contain_class("cdt_marked")
        expect(section.locator('thead [data-column="11"]')).to_contain_class("cdt_marked")
        self.assertEqual(box.evaluate("box => box.scrollLeft"), 0)
        last.click()
        expect(section.locator('thead [data-column="11"]')).to_be_in_viewport(ratio=0.99)
        moved = box.evaluate("box => box.scrollLeft")
        self.assertGreater(moved, 0)
        section.locator('thead [data-column="10"]').hover()
        expect(section.locator('[data-period="10"]')).to_contain_class("cdt_marked")
        self.assertEqual(box.evaluate("box => box.scrollLeft"), moved)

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
