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
SKETCH = (ROOT / "patterns" / "settings" / "active-sessions" / "sketch.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"
STATES = (
    "one-session",
    "many-sessions",
    "session-details",
    "revoke-confirm",
    "revoked",
    "revoke-all-confirm",
    "all-revoked",
    "error",
    "long-name",
)
ESSENTIAL = (
    ("390x844", {"viewport": {"width": 390, "height": 844}}),
    ("820x1180", {"viewport": {"width": 820, "height": 1180}}),
    ("1280x800", {"viewport": {"width": 1280, "height": 800}}),
)
SIZES = ((390, 844), (844, 390), (820, 1180), (1280, 800), (1920, 1080), (360, 800), (466, 678), (984, 1016), (1536, 864), (2560, 1440))
DEVICES = ("Galaxy Z Fold 7", "Galaxy Z Fold 7 Cover", "Galaxy Z Flip 7", "Galaxy Z Flip 7 Cover")
DUO = ((466, 678), (890, 626))
TOUCH = {"device_scale_factor": 3, "is_mobile": True, "has_touch": True}
CLS_OBSERVER = """
window.as_cls = 0;
new PerformanceObserver(list => {
  for (const entry of list.getEntries()) if (!entry.hadRecentInput) window.as_cls += entry.value;
}).observe({ type: 'layout-shift', buffered: true });
"""
MEASURE = """() => {
  const sheet = document.querySelector('section.sc_sheet:not([hidden])');
  const root = document.documentElement;
  const bad = [...sheet.querySelectorAll('*')]
    .filter(node => node.getClientRects().length && getComputedStyle(node).visibility !== 'hidden')
    .filter(node => { const rect = node.getBoundingClientRect(); return rect.left < -0.5 || rect.right > innerWidth + 0.5; })
    .map(node => `${node.tagName}.${node.className}`);
  return {
    state: sheet ? sheet.dataset.state : null,
    visible_sheets: document.querySelectorAll('section.sc_sheet:not([hidden])').length,
    theme: root.dataset.theme,
    sideways: root.scrollWidth > root.clientWidth || document.body.scrollWidth > innerWidth,
    cls: window.as_cls || 0,
    bad,
    tone: sheet ? getComputedStyle(sheet).backgroundColor : null,
    page: getComputedStyle(document.body).backgroundColor,
  };
}"""


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class ActiveSessionsBrowserTest(unittest.TestCase):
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

    def open(self, state=None, options=None, theme="light"):
        options = dict(options or {"viewport": {"width": 390, "height": 844}})
        context = self.browser.new_context(timezone_id="UTC", **options)
        self.addCleanup(context.close)
        context.add_init_script(CLS_OBSERVER)
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        self.addCleanup(lambda: self.assertEqual(errors, []))
        page.goto(f"{SKETCH}?theme={theme}" + (f"#{state}" if state else ""))
        wait_for_geist(page)
        return page

    def section(self, page, state):
        section = page.locator(f'section[data-state="{state}"]')
        expect(section).to_be_visible()
        return section

    def visible(self, page):
        sheet = page.locator("section.sc_sheet:not([hidden])")
        expect(sheet).to_be_visible()
        return sheet

    def screens(self):
        if os.environ.get("UI_MATRIX") != "full":
            return list(ESSENTIAL)
        screens = [(f"{width}x{height}", {"viewport": {"width": width, "height": height}}) for width, height in SIZES]
        screens += [(name, {key: value for key, value in self.playwright.devices[name].items() if key != "default_browser_type"}) for name in DEVICES]
        screens += [(f"iPhone Duo {width}x{height}", {"viewport": {"width": width, "height": height}, **TOUCH}) for width, height in DUO]
        return screens

    def check_steady(self, page, state, theme=None, shift=True):
        seen = page.evaluate(MEASURE)
        self.assertEqual(seen["state"], state)
        self.assertEqual(seen["visible_sheets"], 1)
        self.assertFalse(seen["sideways"], f"The {state} state scrolls sideways.")
        if shift:
            self.assertLess(seen["cls"], 0.1, f"The {state} state has a layout shift of {seen['cls']}.")
        self.assertEqual(seen["bad"], [], f"The {state} state has an element outside the screen.")
        if theme:
            self.assertEqual(seen["theme"], theme)
        self.assertNotEqual(seen["tone"], seen["page"], "The cards must sit on the one light tone.")
        return seen

    def test_each_state_opens_at_phone_tablet_laptop_in_light_and_dark(self):
        for theme in ("light", "dark"):
            for label, options in ESSENTIAL:
                page = self.open("one-session", options=options, theme=theme)
                for state in STATES:
                    with self.subTest(theme=theme, screen=label, state=state):
                        page.evaluate("state => { location.hash = state; }", state)
                        expect(page.locator(f'section[data-state="{state}"]')).to_be_visible()
                        self.check_steady(page, state, theme)
                        sheet = self.visible(page)
                        self.assertEqual(sheet.locator(".sc_head_title").text_content(), "Sessions")
                        if state in ("revoke-confirm", "revoke-all-confirm"):
                            self.assertEqual(page.locator("dialog[open]").count(), 1)
                            expect(page.get_by_role("dialog")).to_be_visible()
                        else:
                            self.assertEqual(page.locator("dialog[open]").count(), 0)
                        if state in ("revoked", "all-revoked"):
                            expect(page.get_by_role("status")).to_be_visible()
                        if state == "error":
                            expect(sheet.get_by_role("alert")).to_have_text("Error: The session was not revoked.")
                        if state == "long-name":
                            self.assertEqual(sheet.locator(".sc_name").first.evaluate("e => e.scrollWidth <= e.clientWidth"), True)

    def test_each_state_fits_each_matrix_screen(self):
        for label, options in self.screens():
            with self.subTest(device=label):
                page = self.open(STATES[0], options=options)
                for state in STATES:
                    page.evaluate("state => { location.hash = state; }", state)
                    expect(page.locator(f'section[data-state="{state}"]')).to_be_visible()
                    self.check_steady(page, state)

    def test_many_sessions_show_all_and_show_less(self):
        page = self.open("many-sessions")
        sheet = self.visible(page)
        expect(sheet.locator("[data-count]")).to_have_text("3 other sessions")
        sheet.get_by_role("button", name="Show all").click()
        self.section(page, "session-details")
        expect(page.locator("section.sc_sheet:not([hidden]) [data-item]")).to_have_count(3)
        self.visible(page).get_by_role("button", name="Show less").click()
        sheet = self.section(page, "many-sessions")
        expect(sheet.locator("[data-item]")).to_have_count(0)

    def test_a_row_opens_with_the_pointer_and_the_keys(self):
        page = self.open("session-details")
        sheet = self.section(page, "session-details")
        first = sheet.locator("[data-item]").nth(0)
        expect(first.locator(".sc_open")).to_have_attribute("aria-expanded", "true")
        first.locator(".sc_open").click()
        expect(first.locator(".sc_open")).to_have_attribute("aria-expanded", "false")
        expect(first.locator(".sc_details")).to_be_hidden()
        second = sheet.locator("[data-item]").nth(1)
        second.locator(".sc_open").focus()
        page.keyboard.press("Enter")
        expect(second.locator(".sc_open")).to_have_attribute("aria-expanded", "true")
        expect(second.locator(".sc_details")).to_be_visible()
        page.keyboard.press("Space")
        expect(second.locator(".sc_open")).to_have_attribute("aria-expanded", "false")
        expect(second.locator(".sc_details")).to_be_hidden()

    def test_remaining_sessions_stay_across_views_and_confirmations(self):
        page = self.open("session-details")
        sheet = self.section(page, "session-details")
        sheet.get_by_role("button", name="Revoke Browser on a tablet").click()
        page.get_by_role("dialog", name="Revoke this session?").get_by_role("button", name="Revoke", exact=True).click()
        expect(page.get_by_role("dialog")).to_have_count(0)
        expect(self.visible(page).locator("[data-count]")).to_have_text("2 other sessions")
        expect(self.visible(page).locator("[data-item]")).to_have_count(2)
        expect(self.visible(page).locator(".sc_list .sc_name")).to_have_text(["App on a phone", "Browser on a desktop computer"])
        self.visible(page).get_by_role("button", name="Revoke all").click()
        dialog = page.get_by_role("dialog", name="Revoke all other sessions?")
        expect(dialog).to_contain_text("2 devices are signed out at once. This device stays signed in.")
        dialog.get_by_role("button", name="Cancel").click()
        self.visible(page).get_by_role("button", name="Show less").click()
        sheet = self.section(page, "many-sessions")
        expect(sheet.locator("[data-count]")).to_have_text("2 other sessions")
        sheet.get_by_role("button", name="Revoke all").click()
        dialog = page.get_by_role("dialog", name="Revoke all other sessions?")
        expect(dialog).to_contain_text("2 devices are signed out at once. This device stays signed in.")
        page.keyboard.press("Escape")
        expect(dialog).to_be_hidden()
        self.visible(page).get_by_role("button", name="Show all").click()
        sheet = self.section(page, "session-details")
        expect(sheet.locator("[data-count]")).to_have_text("2 other sessions")
        expect(sheet.locator("[data-item]")).to_have_count(2)
        expect(sheet.locator(".sc_list .sc_name")).to_have_text(["App on a phone", "Browser on a desktop computer"])
        expect(sheet.get_by_role("button", name="Revoke Browser on a tablet")).to_have_count(0)
        self.check_steady(page, "session-details", shift=False)

        page = self.open("revoked")
        sheet = self.section(page, "revoked")
        sheet.get_by_role("button", name="Show less").click()
        sheet = self.section(page, "many-sessions")
        expect(sheet.locator("[data-count]")).to_have_text("2 other sessions")
        sheet.get_by_role("button", name="Show all").click()
        sheet = self.section(page, "session-details")
        expect(sheet.locator("[data-count]")).to_have_text("2 other sessions")
        expect(sheet.locator("[data-item]")).to_have_count(2)
        expect(sheet.locator(".sc_list .sc_name")).to_have_text(["App on a phone", "Browser on a desktop computer"])
        expect(sheet.get_by_role("button", name="Revoke Browser on a tablet")).to_have_count(0)

        page = self.open("revoked")
        sheet = self.section(page, "revoked")
        row = sheet.locator("[data-item]").first
        row.locator(".sc_open").click()
        row.locator(".sc_details button").click()
        page.get_by_role("dialog", name="Revoke this session?").get_by_role("button", name="Revoke", exact=True).click()
        expect(self.visible(page).locator("[data-count]")).to_have_text("1 other session")
        self.visible(page).get_by_role("button", name="Revoke all").click()
        dialog = page.get_by_role("dialog", name="Revoke all other sessions?")
        expect(dialog).to_contain_text("1 device is signed out at once. This device stays signed in.")

    def test_revoke_one_session_cancel_escape_confirm_and_last_row(self):
        page = self.open("session-details")
        sheet = self.section(page, "session-details")
        opener = sheet.get_by_role("button", name="Revoke Browser on a tablet")
        opener.click()
        dialog = page.get_by_role("dialog", name="Revoke this session?")
        expect(dialog).to_be_visible()
        expect(dialog.get_by_role("button", name="Cancel")).to_be_focused()
        dialog.get_by_role("button", name="Cancel").click()
        expect(dialog).to_be_hidden()
        expect(opener).to_be_focused()
        opener.click()
        page.keyboard.press("Escape")
        expect(page.get_by_role("dialog")).to_be_hidden()
        expect(opener).to_be_focused()

        opener.click()
        dialog = page.get_by_role("dialog", name="Revoke this session?")
        dialog.get_by_role("button", name="Revoke", exact=True).click()
        expect(page.get_by_role("dialog")).to_have_count(0)
        expect(self.visible(page).locator("[data-count]")).to_have_text("2 other sessions")
        expect(self.visible(page).locator("[data-item]")).to_have_count(2)
        expect(page.get_by_role("status")).to_have_text("Session revoked (sample)")
        self.check_steady(page, "session-details", shift=False)

        for expected_count in ("1 other session", None):
            sheet = self.visible(page)
            row = sheet.locator("[data-item]").first
            if row.locator(".sc_open").get_attribute("aria-expanded") != "true":
                row.locator(".sc_open").click()
            row.locator(".sc_details button").click()
            page.get_by_role("dialog", name="Revoke this session?").get_by_role("button", name="Revoke", exact=True).click()
            expect(page.get_by_role("dialog")).to_have_count(0)
            if expected_count:
                expect(self.visible(page).locator("[data-count]")).to_have_text(expected_count)
        sheet = self.section(page, "all-revoked")
        expect(sheet.locator("[data-item]")).to_have_count(0)
        expect(sheet.locator(".sc_name")).to_have_text("Browser on a laptop")
        expect(page.get_by_role("status")).to_have_text("All other sessions revoked (sample)")

    def test_revoke_all_confirm_cancel_and_confirm(self):
        page = self.open("many-sessions")
        sheet = self.section(page, "many-sessions")
        opener = sheet.get_by_role("button", name="Revoke all")
        opener.click()
        dialog = page.get_by_role("dialog", name="Revoke all other sessions?")
        expect(dialog).to_be_visible()
        expect(dialog.get_by_role("button", name="Cancel")).to_be_focused()
        page.keyboard.press("Escape")
        expect(dialog).to_be_hidden()
        expect(opener).to_be_focused()
        opener.click()
        page.get_by_role("dialog", name="Revoke all other sessions?").get_by_role("button", name="Revoke all").click()
        sheet = self.section(page, "all-revoked")
        expect(sheet.locator(".sc_name")).to_have_text("Browser on a laptop")
        expect(sheet.locator("[data-item]")).to_have_count(0)
        expect(page.get_by_role("status")).to_have_text("All other sessions revoked (sample)")

    def test_the_error_state_has_one_way_back(self):
        page = self.open("error")
        sheet = self.section(page, "error")
        expect(sheet.get_by_role("alert")).to_have_text("Error: The session was not revoked.")
        sheet.get_by_role("button", name="Try again").click()
        self.section(page, "revoked")
        expect(page.get_by_role("status")).to_have_text("Session revoked (sample)")

    def test_the_scroller_hides_its_bar_and_scrolls_with_wheel_and_keys(self):
        page = self.open("session-details", options={"viewport": {"width": 844, "height": 390}})
        sheet = self.section(page, "session-details")
        facts = sheet.evaluate("""e => ({
            scrolls: e.scrollHeight > e.clientHeight,
            overflowY: getComputedStyle(e).overflowY,
            scrollbarWidth: getComputedStyle(e).scrollbarWidth,
            barWidth: e.offsetWidth - e.clientWidth,
        })""")
        self.assertTrue(facts["scrolls"])
        self.assertEqual(facts["overflowY"], "auto")
        self.assertEqual(facts["scrollbarWidth"], "none")
        self.assertEqual(facts["barWidth"], 0)
        self.assertFalse(self.check_steady(page, "session-details")["sideways"])

        sheet.evaluate("e => { e.scrollTop = 0; }")
        page.mouse.move(400, 200)
        page.mouse.wheel(0, 160)
        page.wait_for_function("() => document.querySelector('section.sc_sheet:not([hidden])').scrollTop > 0")
        sheet.evaluate("e => { e.scrollTop = 0; }")
        sheet.locator(".sc_open").first.focus()
        page.keyboard.press("PageDown")
        page.wait_for_function("() => document.querySelector('section.sc_sheet:not([hidden])').scrollTop > 0")
        self.assertFalse(self.check_steady(page, "session-details")["sideways"])


if __name__ == "__main__":
    unittest.main()
