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


class EmailCodeSignupRecordTest(unittest.TestCase):
    def test_the_centered_variation_lists_its_seven_states(self):
        record = (PATTERN / "pattern.md").read_text(encoding="utf-8")
        section = record.split("### `centered`", 1)[1].split("\n## ", 1)[0]
        states = section.split("#### States", 1)[1].split("#### Transitions", 1)[0]
        listed = re.findall(r"^- `([a-z0-9-]+)`:", states, re.M)
        self.assertEqual(tuple(listed), STATES)
        sketch = (PATTERN / "sketch-centered.html").read_text(encoding="utf-8")
        self.assertEqual(tuple(re.findall(r'data-state="([a-z0-9-]+)"', sketch)), STATES)


class EmailCodeSignupBrowserTest(unittest.TestCase):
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

    def test_each_state_opens_without_a_script_error_or_sideways_scroll(self):
        for width, height in ((390, 844), (1280, 800)):
            for state in STATES:
                with self.subTest(width=width, state=state):
                    page, errors = self.open({"viewport": {"width": width, "height": height}}, state)
                    self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), width)
                    self.assertEqual(errors, [])

    def test_send_code_with_an_empty_field_opens_the_error_state(self):
        for label, options in self.screens():
            with self.subTest(screen=label):
                page, errors = self.open(options, "centered-email")
                section = page.locator('section[data-state="centered-email"]')
                button = section.get_by_role("button", name="Send code", exact=True)
                expect(button).to_be_enabled()
                button.click()
                error = page.locator('section[data-state="centered-error"]')
                expect(error).to_be_visible()
                expect(error.get_by_role("alert")).to_have_text("Error: Enter an address like name@example.com.")
                expect(error.get_by_label("Email")).to_have_value("")
                self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), page.evaluate("innerWidth"))
                self.assertEqual(errors, [])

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

    def test_an_invalid_address_stays_in_the_error_field(self):
        address = "misspelled@example"
        for label, options in self.screens():
            with self.subTest(screen=label):
                page, errors = self.open(options, "centered-email")
                section = page.locator('section[data-state="centered-email"]')
                section.get_by_label("Email").fill(address)
                section.get_by_role("button", name="Send code", exact=True).click()
                error = page.locator('section[data-state="centered-error"]')
                expect(error).to_be_visible()
                expect(error.get_by_role("alert")).to_have_text("Error: Enter an address like name@example.com.")
                expect(error.get_by_label("Email")).to_have_value(address)
                expect(error.get_by_label("Email")).to_have_attribute("aria-invalid", "true")
                self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
