import os
import pathlib
import re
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

    def test_the_settings_dialog_stays_inside_the_window(self):
        for width in SIZES:
            with self.subTest(width=width):
                page = self.open("card-settings", width)
                dialog = page.get_by_role("dialog", name="Key number settings")
                expect(dialog).to_be_visible()
                expect(dialog.get_by_role("radio", name="Medium")).to_be_focused()
                box = dialog.bounding_box()
                self.assertGreaterEqual(box["x"], 0)
                self.assertGreaterEqual(box["y"], 0)
                self.assertLessEqual(box["x"] + box["width"], width)
                self.assertLessEqual(box["y"] + box["height"], SIZES[width])
                self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), width)

    def test_the_settings_dialog_changes_the_size_and_the_filters_of_a_card(self):
        page = self.open("auto-edit", 1280)
        section = page.locator('section[data-state="auto-edit"]')
        section.get_by_role("button", name="Settings for Key number").click()
        dialog = page.get_by_role("dialog", name="Key number settings")
        dialog.get_by_text("Large").click()
        dialog.get_by_label("Region").select_option("North")
        dialog.get_by_role("button", name="Apply").click()
        expect(dialog).to_be_hidden()
        expect(section.get_by_role("button", name="Settings for Key number")).to_be_focused()
        card = section.get_by_role("group", name="Key number", exact=False)
        expect(card.get_by_text("North", exact=True)).to_be_visible()
        grid = section.locator("[data-grid]").bounding_box()
        self.assertAlmostEqual(card.bounding_box()["width"], grid["width"], delta=1)

    def test_the_remove_button_removes_a_card_at_once_with_no_undo_and_no_toast(self):
        page = self.open("auto-edit", 820)
        section = page.locator('section[data-state="auto-edit"]')
        section.get_by_role("button", name="Remove Progress").click()
        expect(section.get_by_role("group", name="Progress", exact=False)).to_have_count(0)
        expect(section.get_by_role("group", name="Chart, place 3 of 5")).to_be_visible()
        expect(section.get_by_role("button", name="Remove Chart")).to_be_focused()
        expect(section.get_by_role("button", name="Undo")).to_have_count(0)
        expect(section.get_by_role("status")).to_have_text("Progress removed. Saved (sample).")
        toast = section.locator("[data-toast]").bounding_box()
        self.assertLessEqual(toast["width"], 1)
        self.assertLessEqual(toast["height"], 1)

    def test_the_title_line_of_a_card_ends_with_settings_and_remove(self):
        for width in SIZES:
            with self.subTest(width=width):
                page = self.open("auto-edit", width)
                section = page.locator('section[data-state="auto-edit"]')
                expect(section.get_by_role("button", name=re.compile("^Move "))).to_have_count(0)
                card = section.get_by_role("group", name="Progress", exact=False)
                title = card.get_by_role("heading", name="Progress").bounding_box()
                settings = card.get_by_role("button", name="Settings for Progress").bounding_box()
                remove = card.get_by_role("button", name="Remove Progress").bounding_box()
                middle = title["y"] + title["height"] / 2
                for button in (settings, remove):
                    self.assertAlmostEqual(button["y"] + button["height"] / 2, middle, delta=1)
                    self.assertGreaterEqual(button["width"], 44)
                    self.assertGreaterEqual(button["height"], 44)
                self.assertGreater(settings["x"], title["x"] + title["width"])
                self.assertAlmostEqual(remove["x"], settings["x"] + settings["width"], delta=1)
                edge = card.bounding_box()
                self.assertLessEqual(remove["x"] + remove["width"], edge["x"] + edge["width"])

    def test_a_card_has_the_same_height_in_each_mode(self):
        page = self.open("grid", 1280)
        section = page.locator('section[data-state="grid"]')
        card = section.locator('[data-key="progress"]')
        height = card.bounding_box()["height"]
        section.get_by_role("button", name="Customize").click()
        expect(section.get_by_role("button", name="Remove Progress")).to_be_visible()
        self.assertAlmostEqual(card.bounding_box()["height"], height, delta=1)

    def test_the_keyboard_moves_a_card_and_shows_its_shortcuts(self):
        page = self.open("auto-edit", 390)
        section = page.locator('section[data-state="auto-edit"]')
        section.get_by_role("button", name="Remove Actions").focus()
        page.keyboard.press("Tab")
        expect(section.get_by_role("group", name="Progress, place 3 of 6")).to_be_focused()
        expect(section.get_by_role("status")).to_have_text("Alt + ↑ or Alt + ↓ moves this card.")
        expect(section.get_by_role("status")).to_be_visible()
        page.keyboard.press("Alt+ArrowUp")
        expect(section.get_by_role("group", name="Progress, place 2 of 6")).to_be_focused()
        expect(section.get_by_role("status")).to_have_text("Progress is now in place 2 of 6. Saved (sample).")

    def test_a_message_is_a_toast_and_no_band_lies_above_the_cards(self):
        for width in SIZES:
            with self.subTest(width=width):
                page = self.open("auto-edit", width)
                section = page.locator('section[data-state="auto-edit"]')
                head = section.get_by_role("heading", name="Home").locator("..").bounding_box()
                grid = section.locator("[data-grid]")
                top = grid.bounding_box()["y"]
                self.assertAlmostEqual(top - head["y"] - head["height"], 24, delta=1)
                section.get_by_role("button", name="Settings for Progress").click()
                page.get_by_role("dialog", name="Progress settings").get_by_role("button", name="Apply").click()
                expect(section.get_by_role("status")).to_have_text("Progress updated. Saved (sample).")
                self.assertAlmostEqual(grid.bounding_box()["y"], top, delta=1)
                toast = section.locator("[data-toast]").bounding_box()
                self.assertGreaterEqual(toast["x"], 0)
                self.assertLessEqual(toast["x"] + toast["width"], width)

    def test_the_library_loads_its_later_groups_near_the_end(self):
        to_the_end = "el => { el.scrollTop = el.scrollHeight; }"
        for width in (390, 1280):
            with self.subTest(width=width):
                page = self.open("auto-edit", width)
                section = page.locator('section[data-state="auto-edit"]')
                section.get_by_role("button", name="Add Card").first.click()
                dialog = page.get_by_role("dialog", name="Add cards")
                results = dialog.locator("[data-results]")
                expect(dialog.get_by_role("button", name="Add Table")).to_be_visible()
                expect(dialog.get_by_role("button", name="Add Trend")).to_be_hidden()
                expect(dialog.locator("[data-wait]:visible")).to_have_count(0)
                results.evaluate(to_the_end)
                expect(dialog.locator('[data-wait="2"] .sketch-skeleton').first).to_be_visible()
                expect(dialog.get_by_role("button", name="Add Trend")).to_be_visible()
                expect(dialog.locator('[data-wait="2"]')).to_be_hidden()
                results.evaluate(to_the_end)
                expect(dialog.get_by_role("button", name="Add Errors")).to_be_visible()
                expect(dialog).to_be_visible()
                dialog.get_by_role("button", name="Add Trend").click()
                dialog.get_by_role("button", name="Apply").click()
                expect(section.get_by_role("group", name="Trend, place 7 of 7")).to_be_visible()

    def test_a_check_keeps_the_library_open(self):
        page = self.open("auto-edit", 1280)
        section = page.locator('section[data-state="auto-edit"]')
        section.get_by_role("button", name="Add Card").first.click()
        dialog = page.get_by_role("dialog", name="Add cards")
        expect(dialog.get_by_role("searchbox")).to_have_count(0)
        expect(dialog.get_by_role("button", name="Remove Key number")).to_be_focused()
        dialog.get_by_role("button", name="Remove Count").click()
        expect(dialog.get_by_role("button", name="Add Count")).to_have_attribute("aria-pressed", "false")
        expect(dialog).to_be_visible()
        dialog.get_by_role("button", name="Add Table").click()
        expect(dialog.get_by_role("button", name="Remove Table")).to_have_attribute("aria-pressed", "true")
        expect(dialog).to_be_visible()
        expect(section.get_by_role("group", name="Count", exact=False)).to_be_visible()
        dialog.get_by_role("button", name="Apply").click()
        expect(dialog).to_be_hidden()
        expect(section.get_by_role("group", name="Count", exact=False)).to_have_count(0)
        expect(section.get_by_role("group", name="Table, place 6 of 6")).to_be_visible()

    def test_the_card_title_is_a_link_to_the_detail_page_only_outside_edit_mode(self):
        page = self.open("auto-edit", 1280)
        expect(page.locator('section[data-state="auto-edit"]').get_by_role("link", name="Key number")).to_have_count(0)
        page = self.open("grid", 1280)
        section = page.locator('section[data-state="grid"]')
        expect(section.get_by_role("link", name="Count")).to_have_count(0)
        for side in ("width", "height"):
            target = section.get_by_role("link", name="List").evaluate(f"el => parseFloat(getComputedStyle(el, '::after').{side})")
            self.assertGreaterEqual(target, 44)
        link = section.get_by_role("link", name="Key number")
        link.click()
        expect(page.locator('section[data-state="detail"]')).to_be_visible()

    def test_the_add_button_of_the_header_opens_the_library(self):
        page = self.open("auto-edit", 1280)
        page.locator('section[data-state="auto-edit"]').get_by_role("button", name="Add Card").first.click()
        expect(page.get_by_role("dialog", name="Add cards")).to_be_visible()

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
                grab = box["x"] + box["width"] / 2
                page.mouse.move(grab, box["y"] + 12)
                page.mouse.down()
                page.mouse.move(grab + 16, box["y"] + 42)
                moved = card.evaluate("el => { const m = new DOMMatrix(getComputedStyle(el).transform); return {e: m.e, f: m.f}; }")
                page.mouse.up()
                self.assertAlmostEqual(moved["e"], 16, delta=1)
                self.assertAlmostEqual(moved["f"], 30, delta=1)
