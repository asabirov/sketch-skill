"""Browser checks of the work-panel sketch.

Finding 1 of the first fix round of PR 241: a width change did not keep the active
tab in view. The fix lays the strip again after each width change, so the open tab
scrolls into view.

Finding 2: the search field was enabled but did nothing. The fix filters the 2 lists
as a person types, and Enter opens the first row that matches.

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
SKETCH = (ROOT / "patterns" / "layouts" / "work-panel" / "sketch.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class WorkPanelBrowserTest(unittest.TestCase):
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

    def open(self, width, height, state):
        context = self.browser.new_context(viewport={"width": width, "height": height})
        self.addCleanup(context.close)
        page = context.new_page()
        page.goto(f"{SKETCH}#{state}")
        return page

    def test_a_width_change_keeps_the_active_tab_in_view(self):
        page = self.open(1280, 800, "many-tabs")
        page.locator('[data-state="many-tabs"] .work_line').focus()
        page.keyboard.press("End")
        page.wait_for_function("""() => {
            const strip = document.querySelector('[data-state="many-tabs"] .sketch-strip');
            return strip.querySelector('[data-on]').getBoundingClientRect().right <= strip.getBoundingClientRect().right + 1;
        }""")
        facts = page.evaluate("""() => {
            const strip = document.querySelector('[data-state="many-tabs"] .sketch-strip');
            const tab = strip.querySelector('[data-on]');
            const close = tab.querySelector('.sketch-strip-close').getBoundingClientRect();
            const sr = strip.getBoundingClientRect();
            return { tabLeft: tab.getBoundingClientRect().left, tabRight: tab.getBoundingClientRect().right,
                closeLeft: close.left, closeRight: close.right, stripLeft: sr.left, stripRight: sr.right };
        }""")
        self.assertGreaterEqual(facts["tabLeft"], facts["stripLeft"] - 1)
        self.assertLessEqual(facts["tabRight"], facts["stripRight"] + 1)
        self.assertGreaterEqual(facts["closeLeft"], facts["stripLeft"] - 1)
        self.assertLessEqual(facts["closeRight"], facts["stripRight"] + 1)

    def test_search_filters_and_enter_opens_the_first_match(self):
        page = self.open(390, 844, "open")
        field = page.locator('[data-state="open"] .work_start input')
        field.fill("Notes")
        visible = page.evaluate("""() => [...document.querySelectorAll('[data-state="open"] .work_row')]
            .filter(row => !row.hidden).map(row => row.querySelector('.work_name').textContent)""")
        self.assertEqual(visible, ["Notes"])
        field.press("Enter")
        name = page.locator('[data-state="open"] .sketch-strip-tab[data-on] .sketch-strip-label').text_content()
        self.assertEqual(name, "Notes")

    def test_search_with_no_match_opens_nothing(self):
        page = self.open(390, 844, "open")
        field = page.locator('[data-state="open"] .work_start input')
        field.fill("zzz")
        visible = page.evaluate("""() => [...document.querySelectorAll('[data-state="open"] .work_row')]
            .filter(row => !row.hidden).length""")
        self.assertEqual(visible, 0)
        field.press("Enter")
        name = page.locator('[data-state="open"] .sketch-strip-tab[data-on] .sketch-strip-label').text_content()
        self.assertEqual(name, "New tab")


if __name__ == "__main__":
    unittest.main()
