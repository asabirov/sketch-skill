"""Browser checks of the feed, in the headless Chromium of Playwright.

The feed must load more than one batch on its own. Finding 4 of the review of PR 87:
the observer did not watch the new sentinel, so the feed stopped after one batch.
The reply field is on the page of the post, and the feed has none.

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
SKETCH = (ROOT / "library" / "communication" / "feed" / "sketch.html").as_uri()
# Each batch that loads adds three posts, then a new sentinel.
BATCH = 3
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class FeedBrowserTest(unittest.TestCase):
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

    def open_feed(self):
        context = self.browser.new_context(viewport={"width": 390, "height": 844})
        self.addCleanup(context.close)
        page = context.new_page()
        self.errors = []
        page.on("pageerror", lambda error: self.errors.append(str(error)))
        page.goto(f"{SKETCH}#feed")
        expect(page.locator("#feed .feed_post").first).to_be_visible()
        return page

    def test_the_feed_loads_at_least_two_batches(self):
        page = self.open_feed()
        posts = page.locator("#feed [data-row]")
        initial = posts.count()
        for batch in (1, 2):
            page.locator("#feed .feed_sentinel").scroll_into_view_if_needed()
            expect(posts).to_have_count(initial + batch * BATCH)
        self.assertGreaterEqual(posts.count(), initial + 2 * BATCH)
        self.assertEqual(self.errors, [])

    def test_the_reply_field_is_on_the_page_of_the_post(self):
        page = self.open_feed()
        row = page.locator('#feed [data-row="alerts"]')
        expect(page.locator("#feed [data-row] textarea")).to_have_count(0)
        row.get_by_role("button", name="Reply, 4 replies").click()
        expect(page).to_have_url(f"{SKETCH}#post")
        field = page.get_by_role("textbox", name="Reply to Ada Park")
        expect(field).to_be_focused()
        send = page.get_by_role("button", name="Reply", exact=True)
        expect(send).to_be_disabled()
        field.fill("The second network is slow too.")
        send.click()
        expect(page).to_have_url(f"{SKETCH}#reply-sent")
        expect(page.get_by_role("list", name="Replies").locator("li").first).to_contain_text("The second network is slow too.")
        page.get_by_role("link", name="Feed").click()
        expect(row.get_by_role("button", name="Reply, 5 replies")).to_be_visible()
        self.assertEqual(self.errors, [])

    def test_an_unsent_reply_stays_with_its_post(self):
        page = self.open_feed()
        row = page.locator('#feed [data-row="alerts"]')
        row.get_by_role("button", name="Reply, 4 replies").click()
        expect(page).to_have_url(f"{SKETCH}#post")
        field = page.get_by_role("textbox", name="Reply to Ada Park")
        field.fill("A draft reply that stays.")
        page.get_by_role("link", name="Feed").click()
        expect(page).to_have_url(f"{SKETCH}#feed")
        row.get_by_role("button", name="Reply, 4 replies").click()
        expect(page).to_have_url(f"{SKETCH}#post")
        expect(page.get_by_role("textbox", name="Reply to Ada Park")).to_have_value("A draft reply that stays.")
        self.assertEqual(self.errors, [])

if __name__ == "__main__":
    unittest.main()
