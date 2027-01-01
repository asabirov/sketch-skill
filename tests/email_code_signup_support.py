import os
import pathlib
import unittest

try:
    from playwright.sync_api import Error as PlaywrightError
    from playwright.sync_api import expect, sync_playwright
except ImportError:
    PlaywrightError = expect = sync_playwright = None

from browser_fonts import GEIST_FONT_FACE, wait_for_geist

ROOT = pathlib.Path(__file__).parents[1]
PATTERN = ROOT / "patterns" / "account" / "email-code-signup"
SKETCH = (PATTERN / "sketch-centered.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"
STATES = ("centered-email", "centered-error", "centered-loading", "centered-slow-network",
          "centered-long-text", "centered-code", "centered-success")
SIZES = ((390, 844), (844, 390), (820, 1180), (1280, 800), (1920, 1080),
         (360, 800), (466, 678), (984, 1016), (1536, 864), (2560, 1440))
DEVICES = ("Galaxy Z Fold 7", "Galaxy Z Fold 7 Cover", "Galaxy Z Flip 7", "Galaxy Z Flip 7 Cover")
DUO = ((466, 678), (890, 626))


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class EmailCodeSignupBrowserCase(unittest.TestCase):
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

    def open(self, options, state):
        context = self.browser.new_context(**options, timezone_id="UTC")
        self.addCleanup(context.close)
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(f"{SKETCH}#{state}")
        wait_for_geist(page)
        expect(page.locator(f'section[data-state="{state}"]')).to_be_visible()
        return page, errors

    def screens(self):
        touch = {"device_scale_factor": 3, "is_mobile": True, "has_touch": True}
        screens = [(f"{w}x{h}", {"viewport": {"width": w, "height": h}}) for w, h in SIZES]
        screens += [(name, {key: value for key, value in self.playwright.devices[name].items()
                            if key != "default_browser_type"}) for name in DEVICES]
        return screens + [(f"iPhone Duo {w}x{h}", {"viewport": {"width": w, "height": h}, **touch})
                          for w, h in DUO]


class EmailCodeSignupAddressCase(EmailCodeSignupBrowserCase):
    SCREEN_SLICE = slice(None)

    def screens(self):
        return super().screens()[self.SCREEN_SLICE]

    def test_a_typed_address_with_a_quote_and_an_angle_bracket_stays_text(self):
        address = '"team"<x>@example.com'
        for label, options in self.screens():
            with self.subTest(screen=label):
                page, errors = self.open(options, "centered-email")
                section = page.locator('section[data-state="centered-email"]')
                section.get_by_label("Email").fill(address)
                section.get_by_role("button", name="Send code", exact=True).click()
                loading = page.locator('section[data-state="centered-loading"]')
                expect(loading).to_be_visible()
                expect(loading.get_by_label("Email")).to_have_value(address)
                code = page.locator('section[data-state="centered-code"]')
                expect(code).to_be_visible()
                expect(code.locator(".cen_sub")).to_have_text(f"We sent a six-digit code to {address}.")
                expect(code.locator("x")).to_have_count(0)
                self.assertEqual(errors, [])
