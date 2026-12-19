"""Browser checks of the site-mega-menu drilldown sketch.

The split dropped the click and Escape handlers of the phone menu. Finding 1 of
the second review of PR 87: Menu, Product, Back, Close and Escape must move the
menu between its three levels.

Install: pip install -r requirements-dev.txt && python3 -m playwright install chromium
Without Playwright or its browser, these tests skip. With REQUIRE_BROWSER_TESTS=1, they fail instead.
"""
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
SKETCH = (ROOT / "patterns" / "navigation" / "site-mega-menu" / "sketch-drilldown.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class SiteMegaMenuDrilldownBrowserTest(unittest.TestCase):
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

    def open(self, state):
        context = self.browser.new_context(viewport={"width": 390, "height": 844})
        self.addCleanup(context.close)
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        page.goto(f"{SKETCH}#{state}")
        wait_for_geist(page)
        section = page.locator(f'section[data-state="{state}"]')
        expect(section).to_be_visible()
        return page

    def test_the_phone_menu_controls_move_between_levels(self):
        page = self.open("drilldown-closed")
        # Menu opens the list of rows.
        page.locator('button[aria-label="Menu"]').click()
        expect(page.locator('section[data-state="drilldown-menu-open"]')).to_be_visible()
        expect(page.locator('section[data-state="drilldown-closed"]')).to_be_hidden()
        # Product opens the group.
        page.locator('button[data-go="drilldown-group-open"]').first.click()
        expect(page.locator('section[data-state="drilldown-group-open"]')).to_be_visible()
        # Back returns to the list of rows.
        page.locator('a.phone_back').click()
        expect(page.locator('section[data-state="drilldown-menu-open"]')).to_be_visible()
        # Close returns to the page.
        page.locator('section[data-state="drilldown-menu-open"] button[aria-label="Close the menu"]').click()
        expect(page.locator('section[data-state="drilldown-closed"]')).to_be_visible()

    def test_escape_closes_the_menu_from_a_group(self):
        page = self.open("drilldown-group-open")
        page.keyboard.press("Escape")
        expect(page.locator('section[data-state="drilldown-closed"]')).to_be_visible()


if __name__ == "__main__":
    unittest.main()
