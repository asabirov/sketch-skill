"""Browser checks of the compare period sketch, in the headless Chromium of Playwright.

Install: pip install -r requirements-dev.txt && python3 -m playwright install chromium
Without Playwright or its browser, these tests skip. With REQUIRE_BROWSER_TESTS=1, they fail instead.
"""
import os
import pathlib
import unittest

try:
    from playwright.sync_api import Error as PlaywrightError
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None

ROOT = pathlib.Path(__file__).parents[1]
SKETCH = (ROOT / "patterns" / "analytics" / "compare-period" / "sketch.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"
STATES = ("compare-off", "period-menu", "compare-on", "previous-year", "custom-range", "custom-on", "no-earlier-data")
SIZES = ((390, 844), (820, 1180), (1280, 800))


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class ComparePeriodBrowserTest(unittest.TestCase):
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

    def open(self, state, width=390, height=844):
        context = self.browser.new_context(viewport={"width": width, "height": height}, timezone_id="UTC")
        self.addCleanup(context.close)
        page = context.new_page()
        page.goto(f"{SKETCH}#{state}")
        section = page.locator(f'section[data-state="{state}"]')
        section.wait_for(state="visible")
        return page, section

    def test_the_page_never_scrolls_sideways(self):
        for width, height in SIZES:
            for state in STATES:
                with self.subTest(width=width, state=state):
                    page, _ = self.open(state, width, height)
                    self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), width)

    def test_a_custom_range_longer_than_12_days_is_refused(self):
        page, section = self.open("custom-range")
        to_field = section.get_by_label("To", exact=True)
        section.get_by_label("From", exact=True).fill("2026-11-01")
        to_field.fill("2026-11-30")
        section.get_by_role("button", name="Apply").click()
        self.assertIn("12 days", to_field.evaluate("el => el.validationMessage"))
        self.assertEqual(section.locator(".cp_chip strong").inner_text(), "Previous period")

    def test_a_custom_range_of_12_days_applies(self):
        page, section = self.open("custom-range")
        section.get_by_label("From", exact=True).fill("2026-11-01")
        section.get_by_label("To", exact=True).fill("2026-11-12")
        section.get_by_role("button", name="Apply").click()
        self.assertEqual(section.locator(".cp_chip strong").inner_text(), "1–12 Nov 2026")


if __name__ == "__main__":
    unittest.main()
