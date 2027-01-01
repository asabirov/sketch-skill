"""Browser checks of the code-block sketch.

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
FOLDER = ROOT / "patterns" / "docs" / "code-block"
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class CodeBlockBrowserTest(unittest.TestCase):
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

    def open(self, file, state, width=1280, reduced_motion="no-preference"):
        context = self.browser.new_context(viewport={"width": width, "height": 844}, reduced_motion=reduced_motion)
        self.addCleanup(context.close)
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        page.goto((FOLDER / file).as_uri() + f"#{state}")
        wait_for_geist(page)
        return page, page.locator(f'section[data-state="{state}"]')

    def test_copy_shows_a_check_and_then_comes_back(self):
        _, section = self.open("sketch.html", "default")
        section.get_by_role("button", name="Copy file").click()
        expect(section.get_by_role("button", name="Copied")).to_be_visible()
        expect(section.locator("[data-news]")).to_have_text("Copied")
        expect(section.get_by_role("button", name="Copy file")).to_be_visible(timeout=5000)
        expect(section.locator("[data-news]")).to_have_text("")
        section.get_by_role("button", name="Copy file").click()
        expect(section.locator("[data-news]")).to_have_text("Copied")

    def test_a_block_with_no_code_has_disabled_buttons(self):
        for state in ("empty", "error", "loading"):
            with self.subTest(state=state):
                _, section = self.open("sketch.html", state)
                expect(section.get_by_role("button", name="Copy file")).to_be_disabled()
                expect(section.get_by_role("button", name="Download file")).to_be_disabled()

    def test_retry_opens_the_loading_state(self):
        page, section = self.open("sketch.html", "error")
        section.get_by_role("button", name="Retry").click()
        expect(page.locator('section[data-state="loading"]').get_by_text("Loading file")).to_be_visible()

    def test_a_long_line_scrolls_in_the_block_and_not_in_the_page(self):
        page, section = self.open("sketch.html", "default", width=390)
        box = section.locator(".cb_scroll")
        self.assertGreater(box.evaluate("e => e.scrollWidth - e.clientWidth"), 0)
        self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth - innerWidth"), 0)


if __name__ == "__main__":
    unittest.main()
