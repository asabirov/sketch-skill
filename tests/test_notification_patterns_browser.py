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

    def test_archive_moves_a_row_to_the_archived_view(self):
        page = self.open(INBOX, "panel-open")
        section = page.locator('section[data-state="panel-open"]')
        nord = section.locator('.inbox_row[data-id="nord"]')
        nord.hover()
        nord.get_by_role("button", name="Archive").click()
        expect(section.locator('.inbox_row[data-id="nord"]')).to_be_hidden()
        section.locator('.inbox_view[data-menu="view"]').click()
        section.locator('.inbox_menu[data-name="view"] [data-view="archived"]').click()
        archived = page.locator('section[data-state="view-archived"]')
        expect(archived).to_be_visible()
        expect(archived.locator('.inbox_row[data-id="nord"]')).to_be_visible()
        expect(archived.locator('.inbox_row[data-id="domain"]')).to_be_visible()
        self.assertEqual(self.errors, [])

    def test_unarchive_returns_a_row_to_the_inbox(self):
        page = self.open(INBOX, "panel-open")
        section = page.locator('section[data-state="panel-open"]')
        nord = section.locator('.inbox_row[data-id="nord"]')
        nord.hover()
        nord.get_by_role("button", name="Archive").click()
        section.locator('.inbox_view[data-menu="view"]').click()
        section.locator('.inbox_menu[data-name="view"] [data-view="archived"]').click()
        archived = page.locator('section[data-state="view-archived"]')
        expect(archived).to_be_visible()
        nord_archived = archived.locator('.inbox_row[data-id="nord"]')
        nord_archived.hover()
        nord_archived.get_by_role("button", name="Unarchive").click()
        expect(archived.locator('.inbox_row[data-id="nord"]')).to_be_hidden()
        archived.locator('.inbox_view[data-menu="view"]').click()
        archived.locator('.inbox_menu[data-name="view"] [data-view="inbox"]').click()
        inbox = page.locator('section[data-state="panel-open"]')
        expect(inbox).to_be_visible()
        expect(inbox.locator('.inbox_row[data-id="nord"]')).to_be_visible()
        self.assertEqual(self.errors, [])

    def test_snooze_moves_a_row_to_the_snoozed_view(self):
        page = self.open(INBOX, "panel-open")
        section = page.locator('section[data-state="panel-open"]')
        may = section.locator('.inbox_row[data-id="may"]')
        may.hover()
        may.get_by_role("button", name="Snooze").click()
        section.locator('.inbox_menu[data-name="snooze"] [data-act="snooze-to"]').first.click()
        expect(section.locator('.inbox_row[data-id="may"]')).to_be_hidden()
        section.locator('.inbox_view[data-menu="view"]').click()
        section.locator('.inbox_menu[data-name="view"] [data-view="snoozed"]').click()
        snoozed = page.locator('section[data-state="view-snoozed"]')
        expect(snoozed).to_be_visible()
        expect(snoozed.locator('.inbox_row[data-id="may"]')).to_be_visible()
        expect(snoozed.locator('.inbox_row[data-id="may"] [data-until]')).to_contain_text("Snoozed until")
        self.assertEqual(self.errors, [])

    def test_archive_keeps_the_closed_bell_count(self):
        page = self.open(PANEL, "panel-open")
        section = page.locator('section[data-state="panel-open"]')
        section.locator('.panel_row[data-id="domain"]').get_by_role("button", name="Archive this notification").click()
        expect(section.locator(".panel_list > li")).to_have_count(3)
        page.keyboard.press("Escape")
        closed = page.locator('section[data-state="closed"]')
        expect(closed).to_be_visible()
        expect(closed.locator(".panel_bell")).to_have_attribute("aria-label", "Notifications, 3")
        self.assertEqual(self.errors, [])

    def test_archived_row_stays_gone_when_a_group_opens(self):
        page = self.open(PANEL_GROUPED, "grouped-panel-open")
        section = page.locator('section[data-state="grouped-panel-open"]')
        section.locator('.panel_row[data-id="domain"]').get_by_role("button", name="Archive this notification").click()
        expect(section.locator(".panel_bell")).to_have_attribute("aria-label", "Notifications, 4")
        section.get_by_role("button", name="Show all").click()
        opened = page.locator('section[data-state="grouped-row-open"]')
        expect(opened).to_be_visible()
        expect(opened.locator('.panel_row[data-id="domain"]')).to_have_count(0)
        expect(opened.locator(".panel_bell")).to_have_attribute("aria-label", "Notifications, 4")
        self.assertEqual(self.errors, [])

    def test_a_paused_off_channel_keeps_its_off_status(self):
        page = self.open(SETTINGS, "overview")
        page.locator('section[data-state="overview"]').get_by_role("link", name="Email").click()
        expect(page).to_have_url(f"{SETTINGS}#channel")
        page.get_by_role("switch", name="Send email").click()
        page.locator('section[data-state="channel"]').get_by_role("link", name="Notifications").click()
        overview = page.locator('section[data-state="overview"]')
        expect(overview).to_be_visible()
        overview.get_by_role("switch", name="Pause notifications").click()
        summary = overview.locator('[data-summary]')
        expect(summary).to_have_text("Off")
        expect(summary).to_be_visible()
        self.assertEqual(self.errors, [])


if __name__ == "__main__":
    unittest.main()
