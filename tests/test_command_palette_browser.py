"""Browser checks of the command-palette sketch.

The long commands with a hard-case state must also join the search. Typing
their words from the open state finds them, and editing the long-text query
keeps the matching rows.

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
SKETCH = (ROOT / "patterns" / "navigation" / "command-palette" / "sketch.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class CommandPaletteBrowserTest(unittest.TestCase):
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

    def open(self, state=None, reduced_motion=None):
        options = {"viewport": {"width": 390, "height": 844}}
        if reduced_motion:
            options["reduced_motion"] = reduced_motion
        context = self.browser.new_context(**options)
        self.addCleanup(context.close)
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        page.goto(SKETCH + (f"#{state}" if state else ""))
        wait_for_geist(page)
        return page

    def test_typing_move_from_open_finds_the_two_long_commands(self):
        page = self.open("open")
        page.locator('section[data-state="open"] .cmd_input').fill("Move")
        results = page.locator('section[data-state="results"]')
        expect(results).to_be_visible()
        rows = results.locator(".cmd_row:not([hidden])")
        expect(rows).to_have_count(2)
        expect(rows.first).to_contain_text("Move the project and all its documents")

    def test_editing_the_long_text_query_keeps_the_matching_rows(self):
        page = self.open("long-text")
        input_box = page.locator('section[data-state="long-text"] .cmd_input')
        expect(input_box).to_have_value("Move the project and all its documents")
        input_box.fill("Move the project and all its document")
        results = page.locator('section[data-state="results"]')
        expect(results).to_be_visible()
        rows = results.locator(".cmd_row:not([hidden])")
        expect(rows).to_have_count(2)

    def test_second_search_after_a_run_shows_the_results_dialog(self):
        for reduced_motion in ("no-preference", "reduce"):
            with self.subTest(reduced_motion=reduced_motion):
                page = self.open("open", reduced_motion=reduced_motion)
                page.locator('section[data-state="open"] .cmd_input').fill("Move")
                results = page.locator('section[data-state="results"]')
                expect(results).to_be_visible()
                rows = results.locator(".cmd_row:not([hidden])")
                expect(rows).to_have_count(2)
                rows.first.click()
                opener = page.locator('section[data-state="closed"] [data-opens="open"]')
                expect(opener).to_be_visible()
                opener.click()
                page.locator('section[data-state="open"] .cmd_input').fill("Move")
                expect(results).to_be_visible()
                opacity = results.locator(".cmd_window").evaluate("el => getComputedStyle(el).opacity")
                self.assertEqual(opacity, "1")


if __name__ == "__main__":
    unittest.main()
