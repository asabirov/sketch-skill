import pathlib
import unittest

from test_image_upload_modal_browser import CLS_OBSERVER, screens, skip_or_fail

try:
    from playwright.sync_api import Error as PlaywrightError
    from playwright.sync_api import expect, sync_playwright
except ImportError:
    sync_playwright = None

from browser_fonts import GEIST_FONT_FACE, wait_for_geist

ROOT = pathlib.Path(__file__).parents[1]
SKETCH = (ROOT / "patterns" / "settings" / "plans-and-billing" / "sketch.html").as_uri()
STATES = ("overview", "empty", "error", "narrow", "focus", "payment-edit")


class PlansAndBillingBrowserTest(unittest.TestCase):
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

    def open(self, state, options, clock=False):
        context = self.browser.new_context(**options, reduced_motion="reduce", timezone_id="UTC")
        self.addCleanup(context.close)
        context.add_init_script(CLS_OBSERVER)
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        if clock:
            page.clock.install()
        self.errors = []
        page.on("pageerror", lambda error: self.errors.append(str(error)))
        page.goto(f"{SKETCH}#{state}")
        wait_for_geist(page)
        page.wait_for_function("() => window.initSketch")
        section = page.locator(f'section[data-state="{state}"]')
        expect(section).to_be_visible()
        page.evaluate("""() => document.fonts.ready
          .then(() => new Promise(requestAnimationFrame))
          .then(() => new Promise(requestAnimationFrame))
          .then(() => { window.um_cls = 0; })""")
        return page, section

    def assert_steady(self, page, box=None):
        facts = page.evaluate("""() => ({
          sideways: document.documentElement.scrollWidth - innerWidth,
          shift: window.um_cls,
          dialog: !!document.querySelector('dialog[open]'),
          focus_inside: !document.querySelector('dialog[open]') || !!document.activeElement?.closest('dialog[open]'),
          fixed: [...document.querySelectorAll('*')]
            .filter(el => getComputedStyle(el).position === 'fixed' && el.getClientRects().length)
            .map(el => {
              const rect = el.getBoundingClientRect();
              return {left: rect.left, right: rect.right, top: rect.top, bottom: rect.bottom, width: innerWidth, height: innerHeight};
            }),
        })""")
        self.assertEqual(facts["sideways"], 0)
        self.assertLess(facts["shift"], 0.1)
        self.assertTrue(facts["focus_inside"])
        for fixed in facts["fixed"]:
            self.assertGreaterEqual(fixed["left"], -0.5)
            self.assertLessEqual(fixed["right"], fixed["width"] + 0.5)
            self.assertGreaterEqual(fixed["top"], -0.5)
            self.assertLessEqual(fixed["bottom"], fixed["height"] + 0.5)
        if box:
            now = page.locator("dialog[open]").bounding_box()
            for key in ("x", "y", "width", "height"):
                self.assertLessEqual(abs(now[key] - box[key]), 1, key)
        self.assertEqual(self.errors, [])

    def test_each_state_keeps_the_page_within_the_screen(self):
        for name, options in screens(self.playwright.devices):
            for state in STATES:
                with self.subTest(target=name, state=state):
                    page, section = self.open(state, options)
                    expect(section.get_by_role("heading", name="Billing", exact=True)).to_be_visible()
                    self.assert_steady(page)

    def test_old_states_are_gone(self):
        page, _ = self.open("overview", {"viewport": {"width": 390, "height": 844}})
        found = page.locator("section[data-state]").evaluate_all("sections => sections.map(section => section.dataset.state)")
        self.assertEqual(found, list(STATES))
        expect(page.locator('[data-state="plans"], [data-state="trial-started"]')).to_have_count(0)
        for old in ("plans", "trial-started"):
            with self.subTest(state=old):
                page.goto(f"{SKETCH}#{old}")
                expect(page.locator('section[data-state="overview"]')).to_be_visible()

    def test_pay_now_dialog_pays_the_failed_invoice(self):
        for name, options in screens(self.playwright.devices):
            with self.subTest(target=name):
                page, section = self.open("overview", options)
                pay = section.get_by_role("button", name="Pay now")
                expect(pay).to_have_count(1)
                pay_box = pay.bounding_box()
                self.assertGreaterEqual(pay_box["width"], 44)
                self.assertGreaterEqual(pay_box["height"], 44)
                pay.click()
                dialog = page.get_by_role("dialog", name="Review payment")
                expect(dialog).to_be_visible()
                expect(dialog.get_by_role("button", name="Cancel")).to_be_focused()
                expect(dialog).to_contain_text("Log retention add-on")
                expect(dialog).to_contain_text("$36.00")
                expect(dialog).to_contain_text("Ending 7719")
                dialog_box = dialog.bounding_box()
                self.assert_steady(page, dialog_box)
                page.keyboard.press("Tab")
                expect(dialog.get_by_role("button", name="Confirm sample")).to_be_focused()
                self.assert_steady(page, dialog_box)
                page.keyboard.press("Escape")
                expect(page.locator("dialog[open]")).to_have_count(0)
                expect(pay).to_be_focused()
                failed = section.locator(".pb_row", has_text="Log retention add-on")
                expect(failed.get_by_text("Failed", exact=True)).to_be_visible()
                self.assert_steady(page)

                pay.click()
                dialog = page.get_by_role("dialog", name="Review payment")
                expect(dialog).to_be_visible()
                expect(dialog.get_by_role("button", name="Cancel")).to_be_focused()
                dialog.get_by_role("button", name="Confirm sample").click()
                expect(page.locator("dialog[open]")).to_have_count(0)
                failed = section.locator(".pb_row", has_text="Log retention add-on")
                expect(failed.get_by_text("Paid", exact=True)).to_be_visible()
                expect(failed).to_contain_text("Paid with the card ending 7719")
                expect(failed.get_by_role("button", name="Pay now")).to_have_count(0)
                expect(failed.get_by_role("button", name="Download Sep 3")).to_be_visible()
                expect(page.locator(".sketch-toast")).to_contain_text("Payment of $36.00 confirmed (sample)")
                self.assert_steady(page)

    def test_update_changes_the_card_label_and_cancel_keeps_it(self):
        long_label = "CompanyTravelExpensesCardSeptember2026CompanyTravelExpensesCardSeptember2026"
        for name, options in screens(self.playwright.devices):
            with self.subTest(target=name):
                page, section = self.open("overview", options)
                pay = section.locator(".pb_pay")
                expect(pay).to_have_accessible_name("Card label: Business")
                self.assertIn("Card label: Business", " ".join(section.aria_snapshot().split()))
                section.get_by_role("button", name="Update").click()
                field = section.get_by_label("Card label")
                expect(field).to_be_focused()
                expect(field).to_have_value("Business")
                field.fill("Team card")
                section.get_by_role("button", name="Save").click()
                expect(section.locator("[data-card-label]")).to_have_text("Team card")
                expect(pay).to_have_accessible_name("Card label: Team card")
                self.assertIn("Card label: Team card", " ".join(section.aria_snapshot().split()))
                expect(section.get_by_role("button", name="Update")).to_be_focused()
                expect(page.locator(".sketch-toast")).to_contain_text("Card label saved (sample)")
                self.assert_steady(page)

                section.get_by_role("button", name="Update").click()
                field = section.get_by_label("Card label")
                expect(field).to_have_value("Team card")
                field.fill("Office card")
                section.get_by_role("button", name="Cancel").click()
                expect(section.locator("[data-card-label]")).to_have_text("Team card")
                expect(section.get_by_role("button", name="Update")).to_be_focused()
                self.assert_steady(page)

                section.get_by_role("button", name="Update").click()
                section.get_by_label("Card label").fill(long_label)
                section.get_by_role("button", name="Save").click()
                expect(section.locator("[data-card-label]")).to_have_text(long_label)
                expect(pay).to_have_accessible_name(f"Card label: {long_label}")
                self.assert_steady(page)

    def test_keyboard_payment_focuses_the_download_button(self):
        for name, options in screens(self.playwright.devices):
            with self.subTest(target=name):
                page, section = self.open("overview", options)
                pay = section.get_by_role("button", name="Pay now")
                pay.focus()
                page.keyboard.press("Enter")
                dialog = page.get_by_role("dialog", name="Review payment")
                expect(dialog).to_be_visible()
                expect(dialog.get_by_role("button", name="Cancel")).to_be_focused()
                page.keyboard.press("Tab")
                expect(dialog.get_by_role("button", name="Confirm sample")).to_be_focused()
                page.keyboard.press("Enter")
                expect(page.locator("dialog[open]")).to_have_count(0)
                failed = section.locator(".pb_row", has_text="Log retention add-on")
                expect(failed.get_by_text("Paid", exact=True)).to_be_visible()
                expect(failed.get_by_role("button", name="Download Sep 3")).to_be_focused()
                self.assert_steady(page)

    def test_empty_add_card_saves_a_card(self):
        for name, options in screens(self.playwright.devices):
            with self.subTest(target=name):
                page, section = self.open("empty", options)
                section.get_by_role("button", name="Add card").click()
                field = section.get_by_label("Card label")
                expect(field).to_be_focused()
                field.fill("Company card")
                section.get_by_role("button", name="Save").click()
                expect(section.locator("[data-card-label]")).to_have_text("Company card")
                expect(section.get_by_role("button", name="Update")).to_be_focused()
                expect(section.get_by_text("No card on file")).to_have_count(0)
                self.assert_steady(page)

    def test_download_names_the_invoice_and_retry_loads_the_page(self):
        for name, options in screens(self.playwright.devices):
            with self.subTest(target=name):
                page, section = self.open("overview", options)
                download = section.get_by_role("button", name="Download Sep 14")
                download.click()
                expect(page.locator(".sketch-toast")).to_contain_text("Invoice of Sep 14, 2026 downloaded (sample)")
                expect(download).to_be_focused()
                self.assert_steady(page)

                page, section = self.open("error", options, clock=True)
                alert = section.get_by_role("alert")
                expect(alert).to_contain_text("Billing could not load")
                expect(alert).to_contain_text("Nothing was charged or changed.")
                alert.get_by_role("button", name="Try again").click()
                loading = section.get_by_role("status", name="Loading billing")
                expect(loading).to_be_visible()
                expect(loading).to_be_focused()
                self.assert_steady(page)
                page.clock.run_for(1200)
                upgrade = section.get_by_role("button", name="Upgrade")
                expect(upgrade).to_be_visible()
                expect(upgrade).to_be_focused()
                expect(section.get_by_role("heading", name="Current plan")).to_be_visible()
                self.assert_steady(page)


if __name__ == "__main__":
    unittest.main()
