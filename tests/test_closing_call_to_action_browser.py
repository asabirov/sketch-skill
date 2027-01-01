"""Browser checks of the centered, split and banner variations of closing-call-to-action.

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
FOLDER = ROOT / "patterns" / "marketing" / "closing-call-to-action"
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class ClosingCallToActionBrowserTest(unittest.TestCase):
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

    def test_the_setup_card_finishes_its_steps(self):
        _, section = self.open("sketch-split.html", "split-default")
        card = section.locator(".cta_setup")
        expect(card.locator("[data-status]")).to_have_text("Ready", timeout=5000)
        expect(card.locator(".cta_step[data-done]")).to_have_count(3)

    def test_the_setup_card_is_finished_at_once_with_reduced_motion(self):
        _, section = self.open("sketch-split.html", "split-default", reduced_motion="reduce")
        self.assertEqual(section.locator("[data-status]").text_content(), "Ready")

    def test_the_setup_card_reads_as_a_small_example(self):
        _, section = self.open("sketch-split.html", "split-long-text")
        card = section.get_by_role("img", name="Example of a workspace setup")
        expect(card).to_be_visible()
        expect(card.locator(".cta_example")).to_have_text("Example")
        size = "e => parseFloat(getComputedStyle(e).fontSize)"
        for step in card.locator(".cta_step").all():
            self.assertLess(step.evaluate(size), section.locator(".cta_checks li").first.evaluate(size))
        expect(card.locator("button, a, input")).to_have_count(0)

    def test_the_close_button_takes_the_band_away(self):
        for motion in ("no-preference", "reduce"):
            with self.subTest(motion=motion):
                page, section = self.open("sketch-banner.html", "banner-default", reduced_motion=motion)
                section.get_by_role("button", name="Dismiss").click()
                gone = page.locator('section[data-state="banner-dismissed"]')
                expect(gone).to_be_visible()
                expect(gone.locator(".cta_banner")).to_have_count(0)

    def test_the_narrow_band_is_360_px_wide_in_a_wide_window(self):
        _, section = self.open("sketch-banner.html", "banner-narrow")
        self.assertEqual(section.locator(".cta_banner").bounding_box()["width"], 360)

    def test_the_narrow_forms_fit_a_phone(self):
        for form in ("centered", "split", "banner"):
            with self.subTest(form=form):
                page, _ = self.open(f"sketch-{form}.html", f"{form}-narrow", width=390)
                self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth - innerWidth"), 0)


if __name__ == "__main__":
    unittest.main()
