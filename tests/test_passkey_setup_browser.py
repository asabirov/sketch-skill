import pathlib
import unittest

from test_image_upload_modal_browser import CLS_OBSERVER, screens, skip_or_fail

from browser_fonts import GEIST_FONT_FACE, wait_for_geist

try:
    from playwright.sync_api import Error as PlaywrightError
    from playwright.sync_api import expect, sync_playwright
except ImportError:
    sync_playwright = None

ROOT = pathlib.Path(__file__).parents[1]
SKETCH = (ROOT / "patterns" / "settings" / "passkey-setup" / "sketch.html").as_uri()
STATES = ("list", "device-prompt", "added", "not-added", "phone-code", "empty")


class PasskeySetupBrowserTest(unittest.TestCase):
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

    def context(self, options):
        context = self.browser.new_context(**options)
        self.addCleanup(context.close)
        context.add_init_script(CLS_OBSERVER)
        context.add_init_script(GEIST_FONT_FACE)
        return context

    def open(self, options, state, theme="light", tag=""):
        context = self.context(options)
        page = context.new_page()
        self.errors = []
        page.on("pageerror", lambda error: self.errors.append(str(error)))
        page.goto(f"{SKETCH}?theme={theme}{tag}#{state}")
        wait_for_geist(page)
        return page

    def settle(self, page):
        page.wait_for_function("() => !document.getAnimations().some(motion => motion.effect?.target?.matches('dialog'))")

    def check(self, page, state, theme="light", box=None):
        expect(page.locator(f'section[data-state="{state}"]')).to_be_visible()
        self.settle(page)
        facts = page.evaluate("""() => {
            const shown = [...document.querySelectorAll('section[data-state]')].filter(section => !section.hidden);
            const active = document.activeElement;
            const dialog = document.querySelector('dialog[open]');
            return {
                states: shown.map(section => section.dataset.state),
                theme: document.documentElement.dataset.theme,
                sideways: document.documentElement.scrollWidth > innerWidth,
                box_sideways: [...document.querySelectorAll('.sketch-table-box')].filter(table => !table.closest('[hidden]')).some(table => table.scrollWidth > table.clientWidth),
                scrollbar_hidden: getComputedStyle(document.documentElement).scrollbarWidth === 'none' && (!dialog || getComputedStyle(dialog).scrollbarWidth === 'none'),
                cls: window.um_cls,
                open: !!dialog,
                focus_inside: !!active?.closest('dialog[open]'),
                focus_shown: !active || active === document.body || !!shown[0]?.contains(active),
            };
        }""")
        self.assertEqual(facts["states"], [state])
        self.assertEqual(facts["theme"], theme)
        self.assertFalse(facts["sideways"])
        self.assertFalse(facts["box_sideways"])
        self.assertTrue(facts["scrollbar_hidden"])
        self.assertLess(facts["cls"], 0.1)
        if facts["open"]:
            self.assertTrue(facts["focus_inside"])
        else:
            self.assertTrue(facts["focus_shown"])
        if box:
            locator, before = box
            now = locator.bounding_box()
            for key in ("x", "y", "width", "height"):
                self.assertLessEqual(abs(now[key] - before[key]), 1, key)
        self.assertEqual(self.errors, [])

    def test_each_state_opens_at_each_screen_in_light_and_dark(self):
        for label, options in screens(self.playwright.devices):
            for theme in ("light", "dark"):
                context = self.context(options)
                page = context.new_page()
                self.errors = []
                page.on("pageerror", lambda error: self.errors.append(str(error)))
                for state in STATES:
                    with self.subTest(screen=label, theme=theme, state=state):
                        self.errors = []
                        page.goto(f"{SKETCH}?theme={theme}&case={state}#{state}")
                        wait_for_geist(page)
                        self.check(page, state, theme)

    def test_list_flows_move_between_states_and_escape_closes(self):
        for label, options in screens(self.playwright.devices):
            with self.subTest(screen=label):
                page = self.open(options, "list")
                heading = page.locator('section[data-state]:not([hidden]) h1')
                heading_box = heading.bounding_box()
                self.check(page, "list", box=(heading, heading_box))
                page.get_by_role("button", name="Add passkey", exact=True).click()
                expect(page.get_by_role("dialog", name="Create a passkey for this account?")).to_be_visible()
                self.check(page, "device-prompt", box=(heading, heading_box))
                dialog = page.locator("dialog[open]")
                dialog_box = dialog.bounding_box()
                page.keyboard.press("Shift")
                self.check(page, "device-prompt", box=(dialog, dialog_box))
                page.keyboard.press("Escape")
                expect(page.get_by_role("dialog", name="Passkey not added")).to_be_visible()
                self.check(page, "not-added", box=(heading, heading_box))
                self.assertTrue(page.url.endswith("#not-added"), page.url)
                page.get_by_role("button", name="Try again").click()
                expect(page.get_by_role("dialog", name="Create a passkey for this account?")).to_be_visible()
                self.check(page, "device-prompt", box=(heading, heading_box))
                page.get_by_role("button", name="Continue").click()
                expect(page.get_by_role("dialog", name="Passkey not added")).to_have_count(0)
                expect(page.get_by_text("Laptop fingerprint")).to_be_visible()
                expect(page.get_by_role("button", name="Remove the passkey Laptop fingerprint")).to_be_visible()
                self.check(page, "added", box=(heading, heading_box))

                page = self.open(options, "list", tag="&flow=phone")
                heading = page.locator('section[data-state]:not([hidden]) h1')
                heading_box = heading.bounding_box()
                page.get_by_role("button", name="Add passkey with a phone").click()
                expect(page.get_by_role("dialog", name="Create a passkey on a phone")).to_be_visible()
                expect(page.get_by_role("button", name="Cancel", exact=True)).to_be_focused()
                self.check(page, "phone-code", box=(heading, heading_box))
                dialog = page.locator("dialog[open]")
                dialog_box = dialog.bounding_box()
                page.keyboard.press("Shift")
                self.check(page, "phone-code", box=(dialog, dialog_box))
                page.keyboard.press("Escape")
                expect(page.get_by_role("button", name="Add passkey with a phone")).to_be_focused()
                self.check(page, "list", box=(heading, heading_box))

    def test_empty_state_has_card_and_new_passkey_opens_setup(self):
        for label, options in screens(self.playwright.devices):
            for theme in ("light", "dark"):
                with self.subTest(screen=label, theme=theme):
                    page = self.open(options, "empty", theme)
                    expect(page.get_by_role("heading", name="Passkeys", level=1)).to_be_visible()
                    expect(page.get_by_text("Passkeys are a secure way to sign in to your account")).to_be_visible()
                    expect(page.get_by_text("No passkeys registered")).to_be_visible()
                    new_passkey = page.get_by_role("button", name="New passkey")
                    expect(new_passkey).to_be_visible()
                    style = page.evaluate("""() => {
                        const rgb = value => {
                            const parts = value.match(/-?\\d*\\.?\\d+/g).map(Number);
                            return value.startsWith('color(') ? parts.slice(0, 3).map(part => part * 255) : parts.slice(0, 3);
                        };
                        const body = getComputedStyle(document.body);
                        const card = document.querySelector('.pks_card > .sketch-outline path');
                        return {
                            page: rgb(body.backgroundColor),
                            ink: rgb(body.color),
                            sheet: rgb(getComputedStyle(document.querySelector('.pks_sheet')).backgroundColor),
                            fill: rgb(getComputedStyle(card).fill),
                        };
                    }""")
                    for channel in range(3):
                        expected = style["page"][channel] * 0.97 + style["ink"][channel] * 0.03
                        self.assertAlmostEqual(style["sheet"][channel], expected, delta=1.5)
                        self.assertAlmostEqual(style["fill"][channel], style["page"][channel], delta=0.5)
                    self.check(page, "empty", theme)
                    new_passkey.click()
                    expect(page.get_by_role("dialog", name="Create a passkey for this account?")).to_be_visible()
                    self.check(page, "device-prompt", theme)
                    dialog = page.locator("dialog[open]")
                    dialog_box = dialog.bounding_box()
                    page.keyboard.press("Shift")
                    self.check(page, "device-prompt", theme, box=(dialog, dialog_box))
                    page.keyboard.press("Escape")
                    expect(page.get_by_role("dialog", name="Passkey not added")).to_be_visible()
                    self.check(page, "not-added", theme)
                    page.get_by_role("button", name="Close").click()
                    expect(page.get_by_text("No passkeys registered")).to_be_visible()
                    shown = page.locator("section[data-state]:not([hidden])")
                    expect(shown).to_have_attribute("data-state", "empty")
                    expect(shown.get_by_text("Phone face scan")).to_be_hidden()
                    self.check(page, "empty", theme)
                    page.get_by_role("button", name="New passkey").click()
                    expect(page.get_by_role("dialog", name="Create a passkey for this account?")).to_be_visible()
                    self.check(page, "device-prompt", theme)
                    page.keyboard.press("Escape")
                    expect(page.get_by_role("dialog", name="Passkey not added")).to_be_visible()
                    page.get_by_role("button", name="Try again").click()
                    expect(page.get_by_role("dialog", name="Create a passkey for this account?")).to_be_visible()
                    self.check(page, "device-prompt", theme)
                    page.get_by_role("button", name="Continue").click()
                    expect(page.get_by_role("dialog", name="Passkey not added")).to_have_count(0)
                    expect(page.get_by_text("Laptop fingerprint")).to_be_visible()
                    shown = page.locator("section[data-state]:not([hidden])")
                    expect(shown.get_by_text("Phone face scan")).to_be_hidden()
                    self.check(page, "added", theme)

    def test_scroll_bars_are_hidden_while_wheel_keys_and_touch_scroll(self):
        for label, options in screens(self.playwright.devices):
            with self.subTest(screen=label):
                page = self.open(options, "list", tag="&scroll=page")
                page.evaluate("() => scrollTo(0, 0)")
                page.mouse.move(20, 20)
                page.mouse.wheel(0, 120)
                page.wait_for_timeout(30)
                if page.evaluate("() => document.documentElement.scrollHeight > innerHeight"):
                    self.assertGreater(page.evaluate("() => scrollY"), 0)
                self.check(page, "list")
                page = self.open(options, "phone-code", tag="&scroll=dialog")
                dialog = page.locator("dialog[open]")
                box = dialog.bounding_box()
                page.evaluate("() => { document.querySelector('dialog[open]').scrollTop = 0; }")
                page.mouse.move(box["x"] + box["width"] / 2, box["y"] + 40)
                page.mouse.wheel(0, 120)
                page.wait_for_timeout(30)
                if page.evaluate("() => { const dialog = document.querySelector('dialog[open]'); return dialog.scrollHeight > dialog.clientHeight; }"):
                    self.assertGreater(page.evaluate("() => document.querySelector('dialog[open]').scrollTop"), 0)
                self.check(page, "phone-code")

        touch = {"viewport": {"width": 390, "height": 300}, "device_scale_factor": 3, "is_mobile": True, "has_touch": True}
        page = self.open(touch, "list", tag="&scroll=touch")
        touch_page = page.context.new_cdp_session(page)
        touch_page.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": 195, "y": 250, "id": 0}]})
        for y in (220, 180, 140, 100):
            touch_page.send("Input.dispatchTouchEvent", {"type": "touchMove", "touchPoints": [{"x": 195, "y": y, "id": 0}]})
        touch_page.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
        page.wait_for_timeout(50)
        self.assertGreater(page.evaluate("() => scrollY"), 0)
        page.evaluate("() => scrollTo(0, 0)")
        page.keyboard.press("PageDown")
        page.wait_for_timeout(30)
        self.assertGreater(page.evaluate("() => scrollY"), 0)
        self.check(page, "list")

        dialog_touch = {"viewport": {"width": 390, "height": 390}, "device_scale_factor": 3, "is_mobile": True, "has_touch": True}
        page = self.open(dialog_touch, "phone-code", tag="&scroll=dialog-touch")
        dialog = page.locator("dialog[open]")
        box = dialog.bounding_box()
        page.evaluate("() => { document.querySelector('dialog[open]').scrollTop = 0; }")
        touch_dialog = page.context.new_cdp_session(page)
        x = box["x"] + box["width"] / 2
        touch_dialog.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": x, "y": box["y"] + box["height"] - 30, "id": 0}]})
        for dy in (10, 40, 80, 120):
            touch_dialog.send("Input.dispatchTouchEvent", {"type": "touchMove", "touchPoints": [{"x": x, "y": box["y"] + box["height"] - 30 - dy, "id": 0}]})
        touch_dialog.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
        page.wait_for_timeout(50)
        self.assertGreater(page.evaluate("() => document.querySelector('dialog[open]').scrollTop"), 0)
        self.check(page, "phone-code")


if __name__ == "__main__":
    unittest.main()
