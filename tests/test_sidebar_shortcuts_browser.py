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
SKETCH = (ROOT / "patterns" / "navigation" / "sidebar-shortcuts" / "sketch.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class SidebarShortcutsBrowserTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sync_playwright is None:
            skip_or_fail("the playwright package is not installed. Run: python3 -m pip install playwright")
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

    def page(self, width=1280):
        context = self.browser.new_context(viewport={"width": width, "height": 800}, timezone_id="UTC", reduced_motion="reduce")
        self.addCleanup(context.close)
        context.add_init_script(GEIST_FONT_FACE)
        return context.new_page()

    def test_a_click_on_edit_shortcuts_moves_focus_into_the_dialog(self):
        page = self.page()
        page.goto(SKETCH)
        wait_for_geist(page)
        expect(page.locator('section[data-state="list"]')).to_be_visible()
        page.get_by_role("button", name="Edit shortcuts", exact=True).click()
        dialog = page.locator('dialog[data-open]')
        expect(dialog).to_be_visible()
        expect(dialog.locator("button:not(:disabled)").first).to_be_focused()

    def test_a_review_link_to_the_editor_does_not_move_focus(self):
        page = self.page()
        page.goto(f"{SKETCH}#editor")
        wait_for_geist(page)
        expect(page.locator('section[data-state="editor"]')).to_be_visible()
        expect(page.locator('dialog[data-open]')).to_be_visible()
        self.assertTrue(page.evaluate("() => !document.activeElement.closest('dialog[data-open]')"))


if __name__ == "__main__":
    unittest.main()
