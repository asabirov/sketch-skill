"""Browser checks of the assistant, in the headless Chromium of Playwright.

A past conversation must show its full saved answer. Finding of the review of
PR 91: a completed history turn started with `shown: 0`, so the answer
renderer drew no text and only the question appeared.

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
SKETCH = (ROOT / "patterns" / "communication" / "assistant" / "sketch.html").as_uri()
ANSWER = "41 orders came in this week. 3 orders wait for a payment."
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class AssistantBrowserTest(unittest.TestCase):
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

    def open_past_conversation(self, width):
        context = self.browser.new_context(viewport={"width": width, "height": 844})
        self.addCleanup(context.close)
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        self.errors = []
        page.on("pageerror", lambda error: self.errors.append(str(error)))
        page.goto(f"{SKETCH}#history")
        wait_for_geist(page)
        page.get_by_role("button", name="Orders that came in this week").click()
        expect(page.locator("#assistant .assistant_thread")).to_be_visible()
        return page

    def test_a_past_conversation_shows_its_full_saved_answer(self):
        for width in (390, 1280):
            with self.subTest(width=width):
                page = self.open_past_conversation(width)
                expect(page.locator("#assistant .assistant_answer p").first).to_have_text(ANSWER)
                self.assertEqual(self.errors, [])

    def open_state(self, state, width):
        context = self.browser.new_context(viewport={"width": width, "height": 844})
        self.addCleanup(context.close)
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        self.errors = []
        page.on("pageerror", lambda error: self.errors.append(str(error)))
        page.goto(f"{SKETCH}#{state}")
        wait_for_geist(page)
        return page

    def test_a_wide_page_keeps_the_past_conversations_in_a_popover(self):
        for width in (1000, 1280, 1920):
            with self.subTest(width=width):
                page = self.open_state("answered", width)
                expect(page.locator("#assistant .assistant_history")).to_be_hidden()
                page.get_by_role("button", name="Past conversations").click()
                expect(page.locator("#assistant .assistant_history")).to_be_visible()
                page.get_by_role("button", name="Orders that came in this week").click()
                expect(page.locator("#assistant .assistant_answer p").first).to_have_text(ANSWER)
                expect(page.locator("#assistant .assistant_history")).to_be_hidden()
                self.assertEqual(self.errors, [])

    def test_a_wide_column_is_840_px_and_centred(self):
        for width in (1000, 1280, 1920):
            with self.subTest(width=width):
                page = self.open_state("answered", width)
                column = page.locator("#assistant .assistant_body").bounding_box()
                self.assertEqual(column["width"], 840)
                self.assertAlmostEqual(column["x"], (width - 840) / 2, delta=1)
        page = self.open_state("answered", 900)
        self.assertLess(page.locator("#assistant .assistant_body").bounding_box()["width"], 840)

    def test_a_narrow_page_keeps_the_past_conversations_in_a_popover(self):
        page = self.open_state("answered", 390)
        expect(page.locator("#assistant .assistant_history")).to_be_hidden()
        page.get_by_role("button", name="Past conversations").click()
        expect(page.locator("#assistant .assistant_history")).to_be_visible()
        page.keyboard.press("Escape")
        expect(page.locator("#assistant .assistant_history")).to_be_hidden()
        self.assertEqual(self.errors, [])


if __name__ == "__main__":
    unittest.main()
