import os
import pathlib
import unittest

try:
    from playwright.sync_api import Error as PlaywrightError
    from playwright.sync_api import expect, sync_playwright
except ImportError:
    sync_playwright = None

ROOT = pathlib.Path(__file__).parents[1]
SKETCH = (ROOT / "patterns" / "communication" / "page-feedback" / "sketch.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"
DRAFT = "Please keep the summary visible while I filter records."


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class PageFeedbackBrowserTest(unittest.TestCase):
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

    def open(self, state, query=""):
        context = self.browser.new_context(viewport={"width": 1280, "height": 800}, timezone_id="UTC")
        self.addCleanup(context.close)
        page = context.new_page()
        page.goto(f"{SKETCH}{query}#{state}")
        expect(page.locator(f'section[data-state="{state}"]')).to_be_visible()
        return page

    def test_send_blocks_a_second_send_and_ends_in_sent(self):
        page = self.open("writing")
        page.locator('section[data-state="writing"]').get_by_role("button", name="Send").click()
        sending = page.locator('section[data-state="sending"]')
        expect(sending).to_be_visible()
        expect(sending.get_by_role("button", name="Sending…")).to_be_disabled()
        expect(sending.get_by_role("button", name="Cancel")).to_be_disabled()
        box = sending.get_by_role("textbox", name="Feedback")
        expect(box).to_have_value(DRAFT)
        expect(box).not_to_be_editable()
        page.keyboard.press("Control+Enter")
        page.keyboard.press("Escape")
        expect(sending).to_be_visible()
        sent = page.locator('section[data-state="sent"]')
        expect(sent.get_by_role("heading", name="Thanks for your feedback")).to_be_visible()
        sent.get_by_role("button", name="Done").click()
        page.locator('section[data-state="closed"]').get_by_role("button", name="Feedback").click()
        expect(page.locator('section[data-state="empty"]').get_by_role("textbox", name="Feedback")).to_have_value("")

    def test_a_failed_send_keeps_the_draft_and_a_second_send_succeeds(self):
        page = self.open("writing", "?send=fail")
        page.locator('section[data-state="writing"]').get_by_role("button", name="Send").click()
        failed = page.locator('section[data-state="send-error"]')
        expect(failed.get_by_role("alert")).to_be_visible()
        expect(failed.get_by_role("textbox", name="Feedback")).to_have_value(DRAFT)
        failed.get_by_role("button", name="Send").click()
        expect(page.locator('section[data-state="sending"]')).to_be_visible()
        expect(page.locator('section[data-state="sent"]')).to_be_visible()

    def test_feedback_opens_on_the_first_click_from_a_destination(self):
        for state in ("support", "documents"):
            with self.subTest(state=state):
                page = self.open(state)
                page.locator(f'section[data-state="{state}"]').get_by_role("button", name="Feedback").click()
                expect(page.locator('section[data-state="empty"]')).to_be_visible()
                expect(page.get_by_role("dialog", name="Page feedback")).to_be_visible()
