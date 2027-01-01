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
        for state in ("phone-actions", "phone-more-open", "phone-action-started"):
            for width in (320, 390, 430):
                with self.subTest(state=state, width=width):
                    page, _ = self.open(state, width, 640)
                    self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), width)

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

    def test_a_tap_opens_the_screen_of_the_job_and_back_returns(self):
        page, section = self.open("phone-actions")
        section.get_by_role("button", name="Request").click()
        started = page.locator('section[data-state="phone-action-started"]')
        expect(started.get_by_role("heading", name="Request money")).to_be_visible()
        expect(started.get_by_label("From")).to_be_visible()
        started.get_by_role("button", name="Back").click()
        expect(section).to_be_visible()
        expect(section.get_by_role("button", name="Request")).to_be_focused()

    def test_a_job_of_the_sheet_that_opens_a_page_shows_no_form(self):
        page, section = self.open("phone-actions")
        section.get_by_role("button", name="More").click()
        page.locator('section[data-state="phone-more-open"]').get_by_role("button", name="Spend limits").click()
        started = page.locator('section[data-state="phone-action-started"]')
        expect(started.get_by_role("heading", name="Spend limits")).to_be_visible()
        expect(started.get_by_text("opens its own page")).to_be_visible()
        expect(started.get_by_role("button", name="Continue")).to_be_hidden()


if __name__ == "__main__":
    unittest.main()
