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

ROOT = pathlib.Path(__file__).parents[1]
SKETCH = (ROOT / "patterns" / "analytics" / "dashboard-grid" / "sketch.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"
SIZES = {390: 844, 1280: 800}
EVIDENCE_STATES = (
    "grid", "tablet", "phone", "loading", "error", "partial-error", "auto-edit",
    "card-settings", "card-resized", "card-filtered", "card-removed", "add-dialog",
    "add-loading", "card-added", "auto-done", "detail",
)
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
                    line = []
                    if state in ("grid", "tablet", "phone", "partial-error"):
                        line = [{"name": "card line", "selector": ".sketch-line polyline:not(.compare)", "prop": "stroke"}]
                    assert_design(
                        self, page, section, "dashboard-grid", state, width, height,
                        graphics=line,
                    )
                    if state == "grid" and width == 390:
                        capture_hover_pressed(page, section.get_by_role("button", name="About Key number"), "dashboard-grid", "about", width, height)


if __name__ == "__main__":
    unittest.main()
