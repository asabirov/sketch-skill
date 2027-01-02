"""Browser checks of the header of the large-title-bar sketch, in the headless Chromium of Playwright.

The page icon sits in the bar, next to Back. The large title and the list start on one left line,
with a short name and with a long name, at 320, 390 and 430 px. The frame shows no scrollbar.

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
SKETCH = pathlib.Path(os.environ.get("LARGE_TITLE_BAR_SKETCH", ROOT / "patterns" / "navigation" / "large-title-bar" / "sketch.html")).as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"
WIDTHS = (320, 390, 430)


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class LargeTitleBarHeaderTest(unittest.TestCase):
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
        context = self.browser.new_context(
            viewport={"width": width, "height": 568 if width == 320 else 844}, reduced_motion="reduce", timezone_id="UTC"
        )
        self.addCleanup(context.close)
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        page.goto(f"{SKETCH}#{state}")
        wait_for_geist(page)
        section = page.locator(f'section[data-state="{state}"]')
        expect(section).to_be_visible()
        return page, section

    def test_title_and_list_start_on_one_left_line(self):
        for state in ("large", "long-title"):
            for width in WIDTHS:
                with self.subTest(state=state, width=width):
                    _, section = self.open(state, width)
                    title = section.locator(".large-title").bounding_box()
                    row = section.locator(".row-words b").first.bounding_box()
                    self.assertEqual(round(title["x"]), 16)
                    self.assertEqual(round(row["x"]), 16)

    def test_the_bar_holds_back_the_icon_and_more_and_the_title_sits_under_it(self):
        for state in ("large", "long-title"):
            for width in WIDTHS:
                with self.subTest(state=state, width=width):
                    page, section = self.open(state, width)
                    bar = page.locator(".title-bar").bounding_box()
                    back = page.get_by_role("button", name="Back").bounding_box()
                    more = page.get_by_role("button", name="More").bounding_box()
                    icon = page.locator(".small-title > svg").bounding_box()
                    title = section.locator(".large-title").bounding_box()
                    self.assertEqual(section.locator(".title-block svg").count(), 0)
                    self.assertGreaterEqual(icon["x"], back["x"] + back["width"])
                    self.assertLessEqual(icon["x"] + icon["width"], more["x"])
                    self.assertGreaterEqual(icon["height"], 24)
                    self.assertLessEqual(bar["height"], 52)
                    self.assertLessEqual(title["y"] - (bar["y"] + bar["height"]), 8)

    def test_the_icon_keeps_its_place_when_the_name_comes(self):
        page, _ = self.open("large", 390)
        at_rest = page.locator(".small-title > svg").bounding_box()
        expect(page.locator(".small-fade")).to_have_css("opacity", "0")
        page, _ = self.open("collapsed", 390)
        expect(page.locator(".small-fade")).to_have_css("opacity", "1")
        self.assertEqual(page.locator(".small-title > svg").bounding_box(), at_rest)

    def test_the_frame_shows_no_scrollbar(self):
        for state in ("large", "collapsed", "long-title"):
            for width in WIDTHS:
                with self.subTest(state=state, width=width):
                    page, section = self.open(state, width)
                    scroller = section.locator(".page-scroll")
                    self.assertEqual(scroller.evaluate("node => node.offsetWidth - node.clientWidth"), 0)
                    self.assertEqual(scroller.evaluate("node => getComputedStyle(node).scrollbarWidth"), "none")
                    self.assertEqual(scroller.evaluate("node => getComputedStyle(node, '::-webkit-scrollbar').display"), "none")
                    before = scroller.evaluate("node => node.scrollTop")
                    scroller.hover()
                    page.mouse.wheel(0, 120)
                    page.wait_for_function("([node, top]) => node.scrollTop > top", arg=[scroller.element_handle(), before])

    def test_long_name_wraps_to_3_lines_and_does_not_scroll_sideways(self):
        for width in WIDTHS:
            with self.subTest(width=width):
                page, section = self.open("long-title", width)
                lines = section.locator(".large-title").evaluate("node => Math.round(node.scrollHeight / parseFloat(getComputedStyle(node).lineHeight))")
                self.assertEqual(lines, 3)
                self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), width)

    def test_a_name_of_more_than_4_lines_is_cut(self):
        page, section = self.open("long-title", 320)
        section.locator(".large-title").evaluate("node => { node.textContent = 'Recipes for a week of dinners with what is in the house and for the next week of lunches too, with no shopping at all'; }")
        lines = section.locator(".large-title").evaluate("node => Math.round(node.clientHeight / parseFloat(getComputedStyle(node).lineHeight))")
        self.assertEqual(lines, 4)
        self.assertTrue(section.locator(".large-title").evaluate("node => node.scrollHeight > node.clientHeight"))

    def test_the_name_keeps_one_line_and_the_bar_buttons_keep_44_px(self):
        for state in ("collapsed", "long-title-collapsed"):
            for width in WIDTHS:
                with self.subTest(state=state, width=width):
                    page, _ = self.open(state, width)
                    expect(page.locator(".small-fade")).to_have_css("opacity", "1")
                    box = page.locator(".small-title").bounding_box()
                    name = page.locator(".small-name")
                    self.assertLess(name.bounding_box()["height"], 30)
                    for label in ("Back", "More"):
                        button = page.get_by_role("button", name=label).bounding_box()
                        self.assertGreaterEqual(button["width"], 44)
                        self.assertGreaterEqual(button["height"], 44)
                        self.assertFalse(button["x"] < box["x"] + box["width"] and button["x"] + button["width"] > box["x"])
                    self.assertTrue(name.evaluate("node => getComputedStyle(node).textOverflow === 'ellipsis'"))

    def test_the_name_shows_only_when_the_large_title_is_under_the_bar(self):
        page, _ = self.open("large", 390)
        expect(page.locator(".small-fade")).to_have_css("opacity", "0")
        page, _ = self.open("long-title", 390)
        expect(page.locator(".small-fade")).to_have_css("opacity", "0")
        page, _ = self.open("long-title-collapsed", 390)
        expect(page.locator(".small-fade")).to_have_css("opacity", "1")

    def test_a_scroll_shows_the_name_and_a_scroll_back_hides_it(self):
        for state in ("large", "long-title"):
            for width in WIDTHS:
                with self.subTest(state=state, width=width):
                    page, section = self.open(state, width)
                    icon = page.locator(".small-title > svg")
                    fade = page.locator(".small-fade")
                    at_rest = icon.bounding_box()
                    expect(fade).to_have_css("opacity", "0")
                    section.locator(".page-scroll").hover()
                    page.mouse.wheel(0, 300)
                    expect(fade).to_have_css("opacity", "1")
                    self.assertEqual(icon.bounding_box(), at_rest)
                    page.mouse.wheel(0, -300)
                    expect(fade).to_have_css("opacity", "0")
                    self.assertEqual(icon.bounding_box(), at_rest)

    def test_the_clear_mark_has_a_target_of_44_px(self):
        page, _ = self.open("results", 390)
        box = page.get_by_role("button", name="Clear the search").bounding_box()
        self.assertGreaterEqual(box["width"], 44)
        self.assertGreaterEqual(box["height"], 44)

    def test_the_search_is_the_window_of_global_search_inside_the_frame(self):
        for width in WIDTHS:
            with self.subTest(width=width):
                page, _ = self.open("search", width)
                window = page.locator(".search_window[open]")
                expect(window).to_be_visible()
                box = window.bounding_box()
                self.assertLessEqual(box["x"] + box["width"], width)
                self.assertGreaterEqual(box["x"], 0)
                self.assertEqual(page.locator(".search_window[open] .sketch-chip").count(), 3)
        page, _ = self.open("search", 1280)
        box = page.locator(".search_window[open]").bounding_box()
        self.assertLessEqual(box["width"], 430)

    def test_search_in_the_text_closes_the_window_and_shows_its_message_above_the_page(self):
        for state in ("results", "no-result"):
            with self.subTest(state=state):
                page, _ = self.open(state, 390)
                page.locator(".search_window[open] [data-leaves]:visible, .search_window[open] [data-sketch-toast]:visible").first.click()
                expect(page.locator(".search_window[open]")).to_have_count(0)
                toast = page.locator(".sketch-toast")
                expect(toast).to_be_visible()
                expect(toast).to_contain_text("The full search opens in the built app")
                box = toast.bounding_box()
                on_top = page.evaluate(
                    "([x, y]) => Boolean(document.elementFromPoint(x, y)?.closest('.sketch-toast'))",
                    [box["x"] + box["width"] / 2, box["y"] + box["height"] / 2],
                )
                self.assertTrue(on_top)
                self.assertEqual(page.evaluate("getComputedStyle(document.querySelector('.sketch-toast')).filter"), "none")

    def test_escape_in_the_search_puts_the_focus_on_the_page_not_on_the_body(self):
        page, _ = self.open("search", 390)
        page.keyboard.press("Escape")
        expect(page.locator("section[data-state=large]")).to_be_visible()
        self.assertNotEqual(page.evaluate("document.activeElement.tagName"), "BODY")

    def test_the_rows_of_the_search_stay_inside_the_window_at_320_px(self):
        for state in ("search", "results", "no-result"):
            with self.subTest(state=state):
                page, _ = self.open(state, 320)
                inside = page.evaluate(
                    """() => {
                        const window_box = document.querySelector('.search_window[open]').getBoundingClientRect();
                        return [...document.querySelectorAll('.search_window[open] .search_row')]
                            .filter(row => row.getClientRects().length)
                            .every(row => row.getBoundingClientRect().right <= window_box.right - 8 + 0.5 && row.scrollWidth <= row.clientWidth + 1);
                    }"""
                )
                self.assertTrue(inside)

    def test_the_kind_of_a_result_shows_whole_and_the_long_name_gives_way_at_320_px(self):
        page, _ = self.open("results", 320)
        cut = page.evaluate(
            """() => [...document.querySelectorAll('.search_window[open] .search_row > .sketch-muted')]
                .filter(note => note.getClientRects().length && note.scrollWidth > note.clientWidth + 0.5)
                .map(note => note.textContent)"""
        )
        self.assertEqual(cut, [])
        long_row = page.locator('.search_window[open] .search_row[data-name^="Carrot and ginger"]')
        expect(long_row.locator(".sketch-muted")).to_have_text("Recipe")

    def test_more_and_the_small_name_open_the_sheet_of_the_action_menu(self):
        page, _ = self.open("large", 390)
        page.get_by_role("button", name="More", exact=True).click()
        sheet = page.get_by_role("dialog", name="Page actions")
        expect(sheet).to_be_visible()
        self.assertEqual(sheet.locator(".am_row").count(), 3)
        page.keyboard.press("Escape")
        expect(sheet).to_be_hidden()
        expect(page.get_by_role("button", name="More", exact=True)).to_be_focused()
        page, _ = self.open("collapsed", 390)
        page.get_by_role("button", name="Page actions").click()
        expect(page.get_by_role("dialog", name="Page actions")).to_be_visible()

    def test_the_small_name_takes_no_focus_while_the_large_title_shows(self):
        page, _ = self.open("large", 390)
        expect(page.locator("button.small-fade")).to_have_js_property("inert", True)
        page, _ = self.open("collapsed", 390)
        expect(page.locator("button.small-fade")).to_have_js_property("inert", False)


if __name__ == "__main__":
    unittest.main()
