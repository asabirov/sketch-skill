"""Browser checks of the doom-scrolling feed, in the headless Chromium of Playwright.

The feed must load more than one batch on its own. Finding 4 of the review of PR 87:
the observer did not watch the new sentinel, so the feed stopped after one batch.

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
SKETCH = (ROOT / "library" / "communication" / "doom-scrolling-feed" / "sketch.html").as_uri()
# Each batch that loads adds three posts, then a new sentinel.
BATCH = 3
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class DoomScrollingFeedBrowserTest(unittest.TestCase):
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

    def test_the_feed_loads_at_least_two_batches(self):
        context = self.browser.new_context(viewport={"width": 390, "height": 844})
        self.addCleanup(context.close)
        page = context.new_page()
        page.goto(f"{SKETCH}#feed")
        section = page.locator('section[data-state="feed"]')
        expect(section).to_be_visible()
        posts = section.locator(".feed_post")
        initial = posts.count()
        for batch in (1, 2):
            section.locator(".feed_sentinel").first.scroll_into_view_if_needed()
            expect(posts).to_have_count(initial + batch * BATCH)
        self.assertGreaterEqual(posts.count(), initial + 2 * BATCH)


if __name__ == "__main__":
    unittest.main()
