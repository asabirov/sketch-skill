"""Browser checks of the pattern settings/connected-accounts.

The group sits in the wide settings window, and it is the full page on a phone. The card, the quiet
control, the mark of a linked row and the click path between the states.

Install: pip install -r requirements-dev.txt && python3 -m playwright install chromium
Without Playwright or its browser, these tests skip. With REQUIRE_BROWSER_TESTS=1, they fail instead.
"""
import json
import os
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parent))

try:
    from playwright.sync_api import Error as PlaywrightError
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None

from browser_fonts import GEIST_FONT_FACE, wait_for_geist

ROOT = pathlib.Path(__file__).parents[1]
RECORD = ROOT / "patterns" / "settings" / "connected-accounts"
PAGE = (RECORD / "sketch.html").as_uri()
STATES = ("none-connected", "connecting", "connected", "disconnect-confirm", "disconnected", "error", "mixed", "long-name")
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"
PHONE, TABLET, LAPTOP = (390, 844), (820, 1180), (1280, 800)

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

    def open(self, state, size, theme="light"):
        context = self.browser.new_context(viewport={"width": size[0], "height": size[1]}, color_scheme=theme)
        self.addCleanup(context.close)
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.on("console", lambda message: errors.append(message.text) if message.type == "error" else None)
        page.goto(f"{PAGE}#{state}")
        wait_for_geist(page)
        self.addCleanup(lambda: self.assertEqual(errors, []))
        return page

    def test_the_record_keeps_its_8_states_and_the_transition_labels(self):
        page = self.open("none-connected", LAPTOP)
        self.assertEqual(page.evaluate("[...document.querySelectorAll('[data-state]')].map(part => part.dataset.state)"), list(STATES))
        labels = {entry["label"] for entry in json.loads((RECORD / "transitions.json").read_text())}
        self.assertLessEqual(labels, set(STATES))

    def test_the_group_sits_in_the_wide_settings_window_on_a_laptop(self):
        for state in STATES:
            for theme in ("light", "dark"):
                with self.subTest(state=state, theme=theme):
                    box = self.open(state, LAPTOP, theme).evaluate(WINDOW)
                    self.assertEqual(box["current"], "Connected accounts")
                    self.assertEqual((box["width"], box["height"]), (1040, 768))
                    self.assertTrue(box["side_shown"] and box["outline_shown"])
                    self.assertEqual(box["title_size"], "24px")
                    self.assertEqual(box["lead_gap"], 32)
                    self.assertFalse(box["sideways"])

    def test_the_tablet_keeps_the_two_sides(self):
        box = self.open("mixed", TABLET).evaluate(WINDOW)
        self.assertTrue(box["side_shown"] and box["outline_shown"])
        self.assertEqual(box["current"], "Connected accounts")
        self.assertFalse(box["sideways"])

    def test_the_window_is_the_full_page_on_a_phone(self):
        for state in STATES:
            with self.subTest(state=state):
                box = self.open(state, PHONE).evaluate(WINDOW)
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
        self.assertTrue(page.locator("#other_none-connected").evaluate("dialog => dialog.open"))
        self.assertEqual(row.get_attribute("data-form"), "waiting")
        page.get_by_role("button", name="Allow").click()
        self.assertEqual(row.get_attribute("data-form"), "on")
        self.assertIn("Code host connected (sample)", page.locator(".sc_toast").first.inner_text())
        page.get_by_role("button", name="Disconnect Code host").click()
        self.assertTrue(page.locator("#ask_none-connected").evaluate("dialog => dialog.open"))
        page.locator("#ask_none-connected").get_by_role("button", name="Disconnect").click()
        self.assertEqual(row.get_attribute("data-form"), "off")
        self.assertIn("Code host disconnected (sample)", page.locator(".sc_toast").first.inner_text())

    def test_cancel_in_the_row_and_in_the_window_ends_the_wait_and_try_again_opens_the_window(self):
        page = self.open("none-connected", PHONE)
        row = page.locator("#row_none-connected_0")
        page.get_by_role("button", name="Connect Code host").click()
        page.locator("#other_none-connected").get_by_role("button", name="Cancel").click()
        self.assertEqual(row.get_attribute("data-form"), "off")
        page.get_by_role("button", name="Connect Code host").click()
        page.keyboard.press("Escape")
        self.assertEqual(row.get_attribute("data-form"), "waiting")
        page.get_by_role("button", name="Cancel the connection of Code host").click()
        self.assertEqual(row.get_attribute("data-form"), "off")
        failed = self.open("error", PHONE)
        failed.get_by_role("button", name="Try again to connect Code host").click()
        self.assertTrue(failed.locator("#other_error").evaluate("dialog => dialog.open"))
        self.assertEqual(failed.locator("#row_error_0").get_attribute("data-form"), "waiting")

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
