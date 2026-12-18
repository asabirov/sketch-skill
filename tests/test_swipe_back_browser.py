"""Browser checks of the swipe-back sketch, in the headless Chromium of Playwright.

The phone frame must not stay 430 px wide on a wide window. Finding 5 of the review
of PR 87: from 736 px the source keeps the list beside the page, and the frame uses
the window width.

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
SKETCH = (ROOT / "patterns" / "navigation" / "swipe-back" / "sketch.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class SwipeBackBrowserTest(unittest.TestCase):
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

    def open(self, state, width):
        context = self.browser.new_context(viewport={"width": width, "height": 844})
        self.addCleanup(context.close)
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        page.goto(f"{SKETCH}#{state}")
        wait_for_geist(page)
        section = page.locator(f'section[data-state="{state}"]')
        expect(section).to_be_visible()
        return page, section

    def screen(self, section, title):
        return section.locator(".phone_screen").filter(has_text=title)

    def test_the_frame_uses_the_window_width(self):
        for width in (390, 1280):
            with self.subTest(width=width):
                _, section = self.open("list", width)
                box = section.locator(".phone").bounding_box()
                self.assertAlmostEqual(box["width"], width, delta=2)

    def test_the_three_levels_show_at_each_width(self):
        # Visible screens: Chats is the list, Mara Lind the detail, Profile the deeper.
        cases = {
            (390, "list"): ("Chats",),
            (390, "detail"): ("Mara Lind",),
            (390, "deeper"): ("Profile",),
            (1280, "list"): ("Chats",),
            (1280, "detail"): ("Chats", "Mara Lind"),
            (1280, "deeper"): ("Chats", "Profile"),
        }
        for (width, state), shown in cases.items():
            with self.subTest(width=width, state=state):
                _, section = self.open(state, width)
                for title in ("Chats", "Mara Lind", "Profile"):
                    screen = self.screen(section, title)
                    if title in shown:
                        expect(screen).to_be_visible()
                    else:
                        expect(screen).to_be_hidden()

    def test_a_resize_updates_the_visible_screens(self):
        # At a phone width only the detail shows. A resize to a wide window
        # shows the list beside it, and a resize back hides the list again.
        page, section = self.open("detail", 390)
        chats = self.screen(section, "Chats")
        detail = self.screen(section, "Mara Lind")
        expect(chats).to_be_hidden()
        expect(detail).to_be_visible()
        page.set_viewport_size({"width": 1280, "height": 844})
        expect(chats).to_be_visible()
        expect(detail).to_be_visible()
        page.set_viewport_size({"width": 390, "height": 844})
        expect(chats).to_be_hidden()
        expect(detail).to_be_visible()


if __name__ == "__main__":
    unittest.main()
