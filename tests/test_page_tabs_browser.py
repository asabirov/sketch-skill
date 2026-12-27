"""Browser checks of the page tabs of the app frame and of the work panel of the template.

Round 1 of PR 246: the keys of the strip, the parts that a fold keeps, the focus after an
open, the size of each close button and the one shared strip.
Round 2: the page column of an off or closed work panel below 1000 px, and the public face of the strip.

Install: pip install -r requirements-dev.txt && python3 -m playwright install chromium
Without Playwright or its browser, these tests skip. With REQUIRE_BROWSER_TESTS=1, they fail instead.
"""
import os
import pathlib
import unittest

try:
    from playwright.sync_api import Error as PlaywrightError
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None

ROOT = pathlib.Path(__file__).parents[1]
FRAME = ROOT / "patterns" / "layouts" / "app-frame"
FRAMES = {
    "side-list-and-top-bar": FRAME / "sketch.html",
    "side-list": FRAME / "sketch-side-list.html",
    "top-bar": FRAME / "sketch-top-bar.html",
}
TEMPLATE = (ROOT / "templates" / "layouts" / "app-with-work-panel" / "sketch.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"
SIZES = ((390, 844), (820, 1180), (1280, 800), (1920, 1080))
ACTIVE_LABEL = "document.activeElement.getAttribute('aria-label')"


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class PageTabsBrowserTest(unittest.TestCase):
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

    def open(self, url, width, height, theme="light"):
        context = self.browser.new_context(viewport={"width": width, "height": height}, color_scheme=theme)
        self.addCleanup(context.close)
        page = context.new_page()
        page.goto(url)
        page.reload()
        page.wait_for_function("() => window.sketch && window.sketch.strip")
        return page

    def focused_page(self, page):
        return page.evaluate("document.activeElement.dataset.page")

    def test_the_keys_move_along_the_page_tabs_of_each_app_frame_sketch(self):
        for variation, path in FRAMES.items():
            for width, height, theme in ((390, 844, "light"), (1280, 800, "dark")):
                with self.subTest(variation=variation, width=width, theme=theme):
                    state = f"{variation}-section-selected"
                    page = self.open(f"{path.as_uri()}#{state}", width, height, theme)
                    tabs = page.locator(f'[data-state="{state}"] [role="tab"]')
                    pages = [tabs.nth(at).get_attribute("data-page") for at in range(tabs.count())]
                    tabs.locator("xpath=self::*[@aria-selected='true']").focus()
                    start = pages.index(self.focused_page(page))
                    page.keyboard.press("ArrowRight")
                    self.assertEqual(self.focused_page(page), pages[(start + 1) % len(pages)])
                    self.assertEqual(tabs.nth((start + 1) % len(pages)).get_attribute("aria-selected"), "true")
                    page.keyboard.press("End")
                    self.assertEqual(self.focused_page(page), pages[-1])
                    page.keyboard.press("Home")
                    self.assertEqual(self.focused_page(page), pages[0])
                    page.keyboard.press("ArrowLeft")
                    self.assertEqual(self.focused_page(page), pages[-1])
                    page.keyboard.press("Delete")
                    self.assertEqual(page.locator(".sketch-toast:not([hidden])").count(), 1)

    def test_a_fold_and_an_open_keep_each_optional_part(self):
        for width, height, theme, state in (
            (1280, 800, "light", "page-tabs-off"),
            (1920, 1080, "dark", "work-panel-no-tabs"),
            (1280, 800, "dark", "work-panel-closed"),
        ):
            with self.subTest(state=state):
                page = self.open(f"{TEMPLATE}#{state}", width, height, theme)
                section = page.locator(f'[data-state="{state}"]')
                parts = lambda: section.evaluate("""s => [!!s.querySelector('[data-pages]'), !!s.querySelector('.work_head .sketch-strip')]""")
                before = parts()
                if section.locator(".work_panel").is_visible():
                    section.locator("[data-fold]").click()
                    self.assertFalse(section.locator(".work_panel").is_visible())
                    self.assertEqual(parts(), before)
                    self.assertEqual(page.evaluate(ACTIVE_LABEL), "Open the work panel")
                section.locator(".app_work_open").click()
                self.assertTrue(section.locator(".work_panel").is_visible())
                self.assertEqual(parts(), before)
                self.assertEqual(page.evaluate(ACTIVE_LABEL), "Fold the work panel")
                self.assertEqual(page.evaluate("location.hash"), f"#{state}")

    def test_an_open_on_a_narrow_screen_moves_the_focus_and_escape_closes(self):
        for width, height in ((390, 844), (820, 1180)):
            for theme in ("light", "dark"):
                with self.subTest(width=width, theme=theme):
                    page = self.open(f"{TEMPLATE}#work-panel-closed", width, height, theme)
                    page.locator('[data-state="work-panel-closed"] .app_work_open').click()
                    self.assertEqual(page.evaluate(ACTIVE_LABEL), "Close the work panel")
                    page.keyboard.press("Escape")
                    self.assertFalse(page.evaluate("document.querySelector('[data-state=\"work-panel-closed\"] .app_frame').classList.contains('work_open')"))

    def test_each_close_button_of_a_tab_is_44_px_and_clear_of_its_name(self):
        pages = [(f"{path.as_uri()}#{variation}-section-selected", f"{variation}-section-selected") for variation, path in FRAMES.items()]
        pages.append((f"{TEMPLATE}#page", "page"))
        for url, state in pages:
            for width, height in SIZES:
                with self.subTest(state=state, width=width):
                    page = self.open(url, width, height)
                    boxes = page.evaluate(f"""() => [...document.querySelectorAll('[data-state="{state}"] .sketch-strip-tab')]
                        .filter(tab => tab.getClientRects().length).map(tab => {{
                            tab.classList.add('sketch-strip-hover');
                            const close = tab.querySelector('.sketch-strip-close').getBoundingClientRect();
                            const label = tab.querySelector('.sketch-strip-label').getBoundingClientRect();
                            return {{ width: close.width, height: close.height, clear: label.right <= close.left + 0.5 }};
                        }})""")
                    self.assertTrue(boxes)
                    for box in boxes:
                        self.assertGreaterEqual(box["width"], 44)
                        self.assertGreaterEqual(box["height"], 44)
                        self.assertTrue(box["clear"])

    def test_the_page_column_fills_the_window_below_1000_px_with_the_work_panel_off_or_closed(self):
        for state in ("page-only", "work-panel-closed"):
            for theme in ("light", "dark"):
                with self.subTest(state=state, theme=theme):
                    page = self.open(f"{TEMPLATE}#{state}", 1280, 800, theme)
                    frame = f'[data-state="{state}"] .app_frame'
                    columns = lambda: page.evaluate(f"""() => {{
                        const frame = document.querySelector('{frame}');
                        const list = frame.querySelector('.side_list').getBoundingClientRect();
                        const column = frame.querySelector('.app_page').getBoundingClientRect();
                        return {{ list: list.right, left: column.left, right: column.right, width: innerWidth }};
                    }}""")
                    wide = columns()
                    self.assertGreater(wide["left"], 200)
                    self.assertAlmostEqual(wide["right"], wide["width"], delta=1)
                    for width, height in ((820, 1180), (390, 844), (999, 800), (1280, 800)):
                        page.set_viewport_size({"width": width, "height": height})
                        now = columns()
                        if width < 1000:
                            self.assertEqual(now["left"], 0)
                        self.assertAlmostEqual(now["right"], now["width"], delta=1)
                    page.set_viewport_size({"width": 390, "height": 844})
                    page.reload()
                    page.wait_for_function("() => window.sketch && window.sketch.strip")
                    narrow = columns()
                    self.assertEqual(narrow["left"], 0)
                    self.assertAlmostEqual(narrow["right"], narrow["width"], delta=1)

    def test_the_strip_gives_out_only_its_selection(self):
        page = self.open(f"{TEMPLATE}#page", 1280, 800)
        self.assertEqual(page.evaluate("Object.keys(window.sketch.strip)"), ["select"])


if __name__ == "__main__":
    unittest.main()
