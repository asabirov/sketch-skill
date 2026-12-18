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
REASON = "Remove the grouping to compare."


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

    def test_a_grouping_keeps_the_compare_chip_and_gives_the_reason(self):
        for width in SIZES:
            with self.subTest(width=width):
                section = self.open("table", width)
                remove = section.get_by_role("button", name="Remove the comparison")
                expect(remove).to_be_enabled()
                expect(section.get_by_text(REASON)).to_have_count(0)
                expect(section.locator("tbody tr th")).to_have_text(["Current", "Previous"])
                section.get_by_role("button", name="Group by").click()
                expect(section.locator("tbody tr th")).to_have_text(["North", "South"])
                expect(remove).to_be_visible()
                expect(remove).to_be_disabled()
                chip = remove.locator("..").bounding_box()
                reason = section.get_by_text(REASON).bounding_box()
                self.assertLessEqual(reason["y"] - chip["y"] - chip["height"], 8)
                self.assertGreaterEqual(reason["x"], 0)
                self.assertLessEqual(reason["x"] + reason["width"], width)
                section.get_by_role("button", name="Remove the grouping").click()
                expect(section.locator("tbody tr th")).to_have_text(["Current", "Previous"])
                expect(remove).to_be_enabled()
                expect(section.get_by_text(REASON)).to_have_count(0)

    def test_the_compare_chip_removes_and_adds_the_previous_row(self):
        section = self.open("table", 1280)
        section.get_by_role("button", name="Remove the comparison").click()
        expect(section.locator("tbody tr th")).to_have_text(["Current"])
        expect(section.locator("polyline")).to_have_count(1)
        add = section.get_by_role("button", name="Compare")
        expect(add).to_be_focused()
        section.get_by_role("button", name="Group by").click()
        expect(add).to_be_disabled()
        expect(section.get_by_text(REASON)).to_be_visible()
        section.get_by_role("button", name="Remove the grouping").click()
        add.click()
        expect(section.locator("tbody tr th")).to_have_text(["Current", "Previous"])
        expect(section.get_by_role("button", name="Remove the comparison")).to_be_focused()


if __name__ == "__main__":
    unittest.main()
