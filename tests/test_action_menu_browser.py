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
SKETCH = (ROOT / "patterns" / "navigation" / "action-menu" / "sketch.html").as_uri()
LAYER = "section:not([hidden]) :is(.am_menu:not([hidden]), .am_sheet[open])"
BUTTON = "section:not([hidden]) .am_button"


class ActionMenuBrowserTest(unittest.TestCase):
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

    def open(self, options, motion):
        context = self.browser.new_context(**options, reduced_motion=motion, timezone_id="UTC")
        self.addCleanup(context.close)
        context.add_init_script(CLS_OBSERVER)
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        self.errors = []
        page.on("pageerror", lambda error: self.errors.append(str(error)))
        page.goto(f"{SKETCH}#closed")
        wait_for_geist(page)
        page.evaluate("window.um_cls = 0")
        return page

    def check(self, page, layer_box=None):
        facts = page.evaluate("""() => ({
            sideways: document.documentElement.scrollWidth > innerWidth,
            cls: window.um_cls,
            focus_in_layer: !!document.activeElement.closest('.am_menu:not([hidden]), .am_sheet[open]'),
        })""")
        self.assertFalse(facts["sideways"])
        self.assertLess(facts["cls"], 0.1)
        if layer_box:
            self.assertTrue(facts["focus_in_layer"])
            now = page.locator(LAYER).bounding_box()
            for key in ("x", "y"):
                self.assertLessEqual(abs(now[key] - layer_box[key]), 1, key)
        self.assertEqual(self.errors, [])

    def open_with_arrow_down(self, page):
        page.locator(BUTTON).focus()
        page.keyboard.press("ArrowDown")
        expect(page.locator(LAYER)).to_be_visible()
        box = page.locator(LAYER).bounding_box()
        self.check(page, box)
        return box

    def test_arrow_down_opens_and_enter_runs_the_marked_row_then_focus_returns(self):
        for label, options in screens(self.playwright.devices):
            with self.subTest(screen=label):
                page = self.open(options, "reduce")
                box = self.open_with_arrow_down(page)
                page.locator(f'{LAYER} .am_row[data-ran="Download brief"]').hover()
                expect(page.locator(f'{LAYER} .am_row[data-ran="Download brief"]')).to_be_focused()
                self.check(page, box)
                page.keyboard.press("Enter")
                expect(page.locator(".sketch-toast")).to_contain_text("Download brief (sample)")
                expect(page.locator(LAYER)).to_have_count(0)
                expect(page.locator(BUTTON)).to_be_focused()
                self.check(page)
                self.open_with_arrow_down(page)
                page.keyboard.press("Escape")
                expect(page.locator(LAYER)).to_have_count(0)
                expect(page.locator(BUTTON)).to_be_focused()
                self.check(page)

    def test_the_menu_opens_and_closes_on_the_named_kit_motions(self):
        page = self.open({"viewport": {"width": 844, "height": 390}}, "no-preference")
        page.locator(BUTTON).click()
        menu = page.locator(LAYER)
        expect(menu).to_be_visible()
        self.assertEqual(menu.evaluate("m => [getComputedStyle(m).animationName, getComputedStyle(m).animationDuration]"), ["sketch-motion-open", "0.14s"])
        closing = page.evaluate(f"""() => {{
            document.querySelector('{BUTTON}').click();
            return document.querySelector('{LAYER}').getAnimations()
                .filter(animation => !(animation instanceof CSSAnimation || animation instanceof CSSTransition))
                .map(animation => [animation.effect.getKeyframes().map(frame => frame.opacity), animation.effect.getTiming().duration]);
        }}""")
        self.assertEqual(closing, [[["1", "0"], 80]])
        expect(page.locator(LAYER)).to_have_count(0)
        self.check(page)


if __name__ == "__main__":
    unittest.main()
