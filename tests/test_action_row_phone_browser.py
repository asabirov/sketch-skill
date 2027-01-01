"""Browser checks of the phone states of the action-row sketch, in the headless Chromium of Playwright.

The row of actions sits under the balance. More opens a sheet, and a tap on an action opens its own screen.

Install: pip install -r requirements-dev.txt && python3 -m playwright install chromium
Without Playwright or its browser, these tests skip. With REQUIRE_BROWSER_TESTS=1, they fail instead.
"""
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
SKETCH = (ROOT / "patterns" / "navigation" / "action-row" / "sketch.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class ActionRowPhoneBrowserTest(unittest.TestCase):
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

    def open(self, state, width=390, height=844):
        context = self.browser.new_context(
            viewport={"width": width, "height": height}, reduced_motion="reduce", timezone_id="UTC"
        )
        self.addCleanup(context.close)
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        page.goto(f"{SKETCH}#{state}")
        wait_for_geist(page)
        section = page.locator(f'section[data-state="{state}"]')
        expect(section).to_be_visible()
        return page, section

    def test_the_row_has_4_slots_of_the_same_width_in_one_line(self):
        for width in (320, 390, 430):
            with self.subTest(width=width):
                page, section = self.open("phone-actions", width, 844)
                boxes = [slot.bounding_box() for slot in section.locator(".qa_action").all()]
                self.assertEqual(len(boxes), 4)
                self.assertEqual(len({round(box["y"]) for box in boxes}), 1)
                self.assertEqual(len({round(box["width"]) for box in boxes}), 1)
                for box in boxes:
                    self.assertGreaterEqual(box["width"], 44)
                    self.assertGreaterEqual(box["height"], 44)
                self.assertLessEqual(max(box["x"] + box["width"] for box in boxes), width)

    def test_the_row_sits_under_the_balance(self):
        page, section = self.open("phone-actions")
        balance = section.locator(".qa_balance").bounding_box()
        row = section.locator(".qa_actions").bounding_box()
        self.assertLess(balance["y"] + balance["height"], row["y"])
        self.assertLess(row["y"] - (balance["y"] + balance["height"]), 40)

    def test_the_screen_does_not_scroll_sideways(self):
        for state in ("phone-actions", "phone-more-open", "phone-action-started", "phone-page-started"):
            for width in (320, 390, 430, 780):
                with self.subTest(state=state, width=width):
                    page, _ = self.open(state, width, 640)
                    self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), width)

    def test_each_phone_state_fills_its_frame(self):
        for state in ("phone-actions", "phone-more-open", "phone-action-started", "phone-page-started"):
            for width, height in ((320, 568), (390, 844), (430, 932), (780, 844), (775, 1677)):
                with self.subTest(state=state, width=width, height=height):
                    _, section = self.open(state, width, height)
                    box = section.locator(".qa_phone").bounding_box()
                    self.assertEqual((box["x"], box["y"]), (0, 0))
                    self.assertAlmostEqual(box["width"], width, delta=1)
                    self.assertAlmostEqual(box["height"], height, delta=1)

    def test_the_main_button_sits_at_the_foot_of_a_tall_frame(self):
        for state in ("phone-action-started",):
            for width, height in ((390, 844), (390, 1400), (775, 1677)):
                with self.subTest(width=width, height=height):
                    _, section = self.open(state, width, height)
                    foot = section.locator(".qa_foot").bounding_box()
                    self.assertAlmostEqual(foot["y"] + foot["height"], height, delta=1)
                    button = section.get_by_role("button", name="Review", exact=True).bounding_box()
                    self.assertGreaterEqual(button["height"], 44)
                    self.assertGreater(button["y"], height - 100)

    def test_each_phone_state_fills_a_frame_that_zooms_the_page(self):
        for state in ("phone-actions", "phone-more-open", "phone-action-started", "phone-page-started"):
            for zoom in (0.5, 2):
                with self.subTest(state=state, zoom=zoom):
                    page, section = self.open(state, 390, 844)
                    page.evaluate("zoom => { document.documentElement.style.zoom = zoom; }", zoom)
                    box = section.locator(".qa_phone").bounding_box()
                    self.assertEqual((box["x"], box["y"]), (0, 0))
                    self.assertAlmostEqual(box["width"], 390, delta=1)
                    self.assertAlmostEqual(box["height"], 844, delta=1)

    def test_the_main_button_sits_at_the_foot_of_a_frame_that_zooms_the_page(self):
        page, section = self.open("phone-actions", 390, 844)
        page.evaluate("document.documentElement.style.zoom = 0.5")
        section.get_by_role("button", name="Request").click()
        started = page.locator('section[data-state="phone-action-started"]')
        button = started.get_by_role("button", name="Send request", exact=True).bounding_box()
        foot = started.locator(".qa_foot").bounding_box()
        self.assertAlmostEqual(foot["y"] + foot["height"], 844, delta=1)
        self.assertGreater(button["y"], 844 - 50)

    def test_the_message_of_a_main_button_does_not_cover_the_button(self):
        for job, name in (("Add money", "Review"), ("Send", "Review"), ("Request", "Send request"), ("Spend limits", "Save")):
            for zoom in (1, 0.5, 2):
                with self.subTest(job=job, zoom=zoom):
                    page, section = self.open("phone-actions", 390, 844)
                    page.evaluate("zoom => { document.documentElement.style.zoom = zoom; }", zoom)
                    if job == "Spend limits":
                        section.get_by_role("button", name="More").click()
                        section = page.locator('section[data-state="phone-more-open"]')
                    section.get_by_role("button", name=job).click()
                    button = page.locator("[data-cta]:visible")
                    expect(button).to_have_text(name)
                    button.click()
                    message = page.locator(".sketch-toast")
                    expect(message).to_be_visible()
                    expect(message).to_contain_text("Nothing is sent")
                    message_box, button_box = message.bounding_box(), button.bounding_box()
                    self.assertGreaterEqual(message_box["y"], 0)
                    self.assertLessEqual(message_box["y"] + message_box["height"], button_box["y"])

    def test_browser_back_gives_the_focus_to_the_control_that_opened_the_screen(self):
        page, section = self.open("phone-actions")
        section.get_by_role("button", name="Request").click()
        started = page.locator('section[data-state="phone-action-started"]')
        expect(started.get_by_role("button", name="Back")).to_be_focused()
        page.go_back()
        expect(section.get_by_role("button", name="Request")).to_be_focused()

    def test_browser_back_goes_through_the_sheet_to_more(self):
        page, section = self.open("phone-actions")
        section.get_by_role("button", name="More").click()
        sheet = page.locator('section[data-state="phone-more-open"]')
        sheet.get_by_role("button", name="Statements").click()
        started = page.locator('section[data-state="phone-page-started"]')
        expect(started.get_by_role("button", name="Back")).to_be_focused()
        page.go_back()
        expect(sheet.get_by_role("button", name="Statements")).to_be_focused()
        page.go_back()
        expect(section.get_by_role("button", name="More")).to_be_focused()

    def test_browser_back_after_the_back_button_gives_the_focus_to_the_screen(self):
        page, section = self.open("phone-actions")
        section.get_by_role("button", name="Request").click()
        started = page.locator('section[data-state="phone-action-started"]')
        started.get_by_role("button", name="Back").click()
        expect(section.get_by_role("button", name="Request")).to_be_focused()
        page.go_back()
        expect(started.get_by_role("button", name="Back")).to_be_focused()

    def test_browser_back_after_a_tap_beside_the_sheet_gives_the_focus_to_close(self):
        page, section = self.open("phone-actions")
        section.get_by_role("button", name="More").click()
        sheet = page.locator('section[data-state="phone-more-open"]')
        expect(sheet.get_by_role("button", name="Close")).to_be_focused()
        sheet.locator(".qa_scrim").click(position={"x": 20, "y": 20})
        expect(section.get_by_role("button", name="More")).to_be_focused()
        page.go_back()
        expect(sheet.get_by_role("button", name="Close")).to_be_focused()

    def test_more_opens_a_sheet_and_escape_closes_it(self):
        page, section = self.open("phone-actions")
        section.get_by_role("button", name="More").click()
        sheet = page.locator('section[data-state="phone-more-open"]')
        expect(sheet).to_be_visible()
        expect(sheet.get_by_role("dialog", name="More actions")).to_be_visible()
        expect(sheet.get_by_role("button", name="Close")).to_be_focused()
        self.assertTrue(sheet.locator(".qa_body").evaluate("node => node.inert"))
        page.keyboard.press("Escape")
        expect(section).to_be_visible()
        expect(section.get_by_role("button", name="More")).to_be_focused()

    def test_the_sheet_holds_only_the_other_jobs_with_a_line_of_help(self):
        _, sheet = self.open("phone-more-open")
        names = [row.locator("b").inner_text() for row in sheet.locator(".qa_job").all()]
        self.assertEqual(names, ["Statements", "Spend limits", "Account details"])
        for row in sheet.locator(".qa_job").all():
            self.assertGreaterEqual(row.bounding_box()["height"], 44)
            self.assertTrue(row.locator("small").inner_text())

    def test_each_control_has_a_target_of_44_px(self):
        for state in ("phone-actions", "phone-more-open", "phone-action-started", "phone-page-started"):
            with self.subTest(state=state):
                page, _ = self.open(state, 320, 640)
                small = page.evaluate("""() => [...document.querySelectorAll('[data-state]:not([hidden]) :is(button, input, select)')]
                    .filter(node => node.checkVisibility() && !node.closest('[inert]'))
                    .map(node => [node.textContent.trim() || node.getAttribute('aria-label'), node.getBoundingClientRect()])
                    .filter(([, box]) => box.width < 43.5 || box.height < 43.5)
                    .map(([name]) => name)""")
                self.assertEqual(small, [])

    def test_a_tap_opens_the_screen_of_the_job_and_back_returns(self):
        page, section = self.open("phone-actions")
        section.get_by_role("button", name="Request").click()
        started = page.locator('section[data-state="phone-action-started"]')
        expect(started.get_by_role("heading", name="Request money")).to_be_visible()
        expect(started.get_by_label("From", exact=True)).to_be_visible()
        expect(started.get_by_label("Amount")).to_be_visible()
        expect(started.get_by_role("button", name="Send request", exact=True)).to_be_visible()
        expect(started.get_by_role("button", name="Send", exact=True)).to_have_count(0)
        started.get_by_role("button", name="Back").click()
        expect(section).to_be_visible()
        expect(section.get_by_role("button", name="Request")).to_be_focused()

    def test_add_money_asks_for_an_account_and_not_for_a_person(self):
        _, started = self.open("phone-action-started")
        expect(started.get_by_role("heading", name="Add money")).to_be_visible()
        expect(started.get_by_label("From account")).to_be_visible()
        expect(started.get_by_role("button", name="Review", exact=True)).to_be_visible()
        expect(started.get_by_label("To", exact=True)).to_be_hidden()

    def test_a_job_of_the_sheet_opens_its_own_screen(self):
        page, section = self.open("phone-actions")
        section.get_by_role("button", name="More").click()
        sheet = page.locator('section[data-state="phone-more-open"]')
        sheet.get_by_role("button", name="Spend limits").click()
        started = page.locator('section[data-state="phone-page-started"]')
        expect(started.get_by_role("heading", name="Spend limits")).to_be_visible()
        expect(started.get_by_label("Daily limit")).to_have_value("$400.00")
        expect(started.get_by_role("button", name="Save", exact=True)).to_be_visible()
        started.get_by_role("button", name="Back").click()
        expect(section.get_by_role("button", name="More")).to_be_focused()

    def test_statements_and_details_show_their_records(self):
        page, _ = self.open("phone-page-started")
        started = page.locator('section[data-state="phone-page-started"]')
        self.assertEqual(started.locator(".qa_item").count(), 3)
        for row in started.locator(".qa_item").all():
            self.assertGreaterEqual(row.bounding_box()["height"], 44)
        expect(started.get_by_role("button", name="Save", exact=True)).to_be_hidden()

    def test_a_desktop_action_opens_its_own_page_in_the_place_of_the_overview(self):
        for width in (640, 1280, 1920):
            with self.subTest(width=width):
                page, section = self.open("actions", width, 800)
                row = section.get_by_role("toolbar", name="Quick actions")
                section.get_by_role("button", name="Send money").click()
                expect(section.get_by_role("heading", level=1)).to_have_text("Send money")
                expect(section.get_by_label("To", exact=True)).to_be_focused()
                expect(section.get_by_role("button", name="Review", exact=True)).to_be_visible()
                expect(row).to_be_hidden()
                self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth - innerWidth"), 0)
                section.get_by_role("button", name="Back").click()
                expect(row).to_be_visible()
                expect(section.get_by_role("heading", level=1)).to_have_text("Good morning, Rosa")
                expect(section.get_by_role("button", name="Send money")).to_be_focused()

    def test_the_row_fits_again_when_the_window_narrows_on_the_page_of_an_action(self):
        page, section = self.open("actions", 1280, 800)
        section.get_by_role("button", name="Upload bill").click()
        page.set_viewport_size({"width": 480, "height": 800})
        section.get_by_role("button", name="Back").click()
        expect(section.get_by_role("button", name="Upload bill")).to_be_hidden()
        expect(section.get_by_role("button", name="More")).to_be_focused()

    def test_cancel_gives_the_focus_back_to_the_action_that_opened_the_form(self):
        page, section = self.open("actions", 1280, 800)
        section.get_by_role("button", name="Deposit").click()
        expect(section.get_by_role("button", name="Review", exact=True)).to_be_visible()
        section.get_by_role("button", name="Cancel").click()
        expect(section.get_by_role("button", name="Deposit")).to_be_focused()
        page, section = self.open("action-started", 1280, 800)
        section.get_by_role("button", name="Cancel").click()
        expect(section.get_by_role("button", name="Transfer")).to_be_focused()

    def test_cancel_gives_the_focus_to_more_when_the_action_sits_in_more(self):
        page, section = self.open("narrow", 1280, 800)
        section.get_by_role("button", name="More").click()
        section.get_by_role("menuitem", name="Transfer").click()
        expect(section.get_by_role("button", name="Review", exact=True)).to_be_visible()
        section.get_by_role("button", name="Cancel").click()
        expect(section.get_by_role("button", name="More")).to_be_focused()

    def test_the_focus_goes_to_the_action_when_the_window_widens_and_more_goes_away(self):
        for close in ("Back", "Cancel"):
            with self.subTest(close=close):
                page, section = self.open("actions", 480, 800)
                section.get_by_role("button", name="More").click()
                section.get_by_role("menuitem", name="Upload bill").click()
                page.set_viewport_size({"width": 1440, "height": 800})
                section.get_by_role("button", name=close).click()
                expect(section.get_by_role("button", name="More")).to_be_hidden()
                expect(section.get_by_role("button", name="Upload bill")).to_be_focused()

    def test_the_desktop_request_form_has_a_button_that_names_its_result(self):
        _, section = self.open("actions", 1280, 800)
        section.get_by_role("button", name="Request").click()
        expect(section.get_by_role("button", name="Send request", exact=True)).to_be_visible()


if __name__ == "__main__":
    unittest.main()
