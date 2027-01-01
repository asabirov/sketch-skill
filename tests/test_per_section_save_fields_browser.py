"""Browser checks of the fields-in-row variation of per-section-save-settings.

A change in a row saves by itself, and a toast names it.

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
FOLDER = ROOT / "patterns" / "settings" / "per-section-save-settings"
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class FieldsInRowBrowserTest(unittest.TestCase):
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

    def open(self, file, state, width=1280, reduced_motion="no-preference"):
        context = self.browser.new_context(viewport={"width": width, "height": 844}, reduced_motion=reduced_motion)
        self.addCleanup(context.close)
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        page.goto((FOLDER / file).as_uri() + f"#{state}")
        wait_for_geist(page)
        return page, page.locator(f'section[data-state="{state}"]')

    def test_a_changed_name_saves_and_a_toast_names_it(self):
        page, section = self.open("sketch-fields-in-row.html", "fields-in-row-default")
        name = section.get_by_label("Workspace name")
        name.fill("Birch")
        expect(section.locator(".fir_letter")).to_have_text("B")
        name.press("Tab")
        expect(page.locator(".sketch-toast")).to_contain_text("Workspace name updated.")

    def test_the_count_follows_the_company_context(self):
        _, section = self.open("sketch-fields-in-row.html", "fields-in-row-default")
        section.get_by_label("Company context", exact=True).and_(section.locator("textarea")).fill("Hello")
        expect(section.locator("[data-count]")).to_have_text("5/2,000")

    def test_the_error_belongs_to_the_address_field(self):
        _, section = self.open("sketch-fields-in-row.html", "fields-in-row-error")
        field = section.get_by_label("Workspace URL")
        expect(field).to_have_attribute("aria-invalid", "true")
        expect(field).to_have_accessible_description("Error: That address is taken. Choose another one. What you typed is kept.")


if __name__ == "__main__":
    unittest.main()
