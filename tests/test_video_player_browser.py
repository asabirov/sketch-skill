"""Browser checks of the video-player sketch, in the headless Chromium of Playwright.

A change of the address draws a new state without a reload. The kit must then draw its frame, panels and icons again.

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
SKETCH = (ROOT / "patterns" / "media" / "video-player" / "sketch.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class VideoPlayerBrowserTest(unittest.TestCase):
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

    def test_each_state_keeps_its_frame_and_icons_after_an_address_change(self):
        page = self.browser.new_page(viewport={"width": 1280, "height": 800})
        self.addCleanup(page.close)
        page.goto(SKETCH)
        states = page.evaluate("[...document.querySelectorAll('section[data-state]')].map(section => section.dataset.state)")
        self.assertTrue(states)
        for state in states[1:] + states[:1]:
            with self.subTest(state=state):
                page.evaluate("state => { location.hash = state; }", state)
                section = page.locator(f'section[data-state="{state}"]')
                expect(section.locator(".vp > .sketch-outline")).to_have_count(1)
                expect(section.locator("i[data-icon], i[data-glyph]")).to_have_count(0)

    def test_speed_list_has_a_panel_after_an_address_change(self):
        page = self.browser.new_page(viewport={"width": 1280, "height": 800})
        self.addCleanup(page.close)
        page.goto(SKETCH)
        page.evaluate("location.hash = 'speed-list'")
        menu = page.locator('section[data-state="speed-list"] .sketch-menu')
        expect(menu).to_be_visible()
        expect(menu.locator(":scope > .sketch-outline")).to_be_visible()


if __name__ == "__main__":
    unittest.main()
