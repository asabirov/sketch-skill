"""Browser checks of the connected apps flow, in the headless Chromium of Playwright.

A disconnected app must connect again. Finding 2 of the review of PR 91: the
connect step returned early because the app entry still existed, and its key
stayed in `visit.gone`, so the success message showed but the row was absent.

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
SKETCH = (ROOT / "library" / "settings" / "connected-apps" / "sketch.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class ConnectedAppsBrowserTest(unittest.TestCase):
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

    def open_apps(self, width):
        context = self.browser.new_context(viewport={"width": width, "height": 844})
        self.addCleanup(context.close)
        page = context.new_page()
        self.errors = []
        page.on("pageerror", lambda error: self.errors.append(str(error)))
        page.goto(f"{SKETCH}#list")
        expect(page.get_by_role("button", name="Add app")).to_be_visible()
        return page

    def connect_mail_digest(self, page):
        page.get_by_role("button", name="Add app").click()
        expect(page).to_have_url(f"{SKETCH}#catalog")
        page.get_by_role("button", name="Mail Digest").click()
        expect(page).to_have_url(f"{SKETCH}#connect")
        page.get_by_role("button", name="Connect", exact=True).click()
        expect(page).to_have_url(f"{SKETCH}#connected")
        # After Connect, the reader gets the page of the new app. Its back link shows the list with the new row.
        connected = page.locator('section[data-state="connected"]')
        expect(connected.get_by_role("heading", name="Mail Digest", exact=True)).to_be_visible()
        expect(connected.get_by_text("Connected", exact=True).first).to_be_visible()
        expect(connected.get_by_role("button", name="Disconnect")).to_be_visible()
        expect(page.get_by_text("Mail Digest is connected.")).to_be_visible()
        connected.get_by_role("button", name="Connected apps").click()
        expect(page).to_have_url(f"{SKETCH}#list")
        expect(page.locator('section[data-state="list"] [data-row="mail"]')).to_be_visible()

    def disconnect_mail_digest(self, page):
        page.get_by_role("button", name="Disconnect Mail Digest").click()
        expect(page).to_have_url(f"{SKETCH}#confirm")
        page.get_by_role("button", name="Disconnect", exact=True).click()
        expect(page).to_have_url(f"{SKETCH}#disconnected")

    def test_connect_opens_the_page_of_the_new_app_from_its_address(self):
        page = self.open_apps(1280)
        page.goto(f"{SKETCH}#connected")
        page.reload()
        connected = page.locator('section[data-state="connected"]')
        expect(connected.get_by_role("heading", name="Mail Digest", exact=True)).to_be_visible()
        self.assertEqual(self.errors, [])

    def test_a_disconnected_app_connects_again(self):
        for width in (390, 1280):
            with self.subTest(width=width):
                page = self.open_apps(width)
                self.connect_mail_digest(page)
                self.disconnect_mail_digest(page)
                self.connect_mail_digest(page)
                expect(page.locator('section[data-state="list"] [data-row="mail"]')).to_be_visible()
                self.assertEqual(self.errors, [])


if __name__ == "__main__":
    unittest.main()
