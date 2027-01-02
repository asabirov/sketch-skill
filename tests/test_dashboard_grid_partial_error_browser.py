import os
import pathlib
import re
import unittest

try:
    from playwright.sync_api import Error as PlaywrightError
    from playwright.sync_api import expect, sync_playwright
except ImportError:
    sync_playwright = None

from design_evidence import SIZES as EVIDENCE_SIZES, assert_design, capture_hover_pressed
from test_dashboard_grid_browser import (
    BEFORE_SLOT, DEVICES, LOOK, MOTION_END, ORDER, Pointer, REST, WATCH_MOTIONS,
)

ROOT = pathlib.Path(__file__).parents[1]
SKETCH = (ROOT / "patterns" / "analytics" / "dashboard-grid" / "sketch.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"
SIZES = {390: 844, 1280: 800}
EVIDENCE_STATES = (
    "grid", "loading", "error", "partial-error", "auto-edit", "card-settings",
    "add-dialog", "detail",
)
FULL_SIZES = {390: 844, 820: 1180, 1280: 800}
NEXT_FRAMES = "new Promise(done => requestAnimationFrame(() => requestAnimationFrame(done)))"


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class DashboardGridPartialErrorBrowserTest(unittest.TestCase):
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

    def open(self, width):
        context = self.browser.new_context(viewport={"width": width, "height": SIZES[width]}, timezone_id="UTC")
        self.addCleanup(context.close)
        page = context.new_page()
        page.goto(f"{SKETCH}#partial-error")
        section = page.locator('section[data-state="partial-error"]')
        expect(section).to_be_visible()
        return page, section


    def open_device(self, state, device, reduced_motion=None):
        width, kind = DEVICES[device]
        touch = kind != "mouse"
        context = self.browser.new_context(viewport={"width": width, "height": FULL_SIZES[width]}, has_touch=touch, is_mobile=touch, reduced_motion=reduced_motion)
        self.addCleanup(context.close)
        page = context.new_page()
        page.goto(f"{SKETCH}#{state}")
        section = page.locator(f'section[data-state="{state}"]')
        expect(section).to_be_visible()
        page.evaluate(NEXT_FRAMES)
        return page, section, Pointer(page, kind)

    def test_partial_error_shows_the_failed_card_and_keeps_the_other_cards(self):
        for width in SIZES:
            with self.subTest(width=width):
                page, section = self.open(width)
                expect(section.get_by_role("heading", name="Home")).to_be_visible()
                expect(section.get_by_role("button", name="Customize")).to_be_visible()
                expect(section.locator("[data-key]")).to_have_count(6)
                alert = section.get_by_role("alert")
                expect(alert.locator("strong")).to_have_text("Could not load")
                expect(alert.locator("p")).to_have_count(0)
                expect(alert).not_to_contain_text("Actions could not load")
                expect(alert).not_to_contain_text("The other cards are up to date.")
                retry = alert.get_by_role("button", name="Try again")
                expect(retry).to_be_visible()
                self.assertIn("soft", retry.get_attribute("class"))
                actions = section.locator('[data-key="actions"]')
                expect(actions.get_by_role("heading", name="Actions")).to_have_text("Actions")
                expect(actions.get_by_role("link", name="Actions")).to_have_count(0)
                expect(actions.locator(".cg_foot")).to_have_count(0)
                expect(section.locator('[data-key="progress"]').get_by_text("62", exact=True)).to_be_visible()
                expect(section.locator('[data-key="number"] .cg_foot')).to_contain_text("17 Dec, 05:00")
                self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), width)

    def test_try_again_loads_the_failed_card_with_the_keyboard_and_moves_focus(self):
        for width, key in ((390, "Space"), (1280, "Enter")):
            with self.subTest(width=width):
                page, section = self.open(width)
                retry = section.get_by_role("alert").get_by_role("button", name="Try again")
                retry.focus()
                expect(retry).to_be_focused()
                page.keyboard.press(key)
                loading = section.get_by_role("status", name="Actions loads")
                expect(loading).to_be_focused()
                expect(loading.locator(".cg_pulse span")).to_have_count(3)
                expect(section.get_by_role("alert")).to_have_count(0)
                link = section.get_by_role("link", name="Actions")
                expect(link).to_be_focused(timeout=5000)
                expect(loading).to_have_count(0)
                expect(section.locator('[data-key="actions"]')).to_contain_text("Review the plan")
                expect(section.locator('[data-key="actions"] .cg_foot')).to_contain_text("17 Dec, 05:00")
                expect(section.locator("[data-note]")).to_have_text("Actions loaded.")
                expect(section.locator("[data-toast]")).to_have_class(re.compile(r"\bcg_sr\b"))
                page.keyboard.press("Tab")
                expect(section.get_by_role("button", name="About Actions")).to_be_focused()
                expect(section.get_by_role("button", name="Try again")).to_have_count(0)

    def test_try_again_keeps_the_dom_nodes_of_the_other_cards(self):
        page, section = self.open(390)
        page.evaluate("""section => {
            window.keptCards = [...section.querySelectorAll('[data-grid] [data-key]')].filter(card => card.dataset.key !== 'actions');
        }""", section.element_handle())
        section.get_by_role("alert").get_by_role("button", name="Try again").click()
        expect(section.get_by_role("status", name="Actions loads")).to_be_focused()
        kept = """() => {
            const section = document.querySelector('section[data-state="partial-error"]');
            const cards = [...section.querySelectorAll('[data-grid] [data-key]')].filter(card => card.dataset.key !== 'actions');
            return cards.length === window.keptCards.length && cards.every(card => window.keptCards.includes(card));
        }"""
        self.assertTrue(page.evaluate(kept))
        expect(section.get_by_role("link", name="Actions")).to_be_focused(timeout=5000)
        self.assertTrue(page.evaluate(kept))

    def test_try_again_keeps_focus_where_the_person_moved_it(self):
        page, section = self.open(390)
        retry = section.get_by_role("alert").get_by_role("button", name="Try again")
        retry.focus()
        page.keyboard.press("Enter")
        expect(section.get_by_role("status", name="Actions loads")).to_be_focused()
        moved = section.get_by_role("link", name="Progress")
        moved.focus()
        expect(moved).to_be_focused()
        expect(section.get_by_role("link", name="Actions")).to_be_visible(timeout=5000)
        expect(section.get_by_role("status", name="Actions loads")).to_have_count(0)
        expect(moved).to_be_focused()
        expect(section.locator('[data-key="actions"]')).to_contain_text("Review the plan")

    def test_try_again_keeps_the_failed_card_height_and_the_next_card_position(self):
        page, section = self.open(390)
        actions = section.locator('[data-key="actions"]')
        next_card = section.locator('[data-key="progress"]')
        before = actions.bounding_box()
        next_before = next_card.bounding_box()
        section.get_by_role("alert").get_by_role("button", name="Try again").click()
        expect(section.get_by_role("status", name="Actions loads")).to_be_focused()
        loading = actions.bounding_box()
        next_loading = next_card.bounding_box()
        expect(section.get_by_role("link", name="Actions")).to_be_focused(timeout=5000)
        after = actions.bounding_box()
        next_after = next_card.bounding_box()
        for state, box, next_box in (("loading", loading, next_loading), ("recovery", after, next_after)):
            with self.subTest(state=state):
                self.assertAlmostEqual(box["height"], before["height"], delta=0.5)
                self.assertAlmostEqual(next_box["y"], next_before["y"], delta=0.5)


    def test_design_evidence_at_three_sizes(self):
        settle = "section => Promise.all(section.getAnimations({subtree: true}).filter(motion => motion.effect.getComputedTiming().endTime !== Infinity).map(motion => motion.finished)).then(() => true)"

        def reopen(page, state):
            page.goto(f"{SKETCH}?state={state}#{state}")
            page.reload()
            page.evaluate(NEXT_FRAMES)
            active = page.locator(f'section[data-state="{state}"]')
            expect(active).to_be_visible()
            active.evaluate(settle)
            return active

        for width, height in EVIDENCE_SIZES:
            context = self.browser.new_context(viewport={"width": width, "height": height})
            self.addCleanup(context.close)
            page = context.new_page()
            for state in EVIDENCE_STATES:
                with self.subTest(width=width, state=state):
                    page.goto(f"{SKETCH}?state={state}#{state}")
                    section = page.locator(f'section[data-state="{state}"]')
                    expect(section).to_be_visible()
                    page.evaluate(NEXT_FRAMES)
                    # Why: the card settings fade in, and a measure during the fade reads a low contrast.
                    section.evaluate(settle)
                    line = []
                    if state in ("grid", "tablet", "phone", "partial-error"):
                        line = [{"name": "card line", "selector": ".sketch-line polyline:not(.compare)", "prop": "stroke"}]
                    assert_design(
                        self, page, "dashboard-grid", state, width, height,
                        graphics=line,
                    )
                    if not os.environ.get("EVIDENCE_DIR"):
                        continue
                    controls = []
                    if state == "grid":
                        controls = [("about", lambda s: s.get_by_role("button", name="About Key number"))]
                    elif state == "loading":
                        controls = [("loaded", lambda s: s.get_by_role("button", name="Loaded"))]
                    elif state == "error":
                        controls = [("error-try-again", lambda s: s.get_by_role("button", name="Try again"))]
                    elif state == "partial-error":
                        controls = [
                            ("customize", lambda s: s.get_by_role("button", name="Customize")),
                            ("card-link", lambda s: s.get_by_role("link", name="Key number", exact=True)),
                            ("try-again", lambda s: s.get_by_role("alert").get_by_role("button", name="Try again")),
                        ]
                    elif state == "auto-edit":
                        controls = [
                            ("add-cards", lambda s: s.get_by_role("button", name="Add Card").first),
                            ("done", lambda s: s.get_by_role("button", name="Done")),
                            ("card-drag", lambda s: s.locator('[data-key="number"]')),
                            ("settings", lambda s: s.get_by_role("button", name="Settings for Key number")),
                            ("remove", lambda s: s.get_by_role("button", name="Remove Key number")),
                            ("add-card-slot", lambda s: s.locator(".empty_slot")),
                        ]
                    elif state == "card-settings":
                        popover = lambda s: s.locator("[data-settings-popover]")
                        controls = [
                            ("size", lambda s: popover(s).locator(".cg_size label").first),
                            ("period-select", lambda s: popover(s).locator("[data-weeks]")),
                            ("region-select", lambda s: popover(s).locator("[data-region]")),
                            ("compare-switch", lambda s: popover(s).locator("[data-compare]")),
                            ("settings-apply", lambda s: popover(s).get_by_role("button", name="Apply")),
                            ("settings-cancel", lambda s: popover(s).get_by_role("button", name="Cancel")),
                        ]
                    elif state == "add-dialog":
                        dialog = lambda s: s.get_by_role("dialog", name="Add cards")
                        controls = [
                            ("library-close", lambda s: dialog(s).get_by_role("button", name="Close library")),
                            ("library-add", lambda s: dialog(s).get_by_role("button", name="Add Table")),
                            ("library-remove", lambda s: dialog(s).get_by_role("button", name="Remove Key number")),
                            ("library-more-details", lambda s: dialog(s).get_by_role("link", name="More details of Key number")),
                            ("library-apply", lambda s: dialog(s).get_by_role("button", name="Apply")),
                            ("library-cancel", lambda s: dialog(s).get_by_role("button", name="Cancel")),
                        ]
                    elif state == "detail":
                        controls = [("home-link", lambda s: s.get_by_role("link", name="Home"))]
                    for name, find in controls:
                        active = reopen(page, state)
                        capture_hover_pressed(page, find(active), "dashboard-grid", name, width, height)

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


    def test_a_swipe_on_the_body_of_a_card_scrolls_the_page_on_a_touch_screen(self):
        for device in ("phone, touch", "tablet, touch"):
            with self.subTest(device=device):
                page, section, pointer = self.open_device("auto-edit", device)
                before = section.evaluate(ORDER)
                body = section.locator('[data-key="chart"] .cg_body').bounding_box()
                x, y = body["x"] + body["width"] / 2, min(body["y"] + body["height"] / 2, FULL_SIZES[DEVICES[device][0]] - 40)
                pointer.down(x, y)
                pointer.move(x, y - 300)
                pointer.up()
                self.assertGreater(page.evaluate("scrollY"), 100)
                self.assertEqual(section.evaluate(ORDER), before)
                expect(section.locator("[data-slot]")).to_have_count(0)
                expect(section.get_by_role("status")).to_have_text("Drag the title line to move a card.")


if __name__ == "__main__":
    unittest.main()
