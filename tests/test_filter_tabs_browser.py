"""Browser checks of the filter-tabs sketch.

Finding 1 of the first fix round of PR 162: at 390 px, the tab-added state clipped the
Draft button because fit_tabs measured the More tabs button before the kit drew its icon.
The fix draws the icon first, so every visible tab fits fully in the strip.

Finding 2: the menu used a local reveal animation. The fix uses the kit open motion, so
the open menu carries the sketch-motion-open class, not the local appear class.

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

ROOT = pathlib.Path(__file__).parents[1]
SKETCH = (ROOT / "patterns" / "data" / "filter-tabs" / "sketch.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class FilterTabsBrowserTest(unittest.TestCase):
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
        page = context.new_page()
        page.goto(SKETCH + f"#{state}")
        return page

    def test_tab_added_fits_every_visible_tab(self):
        page = self.open("tab-added")
        tabs = page.evaluate("""() => {
            const strip = document.querySelector('.tab-strip');
            const right = strip.getBoundingClientRect().right;
            return [...strip.querySelectorAll('button')].filter(b => !b.hidden).map(b => ({
                name: b.textContent, right: b.getBoundingClientRect().right, stripRight: right,
            }));
        }""")
        for tab in tabs:
            with self.subTest(tab=tab["name"]):
                self.assertLessEqual(tab["right"], tab["stripRight"])

    def test_the_menu_uses_the_named_kit_open_motion(self):
        page = self.open("menu-open")
        popup = page.locator('[data-state="menu-open"] .popup')
        expect(popup).to_be_visible()
        popup_class = popup.get_attribute("class")
        self.assertIn("sketch-motion-open", popup_class)
        self.assertNotIn("appear", popup_class)


if __name__ == "__main__":
    unittest.main()
