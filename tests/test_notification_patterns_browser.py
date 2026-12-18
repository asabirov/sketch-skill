"""Browser checks of the notification patterns, in the headless Chromium of Playwright.

These cover the six findings of the first review of PR 93, the nine findings of the second review, the two findings of the third review, and the finding of the fourth review.
Each sketch keeps one list of records, and each state draws itself from that list. The tests of the second
review change a record in one state and read the result in another state.

Install: pip install -r requirements-dev.txt && python3 -m playwright install chromium
Without Playwright or its browser, these tests skip. With REQUIRE_BROWSER_TESTS=1, they fail instead.
"""
import os
import pathlib
import re
import unittest

try:
    from playwright.sync_api import Error as PlaywrightError
    from playwright.sync_api import expect, sync_playwright
except ImportError:
    sync_playwright = None

from browser_fonts import GEIST_FONT_FACE, wait_for_geist

ROOT = pathlib.Path(__file__).parents[1]
TOAST = (ROOT / "patterns" / "notices" / "toast" / "sketch.html").as_uri()
INBOX = (ROOT / "patterns" / "notifications" / "inbox" / "sketch.html").as_uri()
PANEL = (ROOT / "patterns" / "notifications" / "notification-panel" / "sketch.html").as_uri()
PANEL_BY_DAY = (ROOT / "patterns" / "notifications" / "notification-panel" / "sketch-by-day.html").as_uri()
PANEL_GROUPED = (ROOT / "patterns" / "notifications" / "notification-panel" / "sketch-grouped.html").as_uri()
SETTINGS = (ROOT / "patterns" / "settings" / "notification-settings" / "sketch.html").as_uri()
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

    def open(self, url, state, clock=False):
        context = self.browser.new_context(viewport={"width": 390, "height": 844})
        self.addCleanup(context.close)
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        if clock:
            page.clock.install()
        self.errors = []
        page.on("pageerror", lambda error: self.errors.append(str(error)))
        page.goto(url if state is None else f"{url}#{state}")
        wait_for_geist(page)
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

    # The second review of PR 93.
    def choose_view(self, page, state, view):
        section = page.locator(f'section[data-state="{state}"]')
        section.locator('.inbox_view[data-menu="view"]').click()
        section.locator(f'.inbox_menu[data-name="view"] [data-view="{view}"]').click()

    def act_on_row(self, section, record, name):
        row = section.locator(f'.inbox_row[data-id="{record}"]')
        row.hover()
        row.get_by_role("button", name=name).click()

    def test_finding_1_an_unarchived_row_reaches_the_inbox(self):
        page = self.open(INBOX, "view-archived")
        archived = page.locator('section[data-state="view-archived"]')
        self.act_on_row(archived, "domain", "Unarchive")
        expect(archived.locator('.inbox_row[data-id="domain"]')).to_be_hidden()
        self.choose_view(page, "view-archived", "inbox")
        inbox = page.locator('section[data-state="panel-open"]')
        expect(inbox).to_be_visible()
        expect(inbox.locator('.inbox_row[data-id="domain"]')).to_be_visible()
        self.assertEqual(self.errors, [])

    def test_finding_1_an_unsnoozed_row_reaches_the_inbox(self):
        page = self.open(INBOX, "view-snoozed")
        snoozed = page.locator('section[data-state="view-snoozed"]')
        self.act_on_row(snoozed, "plan", "Unsnooze")
        expect(snoozed.locator('.inbox_row[data-id="plan"]')).to_be_hidden()
        self.choose_view(page, "view-snoozed", "inbox")
        inbox = page.locator('section[data-state="panel-open"]')
        expect(inbox).to_be_visible()
        expect(inbox.locator('.inbox_row[data-id="plan"]')).to_be_visible()
        expect(inbox.locator('.inbox_row[data-id="plan"] [data-until]')).to_be_hidden()
        self.assertEqual(self.errors, [])

    def test_finding_2_archive_read_moves_the_read_rows(self):
        page = self.open(INBOX, "panel-open")
        section = page.locator('section[data-state="panel-open"]')
        section.locator('[data-menu="more"]').click()
        section.locator('.inbox_menu[data-name="more"] [data-act="archive-read"]').click()
        expect(section.locator('.inbox_row[data-id="days"]')).to_be_hidden()
        expect(section.locator('.inbox_row[data-id="plan"]')).to_be_visible()
        self.choose_view(page, "panel-open", "archived")
        archived = page.locator('section[data-state="view-archived"]')
        expect(archived.locator('.inbox_row[data-id="days"]')).to_be_visible()
        expect(archived.locator('.inbox_row[data-id="domain"]')).to_be_visible()
        self.assertEqual(self.errors, [])

    def test_finding_3_archive_all_keeps_each_record_in_archived(self):
        page = self.open(INBOX, "panel-open")
        section = page.locator('section[data-state="panel-open"]')
        section.locator('[data-menu="more"]').click()
        section.locator('.inbox_menu[data-name="more"] [data-act="archive-all"]').click()
        empty = page.locator('section[data-state="empty"]')
        expect(empty).to_be_visible()
        self.choose_view(page, "empty", "archived")
        archived = page.locator('section[data-state="view-archived"]')
        expect(archived.locator(".inbox_row:not([hidden])")).to_have_count(5)
        self.choose_view(page, "view-archived", "inbox")
        inbox = page.locator('section[data-state="panel-open"]')
        expect(inbox.locator(".inbox_row:not([hidden])")).to_have_count(0)
        expect(inbox.locator(".inbox_none")).to_be_visible()
        self.assertEqual(self.errors, [])

    def test_finding_4_unread_only_from_archived_opens_the_inbox(self):
        page = self.open(INBOX, "view-archived")
        self.choose_view(page, "view-archived", "unread")
        inbox = page.locator('section[data-state="panel-open"]')
        expect(inbox).to_be_visible()
        expect(inbox.locator(".inbox_view")).to_contain_text("Inbox")
        for record in ("plan", "nord", "may"):
            expect(inbox.locator(f'.inbox_row[data-id="{record}"]')).to_be_visible()
        expect(inbox.locator('.inbox_row[data-id="days"]')).to_be_hidden()
        expect(inbox.locator('.inbox_menu[data-name="view"] [data-view="unread"]')).to_have_attribute("aria-checked", "true")
        self.assertEqual(self.errors, [])

    def test_finding_5_mark_all_as_read_survives_the_preferences_page(self):
        page = self.open(INBOX, "panel-open")
        section = page.locator('section[data-state="panel-open"]')
        section.locator('[data-menu="more"]').click()
        section.locator('.inbox_menu[data-name="more"] [data-act="read-all"]').click()
        expect(page.locator('section[data-state="all-read"]')).to_be_visible()
        page.locator('section[data-state="all-read"] [data-go="preferences"]').click()
        expect(page.locator('section[data-state="preferences"]')).to_be_visible()
        page.locator('section[data-state="preferences"]').get_by_role("button", name="Back to the list").click()
        inbox = page.locator('section[data-state="panel-open"]')
        expect(inbox).to_be_visible()
        expect(inbox.locator(".inbox_row:not([hidden]):not(.is-read)")).to_have_count(0)
        expect(inbox.locator(".inbox_count")).to_be_hidden()
        expect(inbox.locator(".inbox_button")).to_have_attribute("aria-label", "Inbox")
        self.assertEqual(self.errors, [])

    def test_finding_6_archive_all_keeps_the_bell_empty_in_the_grouped_panel(self):
        page = self.open(PANEL_GROUPED, "grouped-panel-open")
        page.locator('section[data-state="grouped-panel-open"]').get_by_role("button", name="Archive all").click()
        expect(page.locator('section[data-state="archive-all-done"]')).to_be_visible()
        page.keyboard.press("Escape")
        closed = page.locator('section[data-state="grouped-closed"]')
        expect(closed).to_be_visible()
        expect(closed.locator(".panel_bell")).to_have_attribute("aria-label", "Notifications")
        closed.locator(".panel_bell").click()
        opened = page.locator('section[data-state="grouped-panel-open"]')
        expect(opened).to_be_visible()
        expect(opened.locator(".panel_list > li")).to_have_count(0)
        expect(opened.locator(".panel_none")).to_be_visible()
        expect(opened.locator(".panel_bell")).to_have_attribute("aria-label", "Notifications")
        self.assertEqual(self.errors, [])

    def test_finding_7_a_dismissed_notification_keeps_the_closed_bell_count(self):
        page = self.open(PANEL_BY_DAY, "by-day-panel-open")
        section = page.locator('section[data-state="by-day-panel-open"]')
        section.get_by_role("button", name="Dismiss this notification").first.click()
        expect(section.locator(".panel_bell")).to_have_attribute("aria-label", "Notifications, 2")
        page.keyboard.press("Escape")
        closed = page.locator('section[data-state="by-day-closed"]')
        expect(closed).to_be_visible()
        expect(closed.locator(".panel_bell")).to_have_attribute("aria-label", "Notifications, 2")
        closed.locator(".panel_bell").click()
        opened = page.locator('section[data-state="by-day-panel-open"]')
        expect(opened.locator(".panel_row")).to_have_count(2)
        expect(opened.locator(".panel_bell")).to_have_attribute("aria-label", "Notifications, 2")
        self.assertEqual(self.errors, [])

    def test_finding_8_a_closed_toast_stays_closed_when_the_stack_closes(self):
        page = self.open(TOAST, "stack-open")
        section = page.locator('section[data-state="stack-open"]')
        section.locator(".toast_was_front").get_by_role("button", name="Close").click()
        expect(section.locator(".toast_was_front")).to_be_hidden()
        page.mouse.move(10, 10)
        closed = page.locator('section[data-state="stack"]')
        expect(closed).to_be_visible()
        expect(closed.locator(".toast_was_front")).to_be_hidden()
        expect(closed.locator(".toast_row_back")).to_be_hidden()
        self.assertEqual(self.errors, [])

    def test_finding_9_the_count_follows_the_toasts_that_remain(self):
        page = self.open(TOAST, "stack-open")
        section = page.locator('section[data-state="stack-open"]')
        section.get_by_role("button", name="Undo").click()
        page.mouse.move(10, 10)
        closed = page.locator('section[data-state="stack"]')
        expect(closed).to_be_visible()
        expect(closed.locator(".toast_count")).to_have_text("+1")
        expect(closed.locator(".toast_count")).to_have_attribute("aria-label", "1 more notice")
        self.assertEqual(self.errors, [])

    def test_archive_all_keeps_the_bell_empty_in_the_base_panel(self):
        page = self.open(PANEL, "panel-open")
        page.locator('section[data-state="panel-open"]').get_by_role("button", name="Archive all").click()
        done = page.locator('section[data-state="archive-all-done"]')
        expect(done).to_be_visible()
        expect(done.locator(".panel_list > li")).to_have_count(0)
        expect(done.locator(".panel_bell")).to_have_attribute("aria-label", "Notifications")
        self.assertEqual(self.errors, [])

    # The third review of PR 93.
    def test_third_review_finding_1_a_row_marked_unread_stays_unread_when_all_read_reopens(self):
        page = self.open(INBOX, "panel-open")
        section = page.locator('section[data-state="panel-open"]')
        section.locator('[data-menu="more"]').click()
        section.locator('.inbox_menu[data-name="more"] [data-act="read-all"]').click()
        all_read = page.locator('section[data-state="all-read"]')
        expect(all_read).to_be_visible()
        self.act_on_row(all_read, "plan", "Mark as unread")
        expect(all_read.locator(".inbox_count")).to_have_text("1")
        page.keyboard.press("Escape")
        closed = page.locator('section[data-state="closed-read"]')
        expect(closed).to_be_visible()
        closed.locator(".inbox_button").click()
        reopened = page.locator('section[data-state="all-read"]')
        expect(reopened).to_be_visible()
        expect(reopened.locator('.inbox_row[data-id="plan"]')).not_to_have_class(re.compile(r"\bis-read\b"))
        expect(reopened.locator('.inbox_row[data-id="nord"]')).to_have_class(re.compile(r"\bis-read\b"))
        expect(reopened.locator(".inbox_count")).to_be_visible()
        expect(reopened.locator(".inbox_count")).to_have_text("1")
        self.assertEqual(self.errors, [])

    def archive_invoice_1042(self, page):
        page.locator('section[data-state="none"] li', has_text="Invoice 1042").get_by_role("button", name="Archive").click()
        undo = page.locator('section[data-state="undo"]')
        expect(undo).to_be_visible()
        return undo

    def assert_stack_without_the_archived_toast(self, page, undo):
        undo.get_by_role("button", name="Copy link").click()
        stack = page.locator('section[data-state="stack"]')
        expect(stack).to_be_visible()
        expect(stack.locator(".toast_was_front")).to_be_hidden()
        expect(stack.locator(".toast_count")).to_have_text("+1")
        self.assertEqual(self.errors, [])

    def test_third_review_finding_2_a_toast_closed_outside_the_stack_stays_closed(self):
        page = self.open(TOAST, "none")
        undo = self.archive_invoice_1042(page)
        undo.get_by_role("button", name="Close").click()
        expect(undo.locator(".toast_note")).to_be_hidden()
        self.assert_stack_without_the_archived_toast(page, undo)

    def test_third_review_finding_2_a_toast_that_times_out_stays_closed(self):
        page = self.open(TOAST, "none", clock=True)
        undo = self.archive_invoice_1042(page)
        page.clock.run_for(11000)
        expect(undo.locator(".toast_note")).to_be_hidden()
        self.assert_stack_without_the_archived_toast(page, undo)

    # The fourth review of PR 93.
    def test_fourth_review_the_archived_view_counts_its_unread_records(self):
        page = self.open(INBOX, "panel-open")
        section = page.locator('section[data-state="panel-open"]')
        self.act_on_row(section, "plan", "Archive")
        self.choose_view(page, "panel-open", "archived")
        archived = page.locator('section[data-state="view-archived"]')
        expect(archived).to_be_visible()
        expect(archived.locator('.inbox_row[data-id="plan"] .inbox_dot')).to_be_attached()
        expect(archived.locator(".inbox_count")).to_be_visible()
        expect(archived.locator(".inbox_count")).to_have_text("1")
        self.assertEqual(self.errors, [])

    def test_fourth_review_the_archived_view_has_no_count_without_unread_records(self):
        page = self.open(INBOX, "view-archived")
        archived = page.locator('section[data-state="view-archived"]')
        expect(archived.locator(".inbox_count")).to_be_hidden()
        self.assertEqual(self.errors, [])

    def test_fourth_review_a_folded_row_draws_its_words_from_its_records(self):
        page = self.open(PANEL_GROUPED, "grouped-arrival")
        row = page.locator('section[data-state="grouped-arrival"] .panel_row[data-id="comments"]')
        expect(row.locator(".panel_title")).to_have_text("4 comments on the plan for June")
        expect(row.locator(".panel_who")).to_have_text("Ada Novak, Mara Lindqvist and 2 others")
        page.evaluate("records.ada.archived = true; records.tomas.archived = true; render_all()")
        expect(row.locator(".panel_title")).to_have_text("2 comments on the plan for June")
        expect(row.locator(".panel_who")).to_have_text("Mara Lindqvist and Jonas Berg")
        expect(row.locator(".panel_inner > li")).to_have_count(2)
        expect(page.locator('section[data-state="grouped-arrival"] .panel_bell')).to_have_attribute("aria-label", "Notifications, 4")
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

    # The fifth review of PR 93.
    def row_1042(self, page, state):
        return page.locator(f'section[data-state="{state}"] li', has_text="Invoice 1042")

    def test_fifth_review_an_archived_invoice_stays_archived_in_error(self):
        page = self.open(TOAST, "none")
        undo = self.archive_invoice_1042(page)
        expect(self.row_1042(page, "undo")).to_be_hidden()
        undo.locator("li", has_text="Invoice 1041").get_by_role("button", name="Archive").click()
        expect(page.locator('section[data-state="error"]')).to_be_visible()
        expect(self.row_1042(page, "error")).to_be_hidden()
        expect(page.locator('section[data-state="error"] li', has_text="Invoice 1041")).to_be_visible()
        self.assertEqual(self.errors, [])

    def test_fifth_review_an_archived_invoice_stays_archived_while_a_send_works(self):
        page = self.open(TOAST, "none")
        undo = self.archive_invoice_1042(page)
        undo.locator("li", has_text="Invoice 1040").get_by_role("button", name="Send").click()
        expect(page.locator('section[data-state="loading"]')).to_be_visible()
        expect(self.row_1042(page, "loading")).to_be_hidden()
        expect(page.locator('section[data-state="loading-done"]')).to_be_visible(timeout=4000)
        expect(self.row_1042(page, "loading-done")).to_be_hidden()
        self.assertEqual(self.errors, [])

    def test_fifth_review_an_archived_invoice_stays_archived_after_its_toast_closes(self):
        page = self.open(TOAST, "none")
        undo = self.archive_invoice_1042(page)
        undo.get_by_role("button", name="Close").click()
        expect(undo.locator(".toast_note")).to_be_hidden()
        expect(self.row_1042(page, "undo")).to_be_hidden()
        undo.locator("li", has_text="Invoice 1041").get_by_role("button", name="Archive").click()
        expect(page.locator('section[data-state="error"]')).to_be_visible()
        expect(self.row_1042(page, "error")).to_be_hidden()
        page.locator('section[data-state="error"]').get_by_role("button", name="Close").click()
        expect(page.locator('section[data-state="none"]')).to_be_visible()
        expect(self.row_1042(page, "none")).to_be_hidden()
        self.assertEqual(self.errors, [])

    def test_fifth_review_an_undone_invoice_is_in_every_state_that_follows(self):
        page = self.open(TOAST, "none")
        undo = self.archive_invoice_1042(page)
        undo.get_by_role("button", name="Undo").click()
        expect(page.locator('section[data-state="undone"]')).to_be_visible()
        expect(self.row_1042(page, "undone")).to_be_visible()
        page.locator('section[data-state="undone"] li', has_text="Invoice 1041").get_by_role("button", name="Archive").click()
        expect(page.locator('section[data-state="error"]')).to_be_visible()
        expect(self.row_1042(page, "error")).to_be_visible()
        self.assertEqual(self.errors, [])

    def test_fifth_review_a_state_opened_from_outside_starts_from_its_own_records(self):
        page = self.open(TOAST, "error")
        expect(self.row_1042(page, "error")).to_be_visible()
        page.goto(f"{TOAST}#loading-done")
        expect(self.row_1042(page, "loading-done")).to_be_visible()
        page.goto(f"{TOAST}#undo")
        expect(self.row_1042(page, "undo")).to_be_hidden()
        self.assertEqual(self.errors, [])

    # The sixth review of PR 93: a second click plays the toast again and keeps the records.
    def archive_1042_then_fail_1041(self, page):
        undo = self.archive_invoice_1042(page)
        undo.locator("li", has_text="Invoice 1041").get_by_role("button", name="Archive").click()
        error = page.locator('section[data-state="error"]')
        expect(error).to_be_visible()
        return error

    def test_sixth_review_a_second_copy_link_in_the_stack_keeps_the_undone_row(self):
        page = self.open(TOAST, "stack-open")
        open_stack = page.locator('section[data-state="stack-open"]')
        open_stack.get_by_role("button", name="Undo").click()
        expect(self.row_1042(page, "stack-open")).to_be_visible()
        page.mouse.move(10, 10)
        closed = page.locator('section[data-state="stack"]')
        expect(closed).to_be_visible()
        closed.get_by_role("button", name="Copy link").click()
        expect(closed).to_be_visible()
        expect(self.row_1042(page, "stack")).to_be_visible()
        expect(closed.locator(".toast_was_front")).to_be_hidden()
        expect(closed.locator(".toast_count")).to_have_text("+1")
        self.assertEqual(self.errors, [])

    def test_sixth_review_a_second_archive_in_error_keeps_the_archived_row(self):
        page = self.open(TOAST, "none")
        error = self.archive_1042_then_fail_1041(page)
        error.locator("li", has_text="Invoice 1041").get_by_role("button", name="Archive").click()
        expect(error).to_be_visible()
        expect(error.locator(".sketch-error")).to_be_visible()
        expect(self.row_1042(page, "error")).to_be_hidden()
        self.assertEqual(self.errors, [])

    def test_sixth_review_a_second_send_keeps_the_archived_row_while_it_works_and_after(self):
        page = self.open(TOAST, "none")
        undo = self.archive_invoice_1042(page)
        undo.locator("li", has_text="Invoice 1040").get_by_role("button", name="Send").click()
        loading = page.locator('section[data-state="loading"]')
        expect(loading).to_be_visible()
        loading.locator("li", has_text="Invoice 1040").get_by_role("button", name="Send").click()
        expect(loading).to_be_visible()
        expect(self.row_1042(page, "loading")).to_be_hidden()
        expect(page.locator('section[data-state="loading-done"]')).to_be_visible(timeout=4000)
        expect(self.row_1042(page, "loading-done")).to_be_hidden()
        self.assertEqual(self.errors, [])

    def test_sixth_review_a_second_copy_link_in_plain_keeps_the_archived_row(self):
        page = self.open(TOAST, "none")
        error = self.archive_1042_then_fail_1041(page)
        error.get_by_role("button", name="Close").click()
        none = page.locator('section[data-state="none"]')
        expect(none).to_be_visible()
        none.get_by_role("button", name="Copy link").click()
        plain = page.locator('section[data-state="plain"]')
        expect(plain).to_be_visible()
        plain.get_by_role("button", name="Copy link").click()
        expect(plain.locator(".toast_front")).to_be_visible()
        expect(self.row_1042(page, "plain")).to_be_hidden()
        self.assertEqual(self.errors, [])

    # The seventh review of PR 93: the first open of the file has no hash, and a click on the open state still plays it again.
    def test_seventh_review_copy_link_plays_again_when_the_file_opens_without_a_state(self):
        for state in (None, "x"):
            with self.subTest(state=state):
                page = self.open(TOAST, state)
                stack = page.locator('section[data-state="stack"]')
                expect(stack).to_be_visible()
                page.evaluate("""() => {
                    window.replays = 0;
                    new MutationObserver(list => list.forEach(change => {
                        if ((change.oldValue || '').includes('is-before')) window.replays += 1;
                    })).observe(document.querySelector('[data-state="stack"]'), {attributes: true, attributeFilter: ['class'], attributeOldValue: true, subtree: true});
                }""")
                stack.get_by_role("button", name="Copy link").click()
                self.assertGreater(page.evaluate("window.replays"), 0)
                expect(stack).to_be_visible()
                expect(stack.locator(".toast_count")).to_have_text("+2")
                self.assertEqual(self.errors, [])


if __name__ == "__main__":
    unittest.main()
