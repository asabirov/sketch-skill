"""Browser checks of the api-keys pattern and its signing-key variation."""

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
FOLDER = ROOT / "patterns" / "settings" / "api-keys"
API = (FOLDER / "sketch.html").as_uri()
SIGN = (FOLDER / "sketch-signing-key.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"
STATES = {
    API: ["empty", "create", "created", "list", "revoke-confirm", "revoked", "error", "long-name"],
    SIGN: ["signing-key-empty", "signing-key-add", "signing-key-added"],
}
PLATFORMS = [("phone", 390, 844), ("tablet", 820, 1180), ("laptop", 1280, 800)]
THEMES = ("light", "dark")

CLS_OBSERVER = """
window.ak_cls = 0;
new PerformanceObserver(list => {
  for (const entry of list.getEntries()) if (!entry.hadRecentInput) window.ak_cls += entry.value;
}).observe({ type: 'layout-shift', buffered: true });
"""


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class ApiKeysBrowserTest(unittest.TestCase):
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

    def context(self, width, height, **options):
        context = self.browser.new_context(viewport={"width": width, "height": height}, **options)
        context.add_init_script(CLS_OBSERVER)
        context.add_init_script(GEIST_FONT_FACE)
        return context

    def open(self, url, state, width=390, height=844, theme=None, **options):
        context = self.context(width, height, **options)
        self.addCleanup(context.close)
        page = context.new_page()
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        query = f"?theme={theme}" if theme else ""
        page.goto(f"{url}{query}#{state}")
        wait_for_geist(page)
        return page, errors

    def test_each_state_opens_at_phone_tablet_and_laptop_in_both_themes(self):
        for url, states in STATES.items():
            for state in states:
                for platform, width, height in PLATFORMS:
                    for theme in THEMES:
                        with self.subTest(file=pathlib.Path(url).name, state=state, platform=platform, theme=theme):
                            context = self.context(width, height)
                            try:
                                page = context.new_page()
                                errors = []
                                page.on("pageerror", lambda error: errors.append(str(error)))
                                page.goto(f"{url}?theme={theme}#{state}")
                                wait_for_geist(page)
                                facts = page.evaluate("""() => {
                                    const shown = [...document.querySelectorAll('[data-state]')].find(section => !section.hidden);
                                    const dialog = document.querySelector('dialog[open]');
                                    const clipped = [...document.querySelectorAll('*')].filter(element => {
                                        if (element.closest('dialog:not([open])') || element.closest('[hidden]')) return false;
                                        const box = element.getBoundingClientRect();
                                        const style = getComputedStyle(element);
                                        return box.width > 0 && box.height > 0 && style.visibility !== 'hidden'
                                            && (box.left < -1 || box.right > innerWidth + 1);
                                    }).map(element => element.tagName + '.' + (typeof element.className === 'string' ? element.className : ''));
                                    const box = dialog?.getBoundingClientRect();
                                    return {
                                        state: shown?.dataset.state,
                                        theme: document.documentElement.dataset.theme,
                                        sideways: document.documentElement.scrollWidth > innerWidth || document.body.scrollWidth > innerWidth,
                                        clipped: clipped.slice(0, 5),
                                        dialog: dialog?.id ?? null,
                                        dialogInside: box ? box.left >= 0 && box.right <= innerWidth && box.top >= 0 && box.bottom <= innerHeight : true,
                                        dialogSideways: dialog ? dialog.scrollWidth > dialog.clientWidth : false,
                                        focusInside: dialog ? !!document.activeElement?.closest('dialog[open]') : true,
                                        cls: window.ak_cls,
                                    };
                                }""")
                                self.assertEqual(facts["state"], state)
                                self.assertEqual(facts["theme"], theme)
                                self.assertFalse(facts["sideways"])
                                self.assertEqual(facts["clipped"], [])
                                self.assertTrue(facts["dialogInside"])
                                self.assertFalse(facts["dialogSideways"])
                                self.assertTrue(facts["focusInside"])
                                self.assertLess(facts["cls"], 0.1)
                                self.assertEqual(errors, [])
                            finally:
                                context.close()

    def test_create_a_key_with_chosen_permissions_and_copy_it(self):
        page, errors = self.open(API, "list")
        section = page.locator("[data-state]:not([hidden])")
        section.get_by_role("button", name="New API key").click()
        dialog = page.get_by_role("dialog", name="New API key")
        expect(dialog).to_be_visible()
        field = dialog.get_by_label("Key name")
        expect(field).to_be_focused()
        field.fill("Release notes")
        perms = dialog.locator(".sc_perms")
        expect(perms).to_be_visible()
        dialog.get_by_label("Full access").check()
        expect(perms).to_be_hidden()
        dialog.get_by_label("Only the permissions that you choose").check()
        expect(perms).to_be_visible()
        dialog.get_by_role("button", name="Create").click()
        created = page.get_by_role("dialog", name="API key created")
        expect(created).to_be_visible()
        expect(created).to_contain_text("Copy the key now. It does not show again.")
        created.get_by_role("button", name="Copy").click()
        expect(created.get_by_role("button", name="Copied")).to_be_visible()
        created.get_by_role("button", name="Done").click()
        expect(page.locator("dialog[open]")).to_have_count(0)
        section = page.locator("[data-state]:not([hidden])")
        expect(section).to_have_attribute("data-state", "list")
        expect(section.get_by_role("button", name="New API key")).to_be_focused()
        self.assertEqual(errors, [])

    def test_a_duplicate_key_name_shows_the_error_and_new_text_clears_it(self):
        page, errors = self.open(API, "list")
        page.locator("[data-state]:not([hidden])").get_by_role("button", name="New API key").click()
        dialog = page.get_by_role("dialog", name="New API key")
        dialog.get_by_role("button", name="Create").click()
        expect(page.locator("[data-state]:not([hidden])")).to_have_attribute("data-state", "error")
        dialog = page.get_by_role("dialog", name="New API key")
        field = dialog.get_by_label("Key name")
        expect(field).to_have_attribute("aria-invalid", "true")
        expect(field).to_have_accessible_description("Error: You have a key with this name. Use another name.")
        expect(field).to_be_focused()
        field.fill("Report export")
        expect(field).not_to_have_attribute("aria-invalid", "true")
        expect(dialog.get_by_text("Error: You have a key with this name. Use another name.")).to_be_hidden()
        dialog.get_by_role("button", name="Create").click()
        expect(page.locator("[data-state]:not([hidden])")).to_have_attribute("data-state", "error")
        expect(page.get_by_role("dialog", name="New API key")).to_be_visible()
        expect(field).to_have_attribute("aria-invalid", "true")
        expect(field).to_have_accessible_description("Error: You have a key with this name. Use another name.")
        expect(field).to_be_focused()
        field.fill("Build cache")
        expect(field).not_to_have_attribute("aria-invalid", "true")
        expect(dialog.get_by_text("Error: You have a key with this name. Use another name.")).to_be_hidden()
        dialog.get_by_role("button", name="Create").click()
        expect(page.locator("[data-state]:not([hidden])")).to_have_attribute("data-state", "created")
        expect(page.get_by_role("dialog", name="API key created")).to_be_visible()
        self.assertEqual(errors, [])

    def test_cancel_and_escape_close_windows_and_return_focus(self):
        page, errors = self.open(API, "empty")
        opener = page.locator("[data-state]:not([hidden])").get_by_role("button", name="New API key")
        opener.click()
        page.get_by_role("dialog", name="New API key").get_by_role("button", name="Cancel").click()
        expect(page.locator("dialog[open]")).to_have_count(0)
        expect(opener).to_be_focused()
        opener.click()
        page.keyboard.press("Escape")
        expect(page.locator("dialog[open]")).to_have_count(0)
        expect(opener).to_be_focused()
        self.assertEqual(errors, [])

        page, errors = self.open(API, "create")
        expect(page.get_by_role("dialog", name="New API key")).to_be_visible()
        page.keyboard.press("Escape")
        expect(page.locator("[data-state]:not([hidden])")).to_have_attribute("data-state", "empty")
        expect(page.locator("[data-state]:not([hidden])").get_by_role("button", name="New API key")).to_be_focused()
        self.assertEqual(errors, [])

        page, errors = self.open(API, "error")
        page.keyboard.press("Escape")
        expect(page.locator("[data-state]:not([hidden])")).to_have_attribute("data-state", "list")
        expect(page.locator("[data-state]:not([hidden])").get_by_role("button", name="New API key")).to_be_focused()
        self.assertEqual(errors, [])

        page, errors = self.open(API, "revoke-confirm")
        page.keyboard.press("Escape")
        expect(page.locator("[data-state]:not([hidden])")).to_have_attribute("data-state", "list")
        expect(page.locator("[data-state]:not([hidden])").get_by_role("button", name="Revoke Report export")).to_be_focused()
        self.assertEqual(errors, [])

        page, errors = self.open(SIGN, "signing-key-add")
        page.keyboard.press("Escape")
        expect(page.locator("[data-state]:not([hidden])")).to_have_attribute("data-state", "signing-key-empty")
        expect(page.locator("[data-state]:not([hidden])").get_by_role("button", name="Add key")).to_be_focused()
        self.assertEqual(errors, [])

    def test_revoke_removes_the_row_and_the_last_key_opens_the_empty_state(self):
        page, errors = self.open(API, "list")
        section = page.locator("[data-state]:not([hidden])")
        section.get_by_role("button", name="Revoke Report export").click()
        dialog = page.get_by_role("dialog", name="Revoke the key Report export?")
        expect(dialog).to_be_visible()
        dialog.get_by_role("button", name="Cancel").click()
        expect(dialog).not_to_be_visible()
        expect(section.get_by_role("button", name="Revoke Report export")).to_be_focused()
        expect(section.locator("[data-item]")).to_have_count(2)
        section.get_by_role("button", name="Revoke Report export").click()
        page.get_by_role("dialog", name="Revoke the key Report export?").get_by_role("button", name="Revoke").click()
        expect(section.locator("[data-item]")).to_have_count(1)
        expect(page.get_by_role("status")).to_have_text("API key revoked (sample)")
        expect(section.get_by_role("button", name="Revoke Deploy script")).to_be_focused()
        section.get_by_role("button", name="Revoke Deploy script").click()
        page.get_by_role("dialog", name="Revoke the key Deploy script?").get_by_role("button", name="Revoke").click()
        expect(page.locator("[data-state]:not([hidden])")).to_have_attribute("data-state", "empty")
        expect(page.locator("[data-state]:not([hidden])").get_by_role("button", name="New API key")).to_be_focused()
        expect(page.locator("[data-state]:not([hidden])")).to_contain_text("No API keys created")
        self.assertEqual(errors, [])

    def test_signing_key_adds_and_removes_the_public_key(self):
        page, errors = self.open(SIGN, "signing-key-empty")
        page.locator("[data-state]:not([hidden])").get_by_role("button", name="Add key").click()
        dialog = page.get_by_role("dialog", name="Add signing key")
        expect(dialog.get_by_label("Public key")).to_be_focused()
        dialog.get_by_role("button", name="Add", exact=True).click()
        expect(page.locator("[data-state]:not([hidden])")).to_have_attribute("data-state", "signing-key-added")
        expect(page.locator("[data-state]:not([hidden])")).to_contain_text("SHA256:sample4Hq9Zt2LmX7cVb1NpR8w")
        expect(page.locator("[data-state]:not([hidden])")).to_contain_text("ed25519")
        page.locator("[data-state]:not([hidden])").get_by_role("button", name="Remove").click()
        expect(page.locator("[data-state]:not([hidden])")).to_have_attribute("data-state", "signing-key-empty")
        expect(page.locator("[data-state]:not([hidden])")).to_contain_text("No signing key added")
        self.assertEqual(errors, [])

    def test_a_tall_window_hides_its_scroll_bar_and_scrolls_with_wheel_keys_and_touch(self):
        page, errors = self.open(API, "create", 844, 390)
        dialog = page.locator("dialog[open]")
        self.assertGreater(dialog.evaluate("dialog => dialog.scrollHeight"), dialog.evaluate("dialog => dialog.clientHeight"))
        self.assertEqual(dialog.evaluate("dialog => getComputedStyle(dialog).scrollbarWidth"), "none")
        self.assertEqual(page.locator("[data-state]:not([hidden])").evaluate("section => getComputedStyle(section).scrollbarWidth"), "none")
        box = dialog.bounding_box()
        page.mouse.move(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)
        page.mouse.wheel(0, 300)
        page.wait_for_function("() => document.querySelector('dialog[open]').scrollTop > 0")
        dialog.evaluate("dialog => { dialog.scrollTop = 0; }")
        page.keyboard.press("PageDown")
        page.wait_for_function("() => document.querySelector('dialog[open]').scrollTop > 0")
        self.assertEqual(errors, [])

        context = self.context(844, 390, is_mobile=True, has_touch=True)
        try:
            page = context.new_page()
            errors = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.goto(f"{API}#create")
            wait_for_geist(page)
            dialog = page.locator("dialog[open]")
            box = dialog.bounding_box()
            x = box["x"] + box["width"] / 2
            touch = context.new_cdp_session(page)
            touch.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": x, "y": 300, "id": 0}]})
            touch.send("Input.dispatchTouchEvent", {"type": "touchMove", "touchPoints": [{"x": x, "y": 160, "id": 0}]})
            touch.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
            page.wait_for_function("() => document.querySelector('dialog[open]').scrollTop > 0")
            self.assertEqual(errors, [])
        finally:
            context.close()

    def test_one_tone_sits_behind_the_card_and_the_card_has_no_hover_fill(self):
        page, errors = self.open(API, "list")
        facts = page.evaluate("""() => {
            const body = getComputedStyle(document.body);
            const sheet = getComputedStyle(document.querySelector('[data-state]:not([hidden])'));
            const card = document.querySelector('[data-state]:not([hidden]) .sc_card');
            const outline = card.querySelector(':scope > .sketch-outline path');
            return {
                page: body.backgroundColor,
                tone: sheet.backgroundColor,
                fill: getComputedStyle(outline).fill,
                row: getComputedStyle(card.querySelector('.sc_row')).backgroundColor,
                paper: body.getPropertyValue('--sketch-page').trim(),
            };
        }""")
        self.assertNotEqual(facts["tone"], facts["page"])
        self.assertEqual(facts["fill"], facts["page"])
        card = page.locator("[data-state]:not([hidden]) .sc_card")
        card.hover()
        self.assertEqual(card.evaluate("card => getComputedStyle(card).backgroundColor"), "rgba(0, 0, 0, 0)")
        self.assertEqual(card.locator(".sc_row").first.evaluate("row => getComputedStyle(row).backgroundColor"), "rgba(0, 0, 0, 0)")
        self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
