import os
import pathlib
import re
import unittest


def parse_float(value):
    return float(value.replace("px", ""))

try:
    from playwright.sync_api import Error as PlaywrightError
    from playwright.sync_api import expect, sync_playwright
except ImportError:
    sync_playwright = None

from design_evidence import SIZES as EVIDENCE_SIZES, assert_design, capture_hover_pressed

ROOT = pathlib.Path(__file__).parents[1]
SKETCH = (ROOT / "patterns" / "analytics" / "dashboard-grid" / "sketch.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"
SIZES = {390: 844, 820: 1180, 1280: 800}
EVIDENCE_STATES = (
    "grid", "tablet", "phone", "loading", "error", "partial-error", "auto-edit",
    "card-settings", "card-resized", "card-filtered", "card-removed", "add-dialog",
    "add-loading", "card-added", "auto-done", "detail",
)
NEXT_FRAMES = "new Promise(done => requestAnimationFrame(() => requestAnimationFrame(done)))"
DEVICES = {"phone, touch": (390, "touch"), "tablet, touch": (820, "touch"), "tablet, pen": (820, "pen"), "desktop, mouse": (1280, "mouse")}
ORDER = "section => [...section.querySelectorAll('[data-grid] [data-key]')].map(card => card.dataset.key)"
BEFORE_SLOT = "section => section.querySelector('[data-slot]').previousElementSibling.dataset.key"
MOTION_END = "card => Promise.all(card.getAnimations({subtree: true}).map(motion => motion.finished)).then(() => true)"
LOOK = """card => {
    const shadow = getComputedStyle(card.querySelector(':scope > .sketch-outline')).filter;
    return {scale: getComputedStyle(card).scale, shadow: shadow.match(/\\S+ \\S+ \\S+(?=\\)$)/)[0], width: card.getBoundingClientRect().width};
}"""
REST = {"scale": "none", "shadow": "0px 2px 3px"}
WATCH_MOTIONS = """() => {
    window.motions = [];
    for (const type of ['transitionrun', 'animationstart']) addEventListener(type, event => motions.push(event.propertyName || event.animationName), true);
}"""


class Pointer:
    """One pointer of a real input pipeline: a finger, a pen or a mouse."""

    def __init__(self, page, kind):
        self.page, self.kind, self.at = page, kind, (0, 0)
        self.cdp = page.context.new_cdp_session(page)

    def send(self, event, x, y, buttons=0):
        if self.kind == "touch":
            points = [] if event == "touchEnd" else [{"x": x, "y": y}]
            self.cdp.send("Input.dispatchTouchEvent", {"type": event, "touchPoints": points})
        else:
            self.cdp.send("Input.dispatchMouseEvent", {"type": event, "x": x, "y": y, "button": "left", "buttons": buttons, "clickCount": 1, "pointerType": self.kind})

    def down(self, x, y):
        self.at = (x, y)
        if self.kind == "touch":
            self.send("touchStart", x, y)
        else:
            self.send("mouseMoved", x, y)
            self.send("mousePressed", x, y, 1)

    def move(self, x, y, steps=10):
        from_x, from_y = self.at
        for step in range(1, steps + 1):
            at = (from_x + (x - from_x) * step / steps, from_y + (y - from_y) * step / steps)
            self.send("touchMove" if self.kind == "touch" else "mouseMoved", *at, 1)
            self.page.evaluate(NEXT_FRAMES)
        self.at = (x, y)

    def up(self):
        self.send("touchEnd" if self.kind == "touch" else "mouseReleased", *self.at)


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

    def open_device(self, state, device, reduced_motion=None):
        width, kind = DEVICES[device]
        touch = kind != "mouse"
        context = self.browser.new_context(viewport={"width": width, "height": SIZES[width]}, has_touch=touch, is_mobile=touch, reduced_motion=reduced_motion)
        self.addCleanup(context.close)
        page = context.new_page()
        page.goto(f"{SKETCH}#{state}")
        section = page.locator(f'section[data-state="{state}"]')
        expect(section).to_be_visible()
        page.evaluate(NEXT_FRAMES)
        return page, section, Pointer(page, kind)

    def assert_next_to_its_button(self, page, popover, button, width):
        box, opener = popover.bounding_box(), button.bounding_box()
        self.assertGreaterEqual(box["x"], 0)
        self.assertGreaterEqual(box["y"], 0)
        self.assertLessEqual(box["x"] + box["width"], width)
        self.assertLessEqual(box["y"] + box["height"], SIZES[width])
        self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), width)
        self.assertAlmostEqual(box["y"], opener["y"] + opener["height"] + 8, delta=2)
        self.assertLess(box["x"], opener["x"] + opener["width"])
        self.assertGreater(box["x"] + box["width"], opener["x"])

    def test_the_settings_popover_opens_next_to_its_button_and_does_not_block_the_page(self):
        for width in SIZES:
            with self.subTest(width=width):
                page = self.open("card-settings", width)
                popover = page.get_by_role("dialog", name="Key number settings")
                button = page.get_by_role("button", name="Settings for Key number")
                expect(popover).to_be_visible()
                expect(popover.get_by_role("radio", name="Medium")).to_be_focused()
                expect(button).to_have_attribute("aria-expanded", "true")
                self.assert_next_to_its_button(page, popover, button, width)
                self.assertEqual(popover.evaluate("el => el.tagName"), "DIV")
                expect(page.locator("dialog[open]")).to_have_count(0)
                expect(page.get_by_role("button", name="Done")).to_be_visible()

    def test_escape_and_a_click_outside_close_the_settings_popover_with_no_change(self):
        for width in (390, 1280):
            with self.subTest(width=width):
                page = self.open("auto-edit", width)
                section = page.locator('section[data-state="auto-edit"]')
                button = section.get_by_role("button", name="Settings for Key number")
                popover = page.get_by_role("dialog", name="Key number settings")
                card = section.locator('[data-key="number"]')
                span = card.evaluate("el => el.style.gridColumn")
                for close in (lambda: page.keyboard.press("Escape"), lambda: section.get_by_role("heading", name="Home").click()):
                    button.click()
                    popover.get_by_text("Large", exact=True).click()
                    popover.get_by_label("Region").select_option("north")
                    close()
                    expect(popover).to_be_hidden()
                    expect(button).to_have_attribute("aria-expanded", "false")
                    self.assertEqual(card.evaluate("el => el.style.gridColumn"), span)
                    expect(card.locator(".sketch-badge")).to_have_count(0)
                    expect(section.locator("[data-toast]")).to_be_hidden()
                button.click()
                expect(popover.get_by_role("radio", name="Medium")).to_be_checked()
                expect(popover.get_by_label("Region")).to_have_value("")
                button.click()
                expect(popover).to_be_hidden()

    def test_a_list_in_the_settings_popover_keeps_the_popover_open(self):
        for base_select in (True, False):
            with self.subTest(base_select=base_select):
                context = self.browser.new_context(viewport={"width": 390, "height": SIZES[390]})
                self.addCleanup(context.close)
                if not base_select:
                    context.add_init_script("const supports = CSS.supports.bind(CSS); CSS.supports = (...rule) => !rule.join(' ').includes('base-select') && supports(...rule);")
                page = context.new_page()
                page.goto(f"{SKETCH}#auto-edit")
                section = page.locator('section[data-state="auto-edit"]')
                section.get_by_role("button", name="Settings for Key number").click()
                popover = page.get_by_role("dialog", name="Key number settings")
                period = popover.get_by_role("combobox", name="Period")
                period.click()
                expect(popover).to_be_visible()
                self.assertTrue(period.evaluate("el => el.matches(':open')"))
                expect(page.locator('.sketch-menu[role="listbox"]')).to_have_count(0)
                page.keyboard.press("Escape")
                self.assertFalse(period.evaluate("el => el.matches(':open')"))
                expect(popover).to_be_visible()
                period.select_option("4")
                popover.get_by_role("button", name="Apply").click()
                expect(popover).to_be_hidden()
                expect(section.locator('[data-key="number"] .sketch-badge')).to_have_text(["4 weeks"])

    def test_apply_is_the_first_button_at_the_left_of_card_settings_and_of_add_cards(self):
        for state, name in (("card-settings", "Key number settings"), ("add-dialog", "Add cards")):
            for width in SIZES:
                with self.subTest(state=state, width=width):
                    page = self.open(state, width)
                    dialog = page.get_by_role("dialog", name=name)
                    expect(dialog).to_be_visible()
                    apply = dialog.get_by_role("button", name="Apply").bounding_box()
                    cancel = dialog.get_by_role("button", name="Cancel").bounding_box()
                    title = dialog.get_by_role("heading", level=2).bounding_box()
                    self.assertAlmostEqual(apply["x"], title["x"], delta=4)
                    self.assertAlmostEqual(apply["y"], cancel["y"], delta=4)
                    self.assertGreater(cancel["x"], apply["x"] + apply["width"])
                    self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), width)

    def test_a_width_change_keeps_the_settings_popover_and_its_pending_choices(self):
        page = self.open("card-settings", 1280)
        section = page.locator('section[data-state="card-settings"]')
        dialog = page.get_by_role("dialog", name="Key number settings")
        button = section.get_by_role("button", name="Settings for Key number")
        dialog.get_by_text("Large", exact=True).click()
        dialog.get_by_role("combobox", name="Period").select_option("4")
        dialog.get_by_label("Region").select_option("north")
        for width in (390, 820, 1280):
            with self.subTest(width=width):
                page.set_viewport_size({"width": width, "height": SIZES[width]})
                expect(section.locator("[data-grid]")).to_have_css("--cols", {390: "1", 820: "2", 1280: "4"}[width])
                page.evaluate(NEXT_FRAMES)
                expect(dialog).to_be_visible()
                self.assert_next_to_its_button(page, dialog, button, width)
                expect(dialog.get_by_role("radio", name="Large")).to_be_checked()
                expect(dialog.get_by_role("combobox", name="Period")).to_have_value("4")
                expect(dialog.get_by_label("Region")).to_have_value("north")
                self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), width)
        dialog.get_by_role("button", name="Apply").click()
        expect(dialog).to_be_hidden()
        card = section.locator('[data-key="number"]')
        self.assertEqual(card.evaluate("el => el.style.gridColumn"), "span 4")
        expect(card.locator(".sketch-badge")).to_have_text(["North", "4 weeks"])

    def test_a_width_change_keeps_the_library_and_its_pending_choices(self):
        page = self.open("add-dialog", 390)
        section = page.locator('section[data-state="add-dialog"]')
        dialog = page.get_by_role("dialog", name="Add cards")
        dialog.get_by_role("button", name="Add Table").click()
        dialog.get_by_role("button", name="Remove Count").click()
        for width in (820, 1280, 390):
            with self.subTest(width=width):
                page.set_viewport_size({"width": width, "height": SIZES[width]})
                expect(section.locator("[data-grid]")).to_have_css("--cols", {390: "1", 820: "2", 1280: "4"}[width])
                page.evaluate(NEXT_FRAMES)
                expect(dialog).to_have_js_property("open", True)
                expect(dialog.get_by_role("button", name="Remove Table")).to_have_attribute("aria-pressed", "true")
                expect(dialog.get_by_role("button", name="Add Count")).to_have_attribute("aria-pressed", "false")
                self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), width)
        dialog.get_by_role("button", name="Apply").click()
        expect(dialog).to_be_hidden()
        expect(section.locator('[data-key="table"]')).to_be_visible()
        expect(section.locator('[data-key="count"]')).to_have_count(0)

    def test_the_settings_popover_changes_the_size_and_the_filters_of_a_card(self):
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

    def test_the_round_button_of_the_library_is_a_32_px_circle_in_a_44_px_target(self):
        reaches = """(button, [x, y]) => {
            const box = button.getBoundingClientRect();
            return document.elementFromPoint(box.left + box.width / 2 + x, box.top + box.height / 2 + y) === button;
        }"""
        for width in SIZES:
            with self.subTest(width=width):
                page = self.open("add-dialog", width)
                dialog = page.get_by_role("dialog", name="Add cards")
                for name in ("Remove Key number", "Add Table"):
                    button = dialog.get_by_role("button", name=name)
                    button.scroll_into_view_if_needed()
                    box = button.bounding_box()
                    self.assertEqual((box["width"], box["height"]), (32, 32))
                    self.assertEqual(button.evaluate("button => getComputedStyle(button).borderRadius"), "50%")
                    self.assertEqual(button.evaluate("button => getComputedStyle(button).borderTopWidth"), "0px")
                    for side in ("width", "height"):
                        self.assertEqual(button.evaluate(f"button => parseFloat(getComputedStyle(button, '::after').{side})"), 44)
                    self.assertEqual(button.evaluate("button => getComputedStyle(button, '::after').backgroundColor"), "rgba(0, 0, 0, 0)")
                    for x, y in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                        self.assertTrue(button.evaluate(reaches, [x * 21.6, y * 21.6]))
                        self.assertFalse(button.evaluate(reaches, [x * 23.5, y * 23.5]))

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

    def test_a_drag_moves_a_card_on_each_device(self):
        for device, (width, kind) in DEVICES.items():
            with self.subTest(device=device):
                page, section, pointer = self.open_device("auto-edit", device)
                card = section.locator('[data-key="number"]')
                start, target = card.bounding_box(), section.locator('[data-key="progress"]').bounding_box()
                pointer.down(start["x"] + 60, start["y"] + 30)
                pointer.move(start["x"] + 76, start["y"] + 60, steps=3)
                expect(section.locator("[data-slot]")).to_have_count(1)
                lifted = card.bounding_box()
                self.assertAlmostEqual(lifted["x"] + lifted["width"] / 2 - start["x"] - start["width"] / 2, 16, delta=1)
                self.assertAlmostEqual(lifted["y"] + lifted["height"] / 2 - start["y"] - start["height"] / 2, 30, delta=1)
                slot = section.locator("[data-slot]").bounding_box()
                self.assertAlmostEqual(slot["x"], start["x"], delta=1)
                self.assertAlmostEqual(slot["height"], start["height"], delta=1)
                pointer.move(target["x"] + target["width"] / 2, target["y"] + target["height"] / 2)
                self.assertEqual(section.evaluate(BEFORE_SLOT), "progress")
                pointer.up()
                expect(section.locator("[data-slot]")).to_have_count(0)
                self.assertEqual(section.evaluate(ORDER)[:3], ["actions", "progress", "number"])
                expect(section.get_by_role("status")).to_have_text("Key number is now in place 3 of 6. Saved (sample).")
                expect(section.get_by_role("group", name="Key number, place 3 of 6")).to_be_focused()
                self.assertEqual(page.evaluate("scrollY"), 0)
                self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), width)

    def test_a_dragged_card_lifts_and_drops_back_on_each_device(self):
        for device, (width, kind) in DEVICES.items():
            for leave in ("release", "Escape"):
                with self.subTest(device=device, leave=leave):
                    page, section, pointer = self.open_device("auto-edit", device)
                    card = section.locator('[data-key="number"]')
                    start = card.bounding_box()
                    rest = card.evaluate(LOOK)
                    self.assertEqual(rest, {**REST, "width": start["width"]})
                    page.evaluate(WATCH_MOTIONS)
                    pointer.down(start["x"] + 60, start["y"] + 30)
                    pointer.move(start["x"] + 76, start["y"] + 60, steps=1)
                    expect(section.locator("[data-slot]")).to_have_count(1)
                    card.evaluate(MOTION_END)
                    self.assertEqual(page.evaluate("motions.splice(0).sort()"), ["filter", "scale"])
                    lifted = card.evaluate(LOOK)
                    self.assertEqual((lifted["scale"], lifted["shadow"]), ("1.02", "0px 8px 12px"))
                    self.assertAlmostEqual(lifted["width"], start["width"] * 1.02, delta=0.1)
                    self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), width)
                    if leave == "Escape":
                        page.keyboard.press("Escape")
                    else:
                        pointer.up()
                    expect(section.locator("[data-slot]")).to_have_count(0)
                    card = section.locator('[data-key="number"]')
                    card.evaluate(MOTION_END)
                    self.assertEqual(page.evaluate("motions.sort()"), ["cg_drop", "cg_drop_shadow"])
                    self.assertEqual(card.evaluate(LOOK), rest)

    def test_with_reduced_motion_a_dragged_card_gets_the_shadow_and_keeps_its_size(self):
        for device in ("phone, touch", "desktop, mouse"):
            with self.subTest(device=device):
                page, section, pointer = self.open_device("auto-edit", device, reduced_motion="reduce")
                card = section.locator('[data-key="number"]')
                start = card.bounding_box()
                page.evaluate(WATCH_MOTIONS)
                pointer.down(start["x"] + 60, start["y"] + 30)
                pointer.move(start["x"] + 76, start["y"] + 60, steps=1)
                expect(section.locator("[data-slot]")).to_have_count(1)
                self.assertEqual(card.evaluate(LOOK), {"scale": "none", "shadow": "0px 8px 12px", "width": start["width"]})
                pointer.up()
                expect(section.locator("[data-slot]")).to_have_count(0)
                self.assertEqual(section.locator('[data-key="number"]').evaluate(LOOK), {**REST, "width": start["width"]})
                self.assertEqual(page.evaluate("motions"), [])

    def test_a_swipe_on_the_body_of_a_card_scrolls_the_page_on_a_touch_screen(self):
        for device in ("phone, touch", "tablet, touch"):
            with self.subTest(device=device):
                page, section, pointer = self.open_device("auto-edit", device)
                before = section.evaluate(ORDER)
                body = section.locator('[data-key="chart"] .cg_body').bounding_box()
                x, y = body["x"] + body["width"] / 2, min(body["y"] + body["height"] / 2, SIZES[DEVICES[device][0]] - 40)
                pointer.down(x, y)
                pointer.move(x, y - 300)
                pointer.up()
                self.assertGreater(page.evaluate("scrollY"), 100)
                self.assertEqual(section.evaluate(ORDER), before)
                expect(section.locator("[data-slot]")).to_have_count(0)
                expect(section.get_by_role("status")).to_have_text("Drag the title line to move a card.")

    def test_a_touch_move_on_the_title_line_is_cancelled_and_one_on_the_body_is_not(self):
        page, section, pointer = self.open_device("auto-edit", "phone, touch")
        cancelled = """(card, part) => {
            const target = card.querySelector(part), box = target.getBoundingClientRect();
            const touch = new Touch({identifier: 1, target, clientX: box.left + 8, clientY: box.top + 8});
            const event = new TouchEvent('touchmove', {bubbles: true, cancelable: true, touches: [touch], changedTouches: [touch]});
            target.dispatchEvent(event);
            return event.defaultPrevented;
        }"""
        card = section.locator('[data-key="chart"]')
        self.assertTrue(card.evaluate(cancelled, ".cg_title"))
        self.assertFalse(card.evaluate(cancelled, ".cg_body"))
        self.assertEqual(card.locator(".cg_title").evaluate("e => getComputedStyle(e).touchAction"), "none")

    def test_a_click_does_not_move_a_card_and_escape_puts_a_dragged_card_back(self):
        page, section, pointer = self.open_device("auto-edit", "desktop, mouse")
        before = section.evaluate(ORDER)
        start, target = section.locator('[data-key="number"]').bounding_box(), section.locator('[data-key="progress"]').bounding_box()
        pointer.down(start["x"] + 60, start["y"] + 100)
        pointer.move(start["x"] + 63, start["y"] + 102, steps=1)
        expect(section.locator("[data-slot]")).to_have_count(0)
        pointer.up()
        self.assertEqual(section.evaluate(ORDER), before)
        pointer.down(start["x"] + 60, start["y"] + 100)
        pointer.move(target["x"] + target["width"] / 2, target["y"] + target["height"] / 2)
        self.assertEqual(section.evaluate(BEFORE_SLOT), "progress")
        page.keyboard.press("Escape")
        expect(section.locator("[data-slot]")).to_have_count(0)
        self.assertEqual(section.evaluate(ORDER), before)
        pointer.up()
        self.assertEqual(section.evaluate(ORDER), before)


    def test_about_button_has_a_44_px_target_and_opens_its_tooltip(self):
        reaches = """(button, [dx, dy]) => {
            const box = button.getBoundingClientRect();
            const hit = document.elementFromPoint(box.left + box.width / 2 + dx, box.top + box.height / 2 + dy);
            return hit === button || hit?.closest('.sketch-info-button') === button;
        }"""
        for width in SIZES:
            with self.subTest(width=width):
                page = self.open("grid", width)
                section = page.locator('section[data-state="grid"]')
                info = section.get_by_role("button", name="About Key number")
                box = info.bounding_box()
                self.assertEqual((round(box["width"]), round(box["height"])), (20, 20))
                self.assertEqual(info.evaluate("button => getComputedStyle(button, '::after').width"), "44px")
                self.assertEqual(info.evaluate("button => getComputedStyle(button, '::after').height"), "44px")
                for dx, dy in ((-21, 0), (21, 0), (0, -21), (0, 21), (-15, -15), (15, 15)):
                    self.assertTrue(info.evaluate(reaches, [dx, dy]), f"{dx},{dy}")
                self.assertFalse(info.evaluate(reaches, [23.5, 0]))
                tip = section.locator(f"#about_grid_grid_number")
                expect(tip).to_be_hidden()
                info.click()
                expect(tip).to_be_visible()
                expect(info).to_have_attribute("aria-expanded", "true")
                tip_box = tip.bounding_box()
                self.assertGreaterEqual(tip_box["x"], 0)
                self.assertLessEqual(tip_box["x"] + tip_box["width"], width)
                section.get_by_role("heading", name="Home").click()
                expect(tip).to_be_hidden()
                expect(info).to_have_attribute("aria-expanded", "false")

    def test_page_error_says_could_not_load_with_a_soft_try_again(self):
        for width in SIZES:
            with self.subTest(width=width):
                page = self.open("error", width)
                section = page.locator('section[data-state="error"]')
                alert = section.get_by_role("alert")
                expect(alert).to_have_text("Could not load")
                retry = section.get_by_role("button", name="Try again")
                expect(retry).to_be_visible()
                self.assertIn("soft", retry.get_attribute("class"))
                self.assertAlmostEqual(alert.bounding_box()["x"], retry.bounding_box()["x"], delta=1)
                self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), width)

    def test_panels_and_actions_share_the_left_edge_and_focus_has_the_kit_shape(self):
        page = self.open("partial-error", 390)
        section = page.locator('section[data-state="partial-error"]')
        actions = section.locator('[data-key="actions"]')
        alert = actions.get_by_role("alert")
        heading = actions.get_by_role("heading", name="Actions")
        retry = alert.get_by_role("button", name="Try again")
        strong = alert.locator("strong")
        self.assertAlmostEqual(strong.bounding_box()["x"], heading.bounding_box()["x"], delta=1)
        self.assertAlmostEqual(retry.bounding_box()["x"], heading.bounding_box()["x"], delta=1)
        page = self.open("detail", 390)
        section = page.locator('section[data-state="detail"]')
        text = section.locator(".cg_empty p")
        home = section.get_by_role("link", name="Home")
        align = section.locator(".cg_empty").evaluate("el => getComputedStyle(el).textAlign")
        self.assertEqual(align, "left")
        self.assertAlmostEqual(text.bounding_box()["x"], home.bounding_box()["x"], delta=1)
        page = self.open("auto-edit", 390)
        section = page.locator('section[data-state="auto-edit"]')
        slot = section.locator(".empty_slot")
        slot.focus()
        outline = slot.evaluate("el => { const s = getComputedStyle(el); return [s.outlineStyle, s.outlineWidth, s.outlineOffset, s.borderRadius]; }")
        self.assertEqual(outline[0], "solid")
        self.assertGreaterEqual(parse_float(outline[1]), 1)
        self.assertEqual(outline[2], "3px")
        self.assertIn("/", outline[3])

    def test_the_library_preview_grid_has_two_columns_at_tablet(self):
        for width, columns in ((390, 1), (820, 2), (1280, 3)):
            with self.subTest(width=width):
                page = self.open("add-dialog", width)
                dialog = page.get_by_role("dialog", name="Add cards")
                grid = dialog.locator(".preview_grid").first
                tracks = grid.evaluate("el => getComputedStyle(el).gridTemplateColumns.split(' ').filter(Boolean).length")
                self.assertEqual(tracks, columns)
                cards = grid.locator(".preview_card")
                boxes = [cards.nth(i).bounding_box() for i in range(min(columns + 1, cards.count()))]
                self.assertEqual(len({round(b["x"]) for b in boxes[:columns]}), columns)
                if cards.count() > columns:
                    self.assertAlmostEqual(boxes[columns]["x"], boxes[0]["x"], delta=1)
                    self.assertGreater(boxes[columns]["y"], boxes[0]["y"])
                self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), width)

    def test_design_evidence_at_three_sizes(self):
        for width, height in EVIDENCE_SIZES:
            for state in EVIDENCE_STATES:
                with self.subTest(width=width, state=state):
                    page = self.open(state, width) if SIZES.get(width) == height else self.open_state_at(state, width, height)
                    section = page.locator(f'section[data-state="{state}"]')
                    line = []
                    if state in ("grid", "tablet", "phone", "partial-error"):
                        line = [{"name": "card line", "selector": ".sketch-line polyline:not(.compare)", "prop": "stroke"}]
                    result = assert_design(
                        self, page, section, "dashboard-grid", state, width, height,
                        graphics=line,
                    )
                    if state == "grid" and width == 390:
                        capture_hover_pressed(page, section.get_by_role("button", name="About Key number"), "dashboard-grid", "about", width, height)

    def open_state_at(self, state, width, height):
        context = self.browser.new_context(viewport={"width": width, "height": height})
        self.addCleanup(context.close)
        page = context.new_page()
        page.goto(f"{SKETCH}#{state}")
        expect(page.locator(f'section[data-state="{state}"]')).to_be_visible()
        page.evaluate(NEXT_FRAMES)
        return page
