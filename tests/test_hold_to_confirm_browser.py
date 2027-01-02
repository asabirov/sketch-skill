import pathlib
import re
import unittest

from test_image_upload_modal_browser import CLS_OBSERVER, screens, skip_or_fail

from browser_fonts import GEIST_FONT_FACE, wait_for_geist

try:
    from playwright.sync_api import Error as PlaywrightError
    from playwright.sync_api import expect, sync_playwright
except ImportError:
    sync_playwright = None

ROOT = pathlib.Path(__file__).parents[1]
SKETCH = (ROOT / "patterns" / "data" / "hold-to-confirm" / "sketch.html").as_uri()
FILLING = re.compile(r"\bfilling\b")
STATES = {
    "default": {"words": "Hold to delete", "caption": "Hold for 1.2 seconds"},
    "holding": {"words": "Hold to delete", "caption": "Keep holding to delete"},
    "completed": {"words": "Deleted", "restore": True, "disabled": True},
    "cancelled": {"words": "Hold to delete", "caption": "Hold for 1.2 seconds"},
    "error": {
        "words": "Hold to delete",
        "caption": "Hold for 1.2 seconds",
        "error": "Error: The item was not deleted. Hold to try again.",
    },
    "slow-network": {
        "words": "Deleting…",
        "caption": "This takes longer than usual. The item is not deleted yet.",
        "disabled": True,
        "spin": True,
    },
    "focus": {
        "words": "Hold to delete",
        "caption": "Hold Space or Enter for 1.2 seconds",
        "ring": True,
    },
    "reduced-motion": {
        "words": "Hold to delete",
        "caption": "Keep holding to delete",
        "calm": True,
    },
}


class HoldToConfirmBrowserTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sync_playwright is None:
            skip_or_fail("Playwright is not installed. Run: pip install -r requirements-dev.txt")
        cls.playwright = sync_playwright().start()
        try:
            cls.browser = cls.playwright.chromium.launch()
        except PlaywrightError as error:
            cls.playwright.stop()
            skip_or_fail(
                "the Playwright Chromium does not start. "
                f"Run: python3 -m playwright install chromium ({error.message.splitlines()[0]})"
            )

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.playwright.stop()

    def open(self, state=None, options=None, motion="no-preference"):
        context = self.browser.new_context(
            **(options or {"viewport": {"width": 390, "height": 844}}),
            reduced_motion=motion,
            timezone_id="UTC",
        )
        self.addCleanup(context.close)
        context.add_init_script(CLS_OBSERVER)
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        self.errors = []
        page.on("pageerror", lambda error: self.errors.append(str(error)))
        page.goto(SKETCH + (f"#{state}" if state else ""))
        wait_for_geist(page)
        page.evaluate("window.um_cls = 0")
        return page

    def check(self, page, state, focused):
        page.evaluate("() => new Promise(requestAnimationFrame)")
        facts = page.evaluate(
            """() => ({
              sideways: document.documentElement.scrollWidth > innerWidth,
              cls: window.um_cls,
              focused: document.activeElement.closest('[data-state]:not([hidden])')?.dataset.state || null,
              fixed: [...document.querySelectorAll('*')].filter(el => {
                const position = getComputedStyle(el).position;
                return position === 'fixed' || position === 'sticky';
              }).length,
            })"""
        )
        self.assertFalse(facts["sideways"])
        self.assertLess(facts["cls"], 0.1)
        self.assertEqual(facts["fixed"], 0)
        if focused:
            self.assertEqual(facts["focused"], state)
        self.assertEqual(self.errors, [])

    def hold_from_default(self, page):
        button = page.locator('section[data-state="default"] [data-hold]')
        box = button.bounding_box()
        page.mouse.move(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)
        page.mouse.down()
        holding = page.locator('section[data-state="holding"]')
        expect(holding).to_be_visible()
        return holding

    def test_each_state_shows_its_picture(self):
        for state, case in STATES.items():
            with self.subTest(state=state):
                page = self.open(state)
                section = page.locator(f'section[data-state="{state}"]')
                expect(section).to_be_visible()
                expect(page.locator("section[data-state]:not([hidden])")).to_have_count(1)
                button = section.locator("[data-hold]")
                expect(button).to_contain_text(case["words"])
                if case.get("disabled"):
                    expect(button).to_be_disabled()
                else:
                    expect(button).to_be_enabled()
                if case.get("caption"):
                    expect(section.locator(".hold-caption")).to_have_text(case["caption"])
                else:
                    expect(section.locator(".hold-caption")).to_have_count(0)
                if case.get("restore"):
                    expect(section.locator("[data-restore]")).to_be_visible()
                else:
                    expect(section.locator("[data-restore]")).to_have_count(0)
                if case.get("error"):
                    expect(section.locator(".sketch-error")).to_have_text(case["error"])
                if case.get("ring"):
                    expect(button).to_have_class(re.compile(r"\bring\b"))
                if case.get("calm"):
                    expect(section.locator(".hold")).to_have_class(re.compile(r"\bcalm\b"))
                if case.get("spin"):
                    expect(section.locator(".sketch-spin").first).to_be_visible()
                self.check(page, state, focused=False)

    def test_a_full_hold_deletes_and_restore_returns(self):
        page = self.open(None)
        holding = self.hold_from_default(page)
        fill = holding.locator(".hold-fill")
        expect(fill).to_have_class(FILLING)
        self.assertEqual(
            fill.evaluate("el => getComputedStyle(el).animationName"),
            "hold-fill",
        )
        self.assertEqual(
            fill.evaluate("el => getComputedStyle(el).animationDuration"),
            "1.2s",
        )
        self.check(page, "holding", focused=True)
        completed = page.locator('section[data-state="completed"]')
        expect(completed).to_be_visible(timeout=10000)
        self.assertEqual(
            completed.locator(".hold-face").first.evaluate(
                "el => getComputedStyle(el).animationName"
            ),
            "label-fade",
        )
        page.mouse.up()
        expect(completed.locator("[data-hold]")).to_be_disabled()
        expect(completed.locator("[data-hold]")).to_contain_text("Deleted")
        expect(completed.locator("[data-restore]")).to_be_focused()
        expect(page.locator("#live")).to_have_text("Deleted")
        self.check(page, "completed", focused=True)
        completed.locator("[data-restore]").click()
        default = page.locator('section[data-state="default"]')
        expect(default).to_be_visible()
        expect(default.locator("[data-hold]")).to_be_enabled()
        expect(default.locator("[data-hold]")).to_be_focused()
        expect(page.locator("#live")).to_have_text("Restored")
        self.check(page, "default", focused=True)

    def test_an_early_release_cancels_and_rewinds_the_fill(self):
        page = self.open(None)
        holding = self.hold_from_default(page)
        expect(holding.locator(".hold-fill")).to_have_class(FILLING)
        page.mouse.up()
        cancelled = page.locator('section[data-state="cancelled"]')
        expect(cancelled).to_be_visible()
        expect(cancelled.locator("[data-hold]")).to_be_enabled()
        expect(cancelled.locator(".hold-caption")).to_have_text("Hold for 1.2 seconds")
        expect(cancelled.locator("[data-hold]")).to_be_focused()
        expect(page.locator("#live")).to_have_text("Not deleted")
        self.check(page, "cancelled", focused=True)

    def test_a_pointer_that_leaves_the_button_cancels(self):
        page = self.open(None)
        button = page.locator('section[data-state="default"] [data-hold]')
        box = button.bounding_box()
        page.mouse.move(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)
        page.mouse.down()
        expect(page.locator('section[data-state="holding"]')).to_be_visible()
        page.mouse.move(
            box["x"] + box["width"] / 2,
            box["y"] + box["height"] + 30,
        )
        expect(page.locator('section[data-state="cancelled"]')).to_be_visible()
        page.mouse.up()
        expect(page.locator("#live")).to_have_text("Not deleted")
        self.check(page, "cancelled", focused=True)

    def test_a_keyboard_hold_and_release_follow_the_pointer_path(self):
        for key in ("Space", "Enter"):
            with self.subTest(key=key):
                page = self.open("focus")
                button = page.locator('section[data-state="focus"] [data-hold]')
                button.focus()
                expect(button).to_be_focused()
                page.keyboard.down(key)
                expect(page.locator('section[data-state="holding"]')).to_be_visible()
                self.check(page, "holding", focused=True)
                page.keyboard.up(key)
                expect(page.locator('section[data-state="cancelled"]')).to_be_visible()
                expect(page.locator("#live")).to_have_text("Not deleted")
                self.check(page, "cancelled", focused=True)
        page = self.open("focus")
        button = page.locator('section[data-state="focus"] [data-hold]')
        button.focus()
        page.keyboard.down("Space")
        expect(page.locator('section[data-state="completed"]')).to_be_visible(timeout=10000)
        page.keyboard.up("Space")
        expect(page.locator("#live")).to_have_text("Deleted")
        expect(page.locator('section[data-state="completed"] [data-restore]')).to_be_focused()
        self.check(page, "completed", focused=True)

    def test_a_hold_from_the_reduced_motion_state_shows_the_result_at_once(self):
        page = self.open("reduced-motion")
        page.evaluate(
            """() => {
              window.labelFades = [];
              document.addEventListener('animationstart', event => {
                if (event.animationName === 'label-fade') window.labelFades.push(event.target.className);
              });
            }"""
        )
        button = page.locator('section[data-state="reduced-motion"] [data-hold]')
        box = button.bounding_box()
        page.mouse.move(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)
        page.mouse.down()
        completed = page.locator('section[data-state="completed"]')
        expect(completed).to_be_visible(timeout=10000)
        expect(completed.locator(".hold")).to_have_class(re.compile(r"\bcalm\b"))
        self.assertEqual(
            completed.locator(".hold-words").evaluate(
                "el => getComputedStyle(el).animationName"
            ),
            "none",
        )
        self.assertEqual(page.evaluate("window.labelFades"), [])
        page.mouse.up()
        self.check(page, "completed", focused=True)

    def test_the_interaction_works_at_each_screen(self):
        for label, options in screens(self.playwright.devices):
            with self.subTest(screen=label):
                page = self.open(None, options=options, motion="reduce")
                self.hold_from_default(page)
                self.check(page, "holding", focused=True)
                completed = page.locator('section[data-state="completed"]')
                expect(completed).to_be_visible(timeout=10000)
                self.assertEqual(
                    completed.locator(".hold-face").first.evaluate(
                        "el => getComputedStyle(el).animationName"
                    ),
                    "none",
                )
                page.mouse.up()
                expect(completed.locator("[data-restore]")).to_be_focused()
                self.check(page, "completed", focused=True)
                completed.locator("[data-restore]").click()
                default = page.locator('section[data-state="default"]')
                expect(default).to_be_visible()
                expect(default.locator("[data-hold]")).to_be_focused()
                self.check(page, "default", focused=True)


if __name__ == "__main__":
    unittest.main()
