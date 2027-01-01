"""Browser checks of the header of the large-title-bar sketch, in the headless Chromium of Playwright.

The page icon sits above the large title. The icon, the title and the list start on one left line,
with a short name and with a long name, at 320, 390 and 430 px.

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
SKETCH = (ROOT / "patterns" / "navigation" / "large-title-bar" / "sketch.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"
WIDTHS = (320, 390, 430)


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class LargeTitleBarHeaderTest(unittest.TestCase):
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
        context = self.browser.new_context(
            viewport={"width": width, "height": 568 if width == 320 else 844}, reduced_motion="reduce", timezone_id="UTC"
        )
        self.addCleanup(context.close)
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        page.goto(f"{SKETCH}#{state}")
        wait_for_geist(page)
        section = page.locator(f'section[data-state="{state}"]')
        expect(section).to_be_visible()
        return page, section

    def test_icon_title_and_list_start_on_one_left_line(self):
        for state in ("large", "long-title"):
            for width in WIDTHS:
                with self.subTest(state=state, width=width):
                    _, section = self.open(state, width)
                    icon = section.locator(".page-icon svg").bounding_box()
                    title = section.locator(".large-title").bounding_box()
                    row = section.locator(".row-words b").first.bounding_box()
                    self.assertEqual(round(icon["x"]), 16)
                    self.assertEqual(round(title["x"]), 16)
                    self.assertEqual(round(row["x"]), 16)

    def test_icon_is_above_the_first_line_and_as_big_as_the_title(self):
        for state in ("large", "long-title"):
            with self.subTest(state=state):
                _, section = self.open(state, 390)
                icon = section.locator(".page-icon svg").bounding_box()
                title = section.locator(".large-title").bounding_box()
                self.assertLessEqual(icon["y"] + icon["height"], title["y"])
                self.assertGreaterEqual(icon["height"], 32)
                self.assertLessEqual(title["y"] - (icon["y"] + icon["height"]), 12)

    def test_long_name_wraps_to_3_lines_and_does_not_scroll_sideways(self):
        for width in WIDTHS:
            with self.subTest(width=width):
                page, section = self.open("long-title", width)
                lines = section.locator(".large-title").evaluate("node => Math.round(node.scrollHeight / parseFloat(getComputedStyle(node).lineHeight))")
                self.assertEqual(lines, 3)
                self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), width)

    def test_a_name_of_more_than_4_lines_is_cut(self):
        page, section = self.open("long-title", 320)
        section.locator(".large-title").evaluate("node => { node.textContent = 'Recipes for a week of dinners with what is in the house and for the next week of lunches too, with no shopping at all'; }")
        lines = section.locator(".large-title").evaluate("node => Math.round(node.clientHeight / parseFloat(getComputedStyle(node).lineHeight))")
        self.assertEqual(lines, 4)
        self.assertTrue(section.locator(".large-title").evaluate("node => node.scrollHeight > node.clientHeight"))

    def test_small_title_keeps_one_line_and_the_bar_buttons_keep_44_px(self):
        for state in ("collapsed", "long-title-collapsed"):
            for width in WIDTHS:
                with self.subTest(state=state, width=width):
                    page, _ = self.open(state, width)
                    title = page.locator(".small-title")
                    expect(title).to_have_css("opacity", "1")
                    box = title.bounding_box()
                    name = page.locator(".small-name")
                    self.assertLess(name.bounding_box()["height"], 30)
                    for label in ("Back", "More"):
                        button = page.get_by_role("button", name=label).bounding_box()
                        self.assertGreaterEqual(button["width"], 44)
                        self.assertGreaterEqual(button["height"], 44)
                        self.assertFalse(button["x"] < box["x"] + box["width"] and button["x"] + button["width"] > box["x"])
                    self.assertTrue(name.evaluate("node => getComputedStyle(node).textOverflow === 'ellipsis'"))

    def test_the_small_title_shows_only_when_the_large_title_is_under_the_bar(self):
        page, _ = self.open("large", 390)
        expect(page.locator(".small-title")).to_have_css("opacity", "0")
        page, _ = self.open("long-title", 390)
        expect(page.locator(".small-title")).to_have_css("opacity", "0")
        page, _ = self.open("long-title-collapsed", 390)
        expect(page.locator(".small-title")).to_have_css("opacity", "1")


if __name__ == "__main__":
    unittest.main()
