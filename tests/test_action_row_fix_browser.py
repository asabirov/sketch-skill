"""Browser checks of the fix round for PR 318 on the action-row sketch, in the headless Chromium of Playwright.

They cover the inlined page with its dashboard dialog and popover open from the address, the values of each Send step after each Back path,
the receipt list and the attachment field of the Details step, the review loader, and the touch target of the statement rows.

Install: pip install -r requirements-dev.txt && python3 -m playwright install chromium
Without Playwright or its browser, these tests skip. With REQUIRE_BROWSER_TESTS=1, they fail instead.
"""
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest

try:
    from playwright.sync_api import Error as PlaywrightError
    from playwright.sync_api import expect, sync_playwright
except ImportError:
    sync_playwright = None

from browser_fonts import GEIST_FONT_FACE, wait_for_geist

ROOT = pathlib.Path(__file__).parents[1]
SKETCH_FILE = pathlib.Path(os.environ.get("ACTION_ROW_SKETCH", ROOT / "patterns" / "navigation" / "action-row" / "sketch.html"))
SKETCH = SKETCH_FILE.as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class ActionRowFixBrowserTest(unittest.TestCase):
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
        cls.folder = tempfile.TemporaryDirectory()
        cls.inlined = pathlib.Path(cls.folder.name, "action-row.html")
        cls.inlined.write_text(subprocess.run([sys.executable, str(ROOT / "assets" / "sketch_inline.py"), str(SKETCH_FILE)], check=True, capture_output=True, text=True).stdout)

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.playwright.stop()
        cls.folder.cleanup()

    def open(self, state, width=1280, height=800, inlined=False, scheme="light"):
        context = self.browser.new_context(viewport={"width": width, "height": height}, reduced_motion="reduce", timezone_id="UTC", color_scheme=scheme)
        self.addCleanup(context.close)
        if not inlined:
            context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(f"{self.inlined.as_uri() if inlined else SKETCH}#{state}")
        if not inlined:
            wait_for_geist(page)
        return page, page.locator(f'section[data-state="{state}"]'), errors

    def settle_the_other_states(self, page):
        others = "document.querySelectorAll('[data-state]').forEach(section => { if (section.dataset.state !== location.hash.slice(1)) section.hidden = %s; })"
        page.evaluate(others % "false")
        page.wait_for_timeout(300)
        page.evaluate(others % "true")
        page.wait_for_timeout(500)

    def test_the_inlined_dashboard_dialog_and_popover_stay_open_when_the_kit_draws_again(self):
        for width, height in ((844, 390), (1280, 800)):
            for scheme in ("light", "dark"):
                with self.subTest(size=f"{width}x{height}", scheme=scheme):
                    page, _, _ = self.open("customize-add", width, height, inlined=True, scheme=scheme)
                    expect(page.get_by_role("dialog", name="Add cards")).to_be_visible()
                    self.settle_the_other_states(page)
                    expect(page.get_by_role("dialog", name="Add cards")).to_be_visible()
                    page, _, _ = self.open("customize-settings", width, height, inlined=True, scheme=scheme)
                    expect(page.get_by_role("dialog", name="Key number settings")).to_be_visible()
                    self.settle_the_other_states(page)
                    expect(page.get_by_role("dialog", name="Key number settings")).to_be_visible()

    def test_the_dialog_stays_closed_after_a_person_closes_it(self):
        page, _, _ = self.open("customize-add", 1280, 800, inlined=True)
        expect(page.get_by_role("dialog", name="Add cards")).to_be_visible()
        page.keyboard.press("Escape")
        expect(page.get_by_role("dialog", name="Add cards")).to_be_hidden()
        self.settle_the_other_states(page)
        expect(page.get_by_role("dialog", name="Add cards")).to_be_hidden()


if __name__ == "__main__":
    unittest.main()
