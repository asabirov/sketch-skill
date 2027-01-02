import pathlib
import unittest

from test_image_upload_modal_browser import CLS_OBSERVER, screens, skip_or_fail

try:
    from playwright.sync_api import Error as PlaywrightError
    from playwright.sync_api import expect, sync_playwright
except ImportError:
    sync_playwright = None

ROOT = pathlib.Path(__file__).parents[1]
PATTERN = ROOT / "patterns" / "data" / "checkout-one-page"
FILES = (
    ("sketch.html", "default", ""),
    ("sketch-summary-sidebar.html", "summary-sidebar-default", "summary-sidebar-"),
)


class CheckoutOnePageBrowserTest(unittest.TestCase):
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

    def open(self, options, filename, state):
        context = self.browser.new_context(timezone_id="UTC", **options)
        self.addCleanup(context.close)
        context.add_init_script(CLS_OBSERVER)
        page = context.new_page()
        page.clock.install()
        self.errors = []
        page.on("pageerror", lambda error: self.errors.append(str(error)))
        page.goto(f"{(PATTERN / filename).as_uri()}#{state}")
        return page

    def check(self, page):
        facts = page.evaluate("() => ({sideways: document.documentElement.scrollWidth > innerWidth, cls: window.um_cls})")
        self.assertFalse(facts["sideways"])
        self.assertLess(facts["cls"], 0.1)
        self.assertEqual(self.errors, [])

    def state(self, page, prefix, name):
        return page.locator(f'section[data-state="{prefix}{name}"]:not([hidden])')

    def amounts(self, page):
        return page.locator("section[data-state]:not([hidden]) .cop_amount:visible").all_text_contents()

    def assert_amounts(self, page, total):
        amounts = self.amounts(page)
        self.assertTrue(amounts)
        for amount in amounts:
            self.assertEqual(amount, total)

    def assert_fields(self, page, email, address):
        root = page.locator("section[data-state]:not([hidden])")
        expect(root.get_by_label("Email")).to_have_value(email)
        expect(root.get_by_label("Address")).to_have_value(address)

    def test_payment_keeps_the_entered_order_through_error_loading_and_success(self):
        for filename, start, prefix in FILES:
            for label, options in screens(self.playwright.devices):
                with self.subTest(file=filename, screen=label):
                    page = self.open(options, filename, start)
                    root = page.locator("section[data-state]:not([hidden])")
                    root.get_by_label("Email").fill("buyer@example.com")
                    root.get_by_label("Address").fill("9 Harbour Road")
                    root.get_by_role("button", name="Add a seat").click()
                    expect(root.locator("output")).to_have_text("9")
                    self.assert_amounts(page, "$3,027.36")
                    self.check(page)

                    root.get_by_role("button", name="Pay").click()
                    error = self.state(page, prefix, "error")
                    expect(error).to_be_visible()
                    expect(error.get_by_role("alert")).to_contain_text("declined")
                    expect(error.locator("output")).to_have_text("9")
                    self.assert_fields(page, "buyer@example.com", "9 Harbour Road")
                    self.assert_amounts(page, "$3,027.36")
                    self.check(page)

                    error.get_by_label("Card number").fill("4242 4242 4242 4242")
                    page.keyboard.press("Tab")
                    self.state(page, prefix, "error").get_by_role("button", name="Pay").click()
                    loading = self.state(page, prefix, "loading")
                    expect(loading).to_be_visible()
                    expect(loading.get_by_role("button", name="Processing…")).to_be_disabled()
                    expect(loading.locator("output")).to_have_text("9")
                    self.assert_fields(page, "buyer@example.com", "9 Harbour Road")
                    self.assert_amounts(page, "$3,027.36")
                    self.check(page)

                    page.clock.run_for(1500)
                    success = self.state(page, prefix, "success")
                    expect(success).to_be_visible()
                    expect(success).to_contain_text("Team, 9 seats, yearly")
                    expect(success).to_contain_text("$3,027.36")
                    expect(success).to_contain_text("A receipt goes to buyer@example.com.")
                    self.check(page)

    def test_redraw_and_receipt_keep_typed_characters(self):
        address = '12 Sample Street, unit "B" & co'
        email = 'buyer&"<team>@example.com'
        for filename, start, prefix in FILES:
            for label, options in screens(self.playwright.devices):
                with self.subTest(file=filename, screen=label):
                    page = self.open(options, filename, start)
                    root = page.locator("section[data-state]:not([hidden])")
                    root.get_by_label("Address").fill(address)
                    root.get_by_role("button", name="Add a seat").click()
                    expect(root.get_by_label("Address")).to_have_value(address)
                    self.check(page)

                    root.get_by_label("Email").fill(email)
                    root.get_by_label("Card number").fill("4242 4242 4242 4242")
                    page.keyboard.press("Tab")
                    page.locator("section[data-state]:not([hidden])").get_by_role("button", name="Pay").click()
                    expect(self.state(page, prefix, "loading")).to_be_visible()
                    page.clock.run_for(1500)
                    success = self.state(page, prefix, "success")
                    expect(success).to_be_visible()
                    expect(success.locator("p")).to_have_text(f"A receipt goes to {email}.")
                    self.check(page)


if __name__ == "__main__":
    unittest.main()
