"""Browser checks of the grouped variation of the filterable-list sketch.

The grouped file copied the combined sketch and kept the flat states "list" and
"row-hover". Finding 1 of the third review of PR 87: after opening a task, "Back to
Tasks" landed on the flat list without group headings. The grouped file must show
only its own variation, and its controls must still work.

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
SKETCH = (ROOT / "patterns" / "data" / "filterable-list" / "sketch-grouped.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class FilterableListGroupedBrowserTest(unittest.TestCase):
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

    def open(self, state=None):
        context = self.browser.new_context(viewport={"width": 390, "height": 844})
        self.addCleanup(context.close)
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        page.goto(SKETCH + (f"#{state}" if state else ""))
        wait_for_geist(page)
        return page

    def test_the_default_state_is_grouped_with_kind_headings(self):
        page = self.open()
        section = page.locator('section[data-state="grouped"]')
        expect(section).to_be_visible()
        expect(section.locator("h2.task_group")).to_have_count(3)
        expect(section.locator("h2.task_group").first).to_have_text("Approvals")

    def test_back_to_tasks_returns_to_the_grouped_list(self):
        page = self.open("grouped")
        page.locator('section[data-state="grouped"] a[href="#row-opens"]').first.click()
        opened = page.locator('section[data-state="row-opens"]')
        expect(opened).to_be_visible()
        opened.locator('button[data-go="grouped"]').click()
        section = page.locator('section[data-state="grouped"]')
        expect(section).to_be_visible()
        # The list still shows one heading for each kind, not a flat list.
        expect(section.locator("h2.task_group")).to_have_count(3)

    def test_the_group_menu_offers_only_kind_and_area(self):
        page = self.open("group-menu")
        menu = page.locator('section[data-state="group-menu"] [data-menu="group"]')
        expect(menu.locator('[data-value]')).to_have_count(2)
        menu.locator('button[data-value="area"]').click()
        section = page.locator('section[data-state="grouped"]')
        expect(section).to_be_visible()
        expect(section.locator("h2.task_group")).to_have_count(3)
        expect(section.locator("h2.task_group").first).to_have_text("Books")


if __name__ == "__main__":
    unittest.main()
