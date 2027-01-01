"""Browser checks of the pattern settings/connected-accounts.

The group sits in the wide settings window, and it is the full page on a phone. The card, the quiet
control, the mark of a linked row and the click path between the states.

Install: pip install -r requirements-dev.txt && python3 -m playwright install chromium
Without Playwright or its browser, these tests skip. With REQUIRE_BROWSER_TESTS=1, they fail instead.
"""
import json
import os
import pathlib
import re
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parent))

try:
    from playwright.sync_api import Error as PlaywrightError
    from playwright.sync_api import expect, sync_playwright
except ImportError:
    sync_playwright = None

from browser_fonts import GEIST_FONT_FACE, wait_for_geist

ROOT = pathlib.Path(__file__).parents[1]
RECORD = ROOT / "patterns" / "settings" / "connected-accounts"
PAGE = (RECORD / "sketch.html").as_uri()
STATES = ("none-connected", "connecting", "connected", "disconnect-confirm", "disconnected", "error", "mixed", "long-name")
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"
PHONE, TABLET, LAPTOP = (390, 844), (820, 1180), (1280, 800)
SIZES = ((390, 844), (844, 390), (820, 1180), (1280, 800), (1920, 1080), (360, 800), (466, 678), (984, 1016), (1536, 864), (2560, 1440))
DEVICES = ("Galaxy Z Fold 7", "Galaxy Z Fold 7 Cover", "Galaxy Z Flip 7", "Galaxy Z Flip 7 Cover")
DUO = ((466, 678), (890, 626))
TOUCH = {"device_scale_factor": 3, "is_mobile": True, "has_touch": True}
CLS_OBSERVER = """
window.ca_cls = 0;
new PerformanceObserver(list => {
  for (const entry of list.getEntries()) if (!entry.hadRecentInput) window.ca_cls += entry.value;
}).observe({ type: 'layout-shift', buffered: true });
"""
MEASURE = """() => {
  const section = document.querySelector('[data-state]:not([hidden])');
  const window_ = section.querySelector('.sc_window');
  const box = window_.getBoundingClientRect();
  const root = document.documentElement;
  const bad = [...section.querySelectorAll('*')]
    .filter(node => node.getClientRects().length && getComputedStyle(node).visibility !== 'hidden')
    .filter(node => { const rect = node.getBoundingClientRect(); return rect.left < -0.5 || rect.right > innerWidth + 0.5; })
    .map(node => `${node.tagName}.${node.className}`);
  return {
    state: section.dataset.state,
    sideways: root.scrollWidth > root.clientWidth || document.body.scrollWidth > innerWidth,
    cls: window.ca_cls || 0,
    bad,
    window: [box.left, box.top, box.width, box.height],
    focus_hidden: !!document.activeElement?.closest('section[data-state][hidden]'),
    focus_dialog: !!document.activeElement?.closest('dialog[open]'),
  };
}"""

CARDS = """() => [...document.querySelectorAll('[data-state]:not([hidden]) .sc_card[data-row]')].map(card => {
  const box = card.getBoundingClientRect();
  const row = card.querySelector('.sc_row').getBoundingClientRect();
  const control = [...card.querySelectorAll('.sc_row > .sc_act')].find(part => part.offsetParent);
  const fact = card.querySelector('.sc_fact').getBoundingClientRect();
  const button = control.getBoundingClientRect();
  const tile = card.querySelector('.sc_tile');
  return {
    top: box.top, bottom: box.bottom, left: box.left, right: box.right, width: box.width, height: box.height,
    form: card.dataset.form,
    control: control.textContent.trim(),
    button: [button.top, button.bottom, button.left, button.right, button.height],
    row: [row.top, row.bottom],
    fact_right: fact.right,
    tile_fill: getComputedStyle(tile).backgroundColor,
    check: !!card.querySelector('.sc_linked .sketch-icon') && card.querySelector('.sc_linked').offsetParent !== null,
    control_fill: getComputedStyle(control).backgroundColor,
    control_border: getComputedStyle(control).borderTopColor,
  };
})"""
WINDOW = """() => {
  const window_ = document.querySelector('[data-state]:not([hidden]) .sc_window');
  const box = window_.getBoundingClientRect();
  const title = window_.querySelector('.sc_title');
  const head = title.getBoundingClientRect();
  const lead = window_.querySelector('.sc_lead').getBoundingClientRect();
  const first = window_.querySelector('.sc_card[data-row]').getBoundingClientRect();
  const current = window_.querySelector('.sc_link[aria-current]');
  const outline = window_.querySelector(':scope > .sketch-outline');
  return {
    width: box.width, height: box.height, left: box.left, top: box.top,
    title_size: getComputedStyle(title).fontSize, title_top: head.top - box.top, title_left: head.left,
    lead_gap: first.top - lead.bottom,
    current: current && current.textContent.trim(),
    side_shown: !!window_.querySelector('.sc_side').offsetParent,
    outline_shown: !!outline && getComputedStyle(outline).display !== 'none',
    sideways: document.documentElement.scrollWidth > innerWidth,
  };
}"""


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class ConnectedAccountsBrowserTest(unittest.TestCase):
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

    def open(self, state, size=None, theme="light", options=None):
        options = dict(options or {"viewport": {"width": size[0], "height": size[1]}})
        context = self.browser.new_context(color_scheme=theme, timezone_id="UTC", **options)
        self.addCleanup(context.close)
        context.add_init_script(CLS_OBSERVER)
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.on("console", lambda message: errors.append(message.text) if message.type == "error" else None)
        page.goto(f"{PAGE}#{state}")
        wait_for_geist(page)
        expect(page.locator(f'section[data-state="{state}"]')).to_be_visible()
        self.addCleanup(lambda: self.assertEqual(errors, []))
        return page

    def screens(self):
        if os.environ.get("UI_MATRIX") != "full":
            return [(label, {"viewport": {"width": size[0], "height": size[1]}}) for label, size in (("phone", PHONE), ("tablet", TABLET), ("laptop", LAPTOP))]
        screens = [(f"{width}x{height}", {"viewport": {"width": width, "height": height}}) for width, height in SIZES]
        screens += [(name, {key: value for key, value in self.playwright.devices[name].items() if key != "default_browser_type"}) for name in DEVICES]
        screens += [(f"iPhone Duo {width}x{height}", {"viewport": {"width": width, "height": height}, **TOUCH}) for width, height in DUO]
        return screens

    def frames(self, page):
        page.evaluate("() => new Promise(done => requestAnimationFrame(() => requestAnimationFrame(done)))")

    def check_screen(self, page, state, window_box=None):
        self.frames(page)
        seen = page.evaluate(MEASURE)
        self.assertEqual(seen["state"], state)
        self.assertFalse(seen["sideways"], f"The {state} state scrolls sideways.")
        self.assertLess(seen["cls"], 0.1, f"The {state} state has a layout shift of {seen['cls']}.")
        self.assertEqual(seen["bad"], [], f"The {state} state has an element outside the screen.")
        self.assertFalse(seen["focus_hidden"], f"The {state} state keeps focus in a hidden part.")
        if window_box:
            for before, after in zip(window_box, seen["window"]):
                self.assertLessEqual(abs(after - before), 1, f"The {state} state moves the settings window.")
        return seen

    def section(self, page, state):
        section = page.locator(f'section[data-state="{state}"]')
        expect(section).to_be_visible()
        return section

    def test_the_record_keeps_its_8_states_and_the_transition_labels(self):
        page = self.open("none-connected", LAPTOP)
        self.assertEqual(page.evaluate("[...document.querySelectorAll('[data-state]')].map(part => part.dataset.state)"), list(STATES))
        labels = {entry["label"] for entry in json.loads((RECORD / "transitions.json").read_text())}
        self.assertLessEqual(labels, set(STATES))

    def test_every_local_class_and_dialog_is_used(self):
        source = (RECORD / "sketch.html").read_text(encoding="utf-8")
        css = re.search(r"<style>(.*?)</style>", source, re.S).group(1)
        markup = re.sub(r"<(?:style|script)\b.*?</(?:style|script)>", "", source, flags=re.S)
        scripts = " ".join(re.findall(r"<script[^>]*>(.*?)</script>", source, flags=re.S))
        css_classes = set(re.findall(r"\.(sc_[A-Za-z0-9_]+)", css))
        markup_classes = set()
        for value in re.findall(r'class="([^"]*)"', markup):
            markup_classes.update(value.split())
        markup_classes.update(re.findall(r"classList\.(?:add|remove|toggle)\(['\"]([^'\"]+)", scripts))
        self.assertEqual(sorted(css_classes - markup_classes), [])
        dialogs = set(re.findall(r'<dialog\b[^>]*\bid="([^"]+)"', markup))
        openers = set(re.findall(r'data-sketch-open="([^"]+)"', markup))
        self.assertEqual(sorted(dialogs - openers), [])
        self.assertEqual(sorted(openers - dialogs), [])

    def test_each_state_opens_at_phone_tablet_laptop_in_light_and_dark(self):
        for theme in ("light", "dark"):
            for label, size in (("phone", PHONE), ("tablet", TABLET), ("laptop", LAPTOP)):
                with self.subTest(theme=theme, screen=label):
                    page = self.open("none-connected", size, theme)
                    for state in STATES:
                        with self.subTest(theme=theme, screen=label, state=state):
                            page.evaluate("state => { location.hash = state; }", state)
                            self.section(page, state)
                            box = page.evaluate(WINDOW)
                            self.assertFalse(box["sideways"], f"The {state} state scrolls sideways.")
                            self.assertEqual(box["current"], "Connected accounts")
                            if size == LAPTOP:
                                self.assertEqual((box["width"], box["height"]), (1040, 768))
                                self.assertTrue(box["side_shown"] and box["outline_shown"])
                            elif size == TABLET:
                                self.assertTrue(box["side_shown"] and box["outline_shown"])
                            else:
                                self.assertEqual((box["left"], box["top"], box["width"], box["height"]), (0, 0, PHONE[0], PHONE[1]))
                                self.assertFalse(box["side_shown"])
                                self.assertFalse(box["outline_shown"])

    def test_each_state_and_interaction_fits_each_matrix_screen(self):
        for label, options in self.screens():
            with self.subTest(screen=label):
                page = self.open("none-connected", options=options)

                def reset(state):
                    page.goto(f"{PAGE}?case={state}#{state}")
                    wait_for_geist(page)
                    self.section(page, state)
                    page.evaluate("() => { window.ca_cls = 0; }")

                page.evaluate("() => { window.ca_cls = 0; }")
                window_box = self.check_screen(page, "none-connected")["window"]
                for state in STATES:
                    page.evaluate("state => { location.hash = state; }", state)
                    self.section(page, state)
                    self.check_screen(page, state, window_box)
                reset("none-connected")
                section = self.section(page, "none-connected")
                row = section.locator("#row_none-connected_0")
                connect = row.get_by_role("button", name="Connect Code host")
                connect.click()
                dialog = page.locator("#other_none-connected")
                expect(dialog).to_be_visible()
                self.assertTrue(self.check_screen(page, "none-connected", window_box)["focus_dialog"])
                dialog.get_by_role("button", name="Cancel").click()
                expect(dialog).to_be_hidden()
                expect(row).to_have_attribute("data-form", "off")
                expect(connect).to_be_focused()
                self.check_screen(page, "none-connected", window_box)
                connect.click()
                expect(dialog).to_be_visible()
                self.assertTrue(self.check_screen(page, "none-connected", window_box)["focus_dialog"])
                page.keyboard.press("Escape")
                expect(dialog).to_be_hidden()
                expect(row).to_have_attribute("data-form", "waiting")
                cancel = row.get_by_role("button", name="Cancel the connection of Code host")
                expect(cancel).to_be_focused()
                self.check_screen(page, "none-connected", window_box)
                cancel.click()
                expect(row).to_have_attribute("data-form", "off")
                expect(connect).to_be_focused()
                self.check_screen(page, "none-connected", window_box)

                reset("mixed")
                section = self.section(page, "mixed")
                row = section.locator("#row_mixed_0")
                disconnect = row.get_by_role("button", name="Disconnect Code host")
                disconnect.click()
                ask = page.locator("#ask_mixed")
                expect(ask).to_be_visible()
                self.assertTrue(self.check_screen(page, "mixed", window_box)["focus_dialog"])
                ask.get_by_role("button", name="Cancel").click()
                expect(ask).to_be_hidden()
                expect(row).to_have_attribute("data-form", "on")
                expect(disconnect).to_be_focused()
                self.check_screen(page, "mixed", window_box)
                disconnect.click()
                expect(ask).to_be_visible()
                page.keyboard.press("Escape")
                expect(ask).to_be_hidden()
                expect(row).to_have_attribute("data-form", "on")
                expect(disconnect).to_be_focused()
                self.check_screen(page, "mixed", window_box)
                disconnect.click()
                ask.get_by_role("button", name="Disconnect").click()
                expect(ask).to_be_hidden()
                expect(row).to_have_attribute("data-form", "off")
                expect(row.get_by_role("button", name="Connect Code host")).to_be_focused()
                self.check_screen(page, "mixed", window_box)

                reset("error")
                section = self.section(page, "error")
                row = section.locator("#row_error_0")
                row.get_by_role("button", name="Try again to connect Code host").click()
                dialog = page.locator("#other_error")
                expect(dialog).to_be_visible()
                self.assertTrue(self.check_screen(page, "error", window_box)["focus_dialog"])
                page.keyboard.press("Escape")
                expect(dialog).to_be_hidden()
                expect(row).to_have_attribute("data-form", "waiting")
                cancel = row.get_by_role("button", name="Cancel the connection of Code host")
                expect(cancel).to_be_focused()
                self.check_screen(page, "error", window_box)
                cancel.click()
                expect(row).to_have_attribute("data-form", "off")
                expect(row.get_by_role("button", name="Connect Code host")).to_be_focused()
                self.check_screen(page, "error", window_box)

    def test_the_group_sits_in_the_wide_settings_window_on_a_laptop(self):
        box = self.open("none-connected", LAPTOP).evaluate(WINDOW)
        self.assertEqual(box["title_size"], "24px")
        self.assertEqual(box["lead_gap"], 32)

    def test_the_tablet_keeps_the_two_sides(self):
        box = self.open("mixed", TABLET).evaluate(WINDOW)
        self.assertTrue(box["side_shown"] and box["outline_shown"])
        self.assertEqual(box["current"], "Connected accounts")
        self.assertFalse(box["sideways"])

    def test_the_window_is_the_full_page_on_a_phone(self):
        box = self.open("mixed", PHONE).evaluate(WINDOW)
        self.assertEqual((box["left"], box["top"], box["width"], box["height"]), (0, 0, PHONE[0], PHONE[1]))
        self.assertFalse(box["side_shown"])
        self.assertFalse(box["outline_shown"])
        self.assertFalse(box["sideways"])

    def test_the_cards_have_the_proportions_of_the_source_and_a_quiet_control(self):
        for size in (PHONE, TABLET, LAPTOP):
            with self.subTest(size=size):
                cards = self.open("mixed", size).evaluate(CARDS)
                self.assertEqual(len(cards), 4)
                for card, following in zip(cards, cards[1:] + [None]):
                    self.assertGreaterEqual(card["height"], 64)
                    if following:
                        self.assertAlmostEqual(following["top"] - card["bottom"], 12, delta=1)
                    top, bottom, left, right, height = card["button"]
                    self.assertGreaterEqual(height, 44)
                    self.assertGreaterEqual(top, card["row"][0])
                    self.assertLessEqual(bottom, card["row"][1])
                    self.assertGreaterEqual(left, card["fact_right"])
                    self.assertAlmostEqual(card["right"] - right, 8, delta=1)
                    self.assertEqual(card["control_fill"], "rgba(0, 0, 0, 0)")
                    self.assertEqual(card["control_border"], "rgba(0, 0, 0, 0)")
                if size == LAPTOP:
                    self.assertEqual(cards[0]["width"], 640)

    def test_a_linked_row_differs_from_a_row_with_no_link_by_more_than_colour(self):
        cards = self.open("mixed", LAPTOP).evaluate(CARDS)
        linked = [card for card in cards if card["form"] == "on"]
        plain = [card for card in cards if card["form"] == "off"]
        self.assertEqual((len(linked), len(plain)), (2, 2))
        for card in linked:
            self.assertTrue(card["check"])
            self.assertEqual(card["control"], "Disconnect")
        for card in plain:
            self.assertFalse(card["check"])
            self.assertTrue(card["control"].startswith("Connect"))
        self.assertNotEqual(linked[0]["tile_fill"], plain[0]["tile_fill"])

    def test_the_click_path_goes_from_none_to_connected_and_back(self):
        page = self.open("none-connected", LAPTOP)
        row = page.locator("#row_none-connected_0")
        page.get_by_role("button", name="Connect Code host").click()
        expect(page.locator("#other_none-connected")).to_be_visible()
        expect(row).to_have_attribute("data-form", "waiting")
        page.get_by_role("button", name="Allow").click()
        expect(row).to_have_attribute("data-form", "on")
        expect(page.locator(".sc_toast").first).to_contain_text("Code host connected (sample)")
        page.get_by_role("button", name="Disconnect Code host").click()
        expect(page.locator("#ask_none-connected")).to_be_visible()
        page.locator("#ask_none-connected").get_by_role("button", name="Disconnect").click()
        expect(row).to_have_attribute("data-form", "off")
        expect(page.locator(".sc_toast").first).to_contain_text("Code host disconnected (sample)")

    def test_each_account_keeps_its_true_state_across_the_states(self):
        page = self.open("mixed", LAPTOP)
        mixed = self.section(page, "mixed")
        code, chat, calendar, notes = (mixed.locator(f"#row_mixed_{index}") for index in range(4))
        code.get_by_role("button", name="Disconnect Code host").click()
        dialog = page.locator("#ask_mixed")
        expect(dialog).to_be_visible()
        dialog.get_by_role("button", name="Cancel").click()
        expect(dialog).to_be_hidden()
        expect(code).to_have_attribute("data-form", "on")
        code.get_by_role("button", name="Disconnect Code host").click()
        dialog.get_by_role("button", name="Disconnect").click()
        expect(code).to_have_attribute("data-form", "off")
        expect(calendar).to_have_attribute("data-form", "on")
        page.evaluate("location.hash = 'connected'")
        connected = self.section(page, "connected")
        expect(connected.locator("#row_connected_0")).to_have_attribute("data-form", "off")
        expect(connected.locator("#row_connected_2")).to_have_attribute("data-form", "on")
        page.evaluate("location.hash = 'mixed'")
        self.section(page, "mixed")
        expect(code).to_have_attribute("data-form", "off")
        expect(calendar).to_have_attribute("data-form", "on")
        chat.get_by_role("button", name="Connect Team chat").click()
        other = page.locator("#other_mixed")
        expect(other).to_be_visible()
        other.get_by_role("button", name="Cancel").click()
        expect(chat).to_have_attribute("data-form", "off")
        chat.get_by_role("button", name="Connect Team chat").click()
        other.get_by_role("button", name="Allow").click()
        expect(chat).to_have_attribute("data-form", "on")
        page.evaluate("location.hash = 'none-connected'")
        none = self.section(page, "none-connected")
        expect(none.locator("#row_none-connected_0")).to_have_attribute("data-form", "off")
        expect(none.locator("#row_none-connected_1")).to_have_attribute("data-form", "on")
        expect(none.locator("#row_none-connected_2")).to_have_attribute("data-form", "on")
        expect(none.locator("#row_none-connected_3")).to_have_attribute("data-form", "off")

        page = self.open("error", LAPTOP)
        failed = self.section(page, "error")
        row = failed.locator("#row_error_0")
        row.get_by_role("button", name="Try again to connect Code host").click()
        expect(page.locator("#other_error")).to_be_visible()
        expect(row).to_have_attribute("data-form", "waiting")
        page.keyboard.press("Escape")
        expect(page.locator("#other_error")).to_be_hidden()
        expect(row).to_have_attribute("data-form", "waiting")
        page.evaluate("location.hash = 'connecting'")
        connecting = self.section(page, "connecting")
        expect(connecting.locator("#row_connecting_0")).to_have_attribute("data-form", "waiting")
        page.evaluate("location.hash = 'error'")
        self.section(page, "error")
        expect(row).to_have_attribute("data-form", "waiting")
        row.get_by_role("button", name="Cancel the connection of Code host").click()
        expect(row).to_have_attribute("data-form", "off")
        page.evaluate("location.hash = 'connected'")
        expect(self.section(page, "connected").locator("#row_connected_0")).to_have_attribute("data-form", "off")

    def test_dialog_close_keeps_focus_on_the_current_control(self):
        page = self.open("none-connected", LAPTOP)
        row = page.locator("#row_none-connected_0")
        row.get_by_role("button", name="Connect Code host").click()
        dialog = page.locator("#other_none-connected")
        expect(dialog).to_be_visible()
        dialog.get_by_role("button", name="Cancel").click()
        expect(row).to_have_attribute("data-form", "off")
        expect(row.get_by_role("button", name="Connect Code host")).to_be_focused()
        row.get_by_role("button", name="Connect Code host").click()
        dialog.get_by_role("button", name="Allow").click()
        expect(row).to_have_attribute("data-form", "on")
        expect(row.get_by_role("button", name="Disconnect Code host")).to_be_focused()
        row.get_by_role("button", name="Disconnect Code host").click()
        ask = page.locator("#ask_none-connected")
        expect(ask).to_be_visible()
        ask.get_by_role("button", name="Cancel").click()
        expect(row).to_have_attribute("data-form", "on")
        expect(row.get_by_role("button", name="Disconnect Code host")).to_be_focused()
        row.get_by_role("button", name="Disconnect Code host").click()
        ask.get_by_role("button", name="Disconnect").click()
        expect(row).to_have_attribute("data-form", "off")
        expect(row.get_by_role("button", name="Connect Code host")).to_be_focused()
        row.get_by_role("button", name="Connect Code host").click()
        page.keyboard.press("Escape")
        expect(dialog).to_be_hidden()
        expect(row).to_have_attribute("data-form", "waiting")
        cancel = row.get_by_role("button", name="Cancel the connection of Code host")
        expect(cancel).to_be_focused()
        cancel.click()
        expect(row).to_have_attribute("data-form", "off")
        expect(row.get_by_role("button", name="Connect Code host")).to_be_focused()

    def test_cancel_in_the_row_and_in_the_window_ends_the_wait_and_try_again_opens_the_window(self):
        page = self.open("none-connected", PHONE)
        row = page.locator("#row_none-connected_0")
        page.get_by_role("button", name="Connect Code host").click()
        page.locator("#other_none-connected").get_by_role("button", name="Cancel").click()
        expect(row).to_have_attribute("data-form", "off")
        page.get_by_role("button", name="Connect Code host").click()
        page.keyboard.press("Escape")
        expect(row).to_have_attribute("data-form", "waiting")
        page.get_by_role("button", name="Cancel the connection of Code host").click()
        expect(row).to_have_attribute("data-form", "off")
        failed = self.open("error", PHONE)
        failed.get_by_role("button", name="Try again to connect Code host").click()
        expect(failed.locator("#other_error")).to_be_visible()
        expect(failed.locator("#row_error_0")).to_have_attribute("data-form", "waiting")

    def test_the_scroller_hides_its_bar_while_wheel_and_keys_scroll(self):
        page = self.open("mixed", (1280, 400))
        scroller = page.locator('[data-state="mixed"] .sc_scroller')
        facts = scroller.evaluate("""e => {
          const style = getComputedStyle(e);
          return {
            scrolls: e.scrollHeight > e.clientHeight,
            overflowY: style.overflowY,
            scrollbarWidth: style.scrollbarWidth,
            barWidth: e.offsetWidth - e.clientWidth,
          };
        }""")
        self.assertTrue(facts["scrolls"])
        self.assertEqual(facts["overflowY"], "auto")
        self.assertEqual(facts["scrollbarWidth"], "none")
        self.assertEqual(facts["barWidth"], 0)
        scroller.evaluate("e => { e.scrollTop = 0; }")
        box = scroller.bounding_box()
        page.mouse.move(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)
        page.mouse.wheel(0, 160)
        page.wait_for_function("() => document.querySelector('section[data-state=\"mixed\"]:not([hidden]) .sc_scroller').scrollTop > 0")
        scroller.evaluate("e => { e.scrollTop = 0; }")
        page.locator('[data-state="mixed"] #row_mixed_0').get_by_role("button", name="Disconnect Code host").focus()
        page.keyboard.press("PageDown")
        page.wait_for_function("() => document.querySelector('section[data-state=\"mixed\"]:not([hidden]) .sc_scroller').scrollTop > 0")
        self.assertFalse(page.evaluate(WINDOW)["sideways"])

    def test_the_back_button_of_a_phone_shows_the_sections_and_a_section_shows_its_page(self):
        page = self.open("mixed", PHONE)
        page.locator("[data-state='mixed'] .sc_back").click()
        self.assertTrue(page.locator("[data-state='mixed'] .sc_side").evaluate("side => side.offsetParent !== null"))
        page.get_by_role("button", name="Profile").click()
        self.assertEqual(page.locator("[data-state='mixed'] .sc_title").inner_text(), "Profile")
        self.assertFalse(page.locator("[data-state='mixed'] .sc_cards").evaluate("list => list.offsetParent !== null"))

    def test_the_two_windows_of_a_state_open_over_the_settings_window(self):
        for state, layer in (("connecting", "other_connecting"), ("disconnect-confirm", "ask_disconnect-confirm")):
            with self.subTest(state=state):
                page = self.open(state, LAPTOP)
                self.assertEqual(page.evaluate("[...document.querySelectorAll('dialog[open]')].map(dialog => dialog.id)"), [f"window_{state}", layer])


if __name__ == "__main__":
    unittest.main()
