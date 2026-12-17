import os
import pathlib
import unittest

try:
    from playwright.sync_api import Error as PlaywrightError
    from playwright.sync_api import expect, sync_playwright
except ImportError:
    sync_playwright = None

ROOT = pathlib.Path(__file__).parents[1]
SKETCH = (ROOT / "patterns" / "analytics" / "dashboard-grid" / "sketch.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"
SIZES = {390: 844, 820: 1180, 1280: 800}
NEXT_FRAMES = "new Promise(done => requestAnimationFrame(() => requestAnimationFrame(done)))"


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class DashboardGridBrowserTest(unittest.TestCase):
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

    def open(self, state, width):
        context = self.browser.new_context(viewport={"width": width, "height": SIZES[width]})
        self.addCleanup(context.close)
        page = context.new_page()
        page.goto(f"{SKETCH}#{state}")
        expect(page.locator(f'section[data-state="{state}"]')).to_be_visible()
        page.evaluate(NEXT_FRAMES)
        return page

    def assert_menu_beside_button(self, page):
        section = page.locator('section[data-state="card-settings"]')
        button = section.get_by_role("button", name="Settings for Key number")
        menu = page.get_by_role("menu", name="Key number settings")
        expect(menu).to_have_count(1)
        expect(menu).to_be_visible()
        expect(button).to_have_attribute("aria-expanded", "true")
        menu_box, button_box = menu.bounding_box(), button.bounding_box()
        self.assertAlmostEqual(menu_box["y"], button_box["y"] + button_box["height"] + 8, delta=1)
        self.assertAlmostEqual(menu_box["x"] + menu_box["width"], button_box["x"] + button_box["width"], delta=1)

    def test_the_settings_menu_stays_beside_its_button_while_the_window_resizes(self):
        page = self.open("card-settings", 1280)
        for width in (820, 390, 1280):
            with self.subTest(width=width):
                page.set_viewport_size({"width": width, "height": SIZES[width]})
                page.evaluate(NEXT_FRAMES)
                self.assert_menu_beside_button(page)

    def test_the_settings_menu_opens_again_after_a_resize(self):
        page = self.open("card-settings", 820)
        page.evaluate("location.hash = 'grid'")
        expect(page.locator('section[data-state="grid"]')).to_be_visible()
        page.set_viewport_size({"width": 1280, "height": 800})
        page.evaluate(NEXT_FRAMES)
        page.evaluate("location.hash = 'card-settings'")
        page.evaluate(NEXT_FRAMES)
        self.assert_menu_beside_button(page)

    def test_a_drag_moves_the_card_after_a_layout_motion(self):
        for width in SIZES:
            with self.subTest(width=width):
                page = self.open("auto-edit", width)
                section = page.locator('section[data-state="auto-edit"]')
                card = section.get_by_role("group", name="Progress", exact=False)
                card.focus()
                page.keyboard.press("Alt+ArrowUp")
                expect(section.get_by_role("group", name="Progress, place 2 of 6")).to_be_focused()
                page.evaluate("Promise.all(document.getAnimations().map(animation => animation.finished))")
                box = card.bounding_box()
                page.mouse.move(box["x"] + 24, box["y"] + 12)
                page.mouse.down()
                page.mouse.move(box["x"] + 40, box["y"] + 42)
                moved = card.evaluate("el => { const m = new DOMMatrix(getComputedStyle(el).transform); return {e: m.e, f: m.f}; }")
                page.mouse.up()
                self.assertAlmostEqual(moved["e"], 16, delta=1)
                self.assertAlmostEqual(moved["f"], 30, delta=1)
