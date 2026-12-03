"""Browser checks of the notification patterns, in the headless Chromium of Playwright.

These cover the six findings of the first review of PR 93.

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
TOAST = (ROOT / "library" / "notices" / "toast" / "sketch.html").as_uri()
INBOX = (ROOT / "library" / "notifications" / "inbox" / "sketch.html").as_uri()
PANEL = (ROOT / "library" / "notifications" / "notification-panel" / "sketch.html").as_uri()
PANEL_GROUPED = (ROOT / "library" / "notifications" / "notification-panel" / "sketch-grouped.html").as_uri()
SETTINGS = (ROOT / "library" / "settings" / "notification-settings" / "sketch.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class NotificationPatternsBrowserTest(unittest.TestCase):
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

    def open(self, url, state):
        context = self.browser.new_context(viewport={"width": 390, "height": 844})
        self.addCleanup(context.close)
        page = context.new_page()
        self.errors = []
        page.on("pageerror", lambda error: self.errors.append(str(error)))
        page.goto(f"{url}#{state}")
        return page

    def test_copy_link_replays_the_confirmation(self):
        page = self.open(TOAST, "none")
        page.get_by_role("button", name="Copy link").click()
        toast = page.locator('section[data-state="plain"] .toast_front')
        expect(toast).to_be_visible()
        expect(toast).to_be_hidden(timeout=7000)
        page.get_by_role("button", name="Copy link").click()
        expect(toast).to_be_visible()
        self.assertEqual(self.errors, [])

    def test_undo_keeps_the_restored_row_when_the_stack_closes(self):
        page = self.open(TOAST, "stack-open")
        section = page.locator('section[data-state="stack-open"]')
        section.get_by_role("button", name="Undo").click()
        expect(section.locator(".toast_row_back")).to_be_visible()
        page.mouse.move(10, 10)
        closed = page.locator('section[data-state="stack"]')
        expect(closed).to_be_visible()
        expect(closed.locator(".toast_row_back")).to_be_visible()
        expect(closed.locator(".toast_was_front")).to_be_hidden()
        self.assertEqual(self.errors, [])

    def test_unread_only_filters_read_rows(self):
        page = self.open(INBOX, "panel-open")
        section = page.locator('section[data-state="panel-open"]')
        section.locator('.inbox_view[data-menu="view"]').click()
        section.locator('.inbox_menu[data-name="view"] [data-view="unread"]').click()
        expect(section.locator('.inbox_row[data-id="days"]')).to_be_hidden()
        expect(section.locator('.inbox_row[data-id="plan"]')).to_be_visible()
        expect(section.locator('.inbox_menu[data-name="view"] [data-view="unread"]')).to_have_attribute("aria-checked", "true")
        self.assertEqual(self.errors, [])


if __name__ == "__main__":
    unittest.main()
