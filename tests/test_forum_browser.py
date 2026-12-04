"""Browser checks of the forum, in the headless Chromium of Playwright.

The Reply button of a comment must keep an unsent comment. Finding 3 of the review
of PR 91: clicking Reply overwrote the typed text with the mention.
An unsent comment stays with its post when the post opens again. Finding 1 of round 2 of PR 91.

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
SKETCH = (ROOT / "patterns" / "communication" / "forum" / "sketch.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class ForumBrowserTest(unittest.TestCase):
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

    def open_post(self, width):
        context = self.browser.new_context(viewport={"width": width, "height": 844})
        self.addCleanup(context.close)
        page = context.new_page()
        self.errors = []
        page.on("pageerror", lambda error: self.errors.append(str(error)))
        page.goto(f"{SKETCH}#post")
        expect(page.locator("#forum_post_title")).to_have_text("Which stops get the paper notice first?")
        return page

    def test_reply_keeps_the_typed_comment(self):
        for width in (390, 1280):
            with self.subTest(width=width):
                page = self.open_post(width)
                field = page.get_by_role("textbox", name="Comment")
                field.fill("My plan for the notices.")
                page.locator('[data-reply="Sam Kim"]').click()
                expect(field).to_have_value("@Sam Kim My plan for the notices.")
                self.assertEqual(self.errors, [])

    def test_an_unsent_comment_stays_with_its_post(self):
        for width in (390, 1280):
            with self.subTest(width=width):
                page = self.open_post(width)
                field = page.get_by_role("textbox", name="Comment")
                field.fill("A draft comment that stays.")
                page.get_by_role("link", name="Posts").click()
                expect(page).to_have_url(f"{SKETCH}#list")
                page.locator('[data-show-post="notice"]').first.click()
                expect(page).to_have_url(f"{SKETCH}#post")
                expect(field).to_have_value("A draft comment that stays.")
                # Another post has its own field, and Send clears only the draft of its post.
                page.get_by_role("link", name="Posts").click()
                page.locator('[data-show-post="late"]').first.click()
                expect(field).to_have_value("")
                page.get_by_role("link", name="Posts").click()
                page.locator('[data-show-post="notice"]').first.click()
                expect(field).to_have_value("A draft comment that stays.")
                field.press("ControlOrMeta+Enter")
                expect(field).to_have_value("")
                page.get_by_role("link", name="Posts").click()
                page.locator('[data-show-post="notice"]').first.click()
                expect(field).to_have_value("")
                self.assertEqual(self.errors, [])


if __name__ == "__main__":
    unittest.main()
