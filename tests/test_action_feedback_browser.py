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
SKETCH = (ROOT / "patterns" / "data" / "action-feedback" / "sketch.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"
LONG_NAME = "A practical guide to accessible interfaces for teams with several working languages"


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class ActionFeedbackBrowserTest(unittest.TestCase):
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

    def open(self, state=None, reduced_motion=None):
        options = {"viewport": {"width": 390, "height": 844}, "timezone_id": "UTC"}
        if reduced_motion:
            options["reduced_motion"] = reduced_motion
        context = self.browser.new_context(**options)
        self.addCleanup(context.close)
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        page.goto(SKETCH + (f"#{state}" if state else ""))
        wait_for_geist(page)
        return page

    def section(self, page, state):
        return page.locator(f'section[data-state="{state}"]')

    def test_default_and_completed_states_show_the_three_actions(self):
        page = self.open("default")
        default = self.section(page, "default")
        expect(default).to_be_visible()
        for name in ("Follow Mira Chen", "Save Interface notes", "Invite Jon Bell"):
            expect(default.get_by_role("button", name=name)).to_be_enabled()
        expect(default.get_by_role("button", name="Follow Mira Chen")).to_have_attribute("aria-pressed", "false")
        page.goto(SKETCH + "#completed")
        completed = self.section(page, "completed")
        expect(completed).to_be_visible()
        for name in ("Follow Mira Chen", "Save Interface notes", "Invite Jon Bell"):
            expect(completed.get_by_role("button", name=name)).to_have_attribute("aria-pressed", "true")
        expect(completed.get_by_role("button", name="Follow Mira Chen")).to_contain_text("Follow")

    def test_empty_error_and_slow_network_states_show_their_messages(self):
        page = self.open("empty")
        empty = self.section(page, "empty")
        expect(empty.get_by_role("heading", name="No saved items")).to_be_visible()
        empty.get_by_role("button", name="Browse items").click()
        expect(self.section(page, "default")).to_be_visible()
        page.goto(SKETCH + "#error")
        error = self.section(page, "error")
        expect(error.get_by_role("alert")).to_have_text("The changes were not saved. Try each action again.")
        expect(error.get_by_role("button", name="Retry: Follow Mira Chen")).to_contain_text("Retry")
        expect(error.get_by_role("button", name="Retry: Save Interface notes")).to_contain_text("Retry")
        expect(error.get_by_role("button", name="Retry: Invite Jon Bell")).to_contain_text("Retry")
        page.goto(SKETCH + "#slow-network")
        slow = self.section(page, "slow-network")
        expect(slow.get_by_role("status")).to_have_text("The connection is slow. Each action is still pending.")
        buttons = slow.get_by_role("button")
        expect(buttons).to_have_count(3)
        for index in range(3):
            expect(buttons.nth(index)).to_contain_text("Working…")
            expect(buttons.nth(index)).to_be_disabled()
            expect(buttons.nth(index)).to_have_attribute("aria-busy", "true")

    def test_long_text_wraps_while_the_button_keeps_its_width(self):
        page = self.open("default")
        default_button = self.section(page, "default").get_by_role("button", name="Save Interface notes")
        default_name = self.section(page, "default").locator(".feedback-name").nth(1)
        default_button_width = default_button.bounding_box()["width"]
        default_name_height = default_name.bounding_box()["height"]
        page.goto(SKETCH + "#long-text")
        long = self.section(page, "long-text")
        long_button = long.get_by_role("button", name="Save Interface notes")
        long_name = long.locator(".feedback-name").nth(1)
        expect(long_name).to_have_text(LONG_NAME)
        self.assertAlmostEqual(long_button.bounding_box()["width"], default_button_width, delta=0.5)
        self.assertGreater(long_name.bounding_box()["height"], default_name_height)

    def test_focus_and_reduced_motion_states_show_their_marks(self):
        page = self.open("focus")
        focus = self.section(page, "focus")
        first = focus.get_by_role("button", name="Follow Mira Chen")
        self.assertTrue(first.evaluate("el => el.classList.contains('ring')"))
        self.assertEqual(first.evaluate("el => getComputedStyle(el).outlineStyle"), "solid")
        page.goto(SKETCH + "#reduced-motion")
        calm = self.section(page, "reduced-motion")
        pending = calm.get_by_role("button", name="Save Interface notes")
        expect(pending).to_contain_text("Working…")
        expect(pending).to_have_attribute("aria-busy", "true")
        mark = pending.locator(".act-mark")
        self.assertEqual(mark.evaluate("el => getComputedStyle(el).animationName"), "none")

    def test_a_click_runs_pending_then_completed_and_a_pressed_click_takes_it_back(self):
        page = self.open("default")
        default = self.section(page, "default")
        button = default.get_by_role("button", name="Follow Mira Chen")
        button.click()
        expect(button).to_contain_text("Working…")
        expect(button).to_have_attribute("aria-busy", "true")
        expect(button).to_have_attribute("aria-disabled", "true")
        expect(button).to_be_focused()
        button.dispatch_event("click")
        expect(button).to_contain_text("Working…")
        completed = self.section(page, "completed")
        expect(completed).to_be_visible()
        done = completed.get_by_role("button", name="Follow Mira Chen")
        expect(done).to_have_attribute("aria-pressed", "true")
        expect(done).to_contain_text("Follow")
        expect(completed.get_by_role("status")).to_have_text("You follow Mira Chen.")
        done.click()
        expect(done).to_have_attribute("aria-pressed", "false")
        expect(done).to_be_enabled()
        expect(done).not_to_have_attribute("aria-busy", "true")
        expect(done).to_contain_text("Follow")
        expect(completed.get_by_role("status")).to_have_text("")
        completed.get_by_role("button", name="Follow Mira Chen").click()
        expect(completed.get_by_role("button", name="Follow Mira Chen")).to_contain_text("Working…")
        expect(completed.get_by_role("button", name="Follow Mira Chen")).to_have_attribute("aria-pressed", "true")
        expect(completed.get_by_role("status")).to_have_text("You follow Mira Chen.")

    def test_a_retry_starts_the_action_again(self):
        page = self.open("error")
        error = self.section(page, "error")
        error.get_by_role("button", name="Retry: Follow Mira Chen").click()
        expect(error.get_by_role("button", name="Follow Mira Chen")).to_contain_text("Working…")
        completed = self.section(page, "completed")
        expect(completed).to_be_visible()
        expect(completed.get_by_role("button", name="Follow Mira Chen")).to_have_attribute("aria-pressed", "true")

    def test_reduced_motion_context_does_not_turn_the_pending_mark(self):
        page = self.open("default", reduced_motion="reduce")
        default = self.section(page, "default")
        default.get_by_role("button", name="Follow Mira Chen").click()
        working = default.get_by_role("button", name="Follow Mira Chen")
        expect(working).to_contain_text("Working…")
        self.assertEqual(working.locator(".act-mark").evaluate("el => getComputedStyle(el).animationName"), "none")


if __name__ == "__main__":
    unittest.main()
