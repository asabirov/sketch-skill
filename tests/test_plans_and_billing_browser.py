import os
import pathlib
import unittest

try:
    from playwright.sync_api import Error as PlaywrightError
    from playwright.sync_api import expect, sync_playwright
except ImportError:
    sync_playwright = None

from browser_fonts import GEIST_FONT_FACE, wait_for_geist

ROOT = pathlib.Path(__file__).parents[1]
SKETCH = (ROOT / "patterns" / "settings" / "plans-and-billing" / "sketch.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"
STATES = ("overview", "empty", "error", "narrow", "focus", "payment-edit")
PHONE = [
    ("phone 390x844", {"viewport": {"width": 390, "height": 844}}),
    ("phone landscape 844x390", {"viewport": {"width": 844, "height": 390}}),
]
SIZES = ["820x1180", "1280x800", "1920x1080", "360x800", "466x678", "984x1016", "1536x864", "2560x1440"]
DEVICES = ["Galaxy Z Fold 7", "Galaxy Z Fold 7 Cover", "Galaxy Z Flip 7", "Galaxy Z Flip 7 Cover"]
DUO = [
    (f"iPhone Duo {width}x{height}", {"viewport": {"width": width, "height": height}, "device_scale_factor": 3, "is_mobile": True, "has_touch": True})
    for width, height in ((466, 678), (890, 626))
]
SHIFTS = """
window.pb_shift = 0;
new PerformanceObserver(list => {
  for (const entry of list.getEntries()) if (!entry.hadRecentInput) window.pb_shift += entry.value;
}).observe({ type: 'layout-shift', buffered: true });
"""


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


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

    def targets(self):
        targets = list(PHONE)
        if os.environ.get("UI_FULL") == "1":
            targets += [
                (size, {"viewport": dict(zip(("width", "height"), map(int, size.split("x"))))})
                for size in SIZES
            ]
            targets += [(name, self.playwright.devices[name]) for name in DEVICES]
            targets += DUO
        return targets

    def open(self, state, options, clock=False):
        context = self.browser.new_context(**options, reduced_motion="reduce", timezone_id="UTC")
        self.addCleanup(context.close)
        context.add_init_script(SHIFTS)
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
          .then(() => { window.pb_shift = 0; })""")
        return page, section

    def assert_steady(self, page, box=None):
        facts = page.evaluate("""() => ({
          sideways: document.documentElement.scrollWidth - innerWidth,
          shift: window.pb_shift,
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
        for name, options in self.targets():
            for state in STATES:
                with self.subTest(target=name, state=state):
                    page, section = self.open(state, options)
                    expect(section.get_by_role("heading", name="Billing", exact=True)).to_be_visible()
                    self.assert_steady(page)

    def test_old_states_are_gone(self):
        page, _ = self.open("overview", PHONE[0][1])
        found = page.locator("section[data-state]").evaluate_all("sections => sections.map(section => section.dataset.state)")
        self.assertEqual(found, list(STATES))
        expect(page.locator('[data-state="plans"], [data-state="trial-started"]')).to_have_count(0)
        for old in ("plans", "trial-started"):
            with self.subTest(state=old):
                page.goto(f"{SKETCH}#{old}")
                expect(page.locator('section[data-state="overview"]')).to_be_visible()

    def test_pay_now_dialog_pays_the_failed_invoice(self):
        for name, options in self.targets():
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
        for name, options in self.targets():
            with self.subTest(target=name):
                page, section = self.open("overview", options)
                section.get_by_role("button", name="Update").click()
                field = section.get_by_label("Card label")
                expect(field).to_be_focused()
                expect(field).to_have_value("Business")
                field.fill("Team card")
                section.get_by_role("button", name="Save").click()
                expect(section.locator("[data-card-label]")).to_have_text("Team card")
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

    def test_empty_add_card_saves_a_card(self):
        for name, options in self.targets():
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
        for name, options in self.targets():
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
