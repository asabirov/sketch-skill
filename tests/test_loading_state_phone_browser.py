"""Browser checks of the phone states of loading-state.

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
FOLDER = ROOT / "patterns" / "data" / "loading-state"
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class LoadingStatePhoneBrowserTest(unittest.TestCase):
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

    def test_retry_opens_the_phone_loading_state(self):
        page, section = self.open("sketch.html", "phone-failed", width=390)
        expect(section.get_by_role("alert")).to_contain_text("The account could not load")
        section.get_by_role("button", name="Retry").click()
        loading = page.locator('section[data-state="phone-loading"]')
        expect(loading.get_by_role("status")).to_contain_text("Loading account")
        expect(section).to_be_hidden()

    def test_each_phone_state_shows_only_its_own_part(self):
        for state, other in (("phone-loading", "phone-failed"), ("phone-failed", "phone-loading")):
            with self.subTest(state=state):
                _, section = self.open("sketch.html", state, width=390)
                expect(section.locator(f'[data-only="{state}"]')).to_be_visible()
                expect(section.locator(f'[data-only="{other}"]:visible')).to_have_count(0)


if __name__ == "__main__":
    unittest.main()
