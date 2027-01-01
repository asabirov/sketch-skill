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
SKETCH = (ROOT / "patterns" / "data" / "decision-stack" / "sketch.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"
PHONE = ((390, 844), (844, 390))
SIZES = ((390, 844), (844, 390), (820, 1180), (1280, 800), (1920, 1080), (360, 800), (466, 678), (984, 1016), (1536, 864), (2560, 1440))
DEVICES = ("Galaxy Z Fold 7", "Galaxy Z Fold 7 Cover", "Galaxy Z Flip 7", "Galaxy Z Flip 7 Cover")
DUO = ((466, 678), (890, 626))
TOUCH = {"device_scale_factor": 3, "is_mobile": True, "has_touch": True}
CLS_OBSERVER = """
window.decision_cls = 0;
new PerformanceObserver(list => {
  for (const entry of list.getEntries()) if (!entry.hadRecentInput) window.decision_cls += entry.value;
}).observe({ type: 'layout-shift', buffered: true });
"""
ANIMATION_OBSERVER = """
window.decision_animations = [];
document.addEventListener('animationstart', event => window.decision_animations.push(event.animationName));
"""
MEASURE = """() => {
  const section = document.querySelector('section:not([hidden])');
  const root = document.documentElement;
  const fixed = [...document.querySelectorAll('*')]
    .filter(node => getComputedStyle(node).position === 'fixed')
    .map(node => { const rect = node.getBoundingClientRect(); return [rect.left, rect.top, rect.right, rect.bottom]; });
  const active = document.activeElement;
  return {
    state: section ? section.dataset.state : null,
    sideways: root.scrollWidth > root.clientWidth,
    cls: Math.max(window.decision_cls || 0, window.decision_vitals_cls || 0),
    fixed,
    focus_inside: !!(active && active.closest('section:not([hidden])')),
    active: active ? `${active.tagName}.${active.className}` : 'none',
  };
}"""


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class DecisionStackBrowserTest(unittest.TestCase):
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

    def open(self, state=None, options=None, reduced_motion=None):
        options = dict(options or {"viewport": {"width": 390, "height": 844}})
        if reduced_motion:
            options["reduced_motion"] = reduced_motion
        context = self.browser.new_context(timezone_id="UTC", **options)
        self.addCleanup(context.close)
        context.add_init_script(CLS_OBSERVER)
        context.add_init_script(ANIMATION_OBSERVER)
        if os.environ.get("WEB_VITALS_SCRIPT"):
            context.add_init_script(path=os.environ["WEB_VITALS_SCRIPT"])
            context.add_init_script("window.decision_vitals_cls = 0; addEventListener('DOMContentLoaded', () => webVitals.onCLS(metric => { window.decision_vitals_cls = metric.value; }, { reportAllChanges: true }));")
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        self.addCleanup(lambda: self.assertEqual(errors, []))
        page.goto(SKETCH + (f"#{state}" if state else ""))
        wait_for_geist(page)
        return page

    def section(self, page, state):
        section = page.locator(f'section[data-state="{state}"]')
        expect(section).to_be_visible()
        return section

    def top(self, page):
        return page.locator('section:not([hidden]) .card.top:not([aria-hidden="true"])')

    def line(self, page):
        return page.locator("section:not([hidden]) .deck-line")

    def screens(self):
        if os.environ.get("UI_MATRIX") != "full":
            return [(f"{width}x{height}", {"viewport": {"width": width, "height": height}}) for width, height in PHONE]
        screens = [(f"{width}x{height}", {"viewport": {"width": width, "height": height}}) for width, height in SIZES]
        screens += [(name, {key: value for key, value in self.playwright.devices[name].items() if key != "default_browser_type"}) for name in DEVICES]
        screens += [(f"iPhone Duo {width}x{height}", {"viewport": {"width": width, "height": height}, **TOUCH}) for width, height in DUO]
        return screens

    def measure(self, page):
        return page.evaluate(MEASURE)

    def check_steady(self, page, fixed=None, action="the action"):
        seen = self.measure(page)
        self.assertFalse(seen["sideways"], f"The page scrolls sideways after {action}.")
        self.assertLess(seen["cls"], 0.1, f"The layout shift after {action} is {seen['cls']}.")
        self.assertTrue(seen["focus_inside"], f"Focus left the open part after {action}: {seen['active']}.")
        if fixed is not None:
            for before, after in zip(fixed, seen["fixed"]):
                self.assertLessEqual(max(abs(a - b) for a, b in zip(before, after)), 1, f"A fixed element moved after {action}.")
        return seen

    def click_or_tap(self, page, locator, touch):
        locator.tap() if touch else locator.click()

    def test_each_state_shows_its_cards_line_and_buttons(self):
        page = self.open("default")
        section = self.section(page, "default")
        expect(section.locator(".card")).to_have_count(3)
        expect(section.locator(".card.top")).to_have_attribute("aria-label", "Vienna, Austria")
        expect(section.get_by_role("button", name="Skip")).to_be_enabled()
        expect(section.get_by_role("button", name="Shortlist")).to_be_enabled()
        expect(section.get_by_role("button", name="Undo")).to_be_disabled()
        expect(self.line(page)).to_have_text("")

        page = self.open("undone")
        section = self.section(page, "undone")
        expect(section.locator(".card")).to_have_count(2)
        expect(section.get_by_role("button", name="Undo")).to_be_enabled()

        page = self.open("empty")
        section = self.section(page, "empty")
        expect(section.get_by_text("No places to review")).to_be_visible()
        expect(section.get_by_text("New places show here.")).to_be_visible()
        expect(section.get_by_role("button", name="Check again")).to_be_enabled()
        for name in ("Skip", "Undo", "Shortlist"):
            expect(section.get_by_role("button", name=name)).to_be_disabled()

        page = self.open("error")
        section = self.section(page, "error")
        expect(section.get_by_role("alert")).to_have_text("Error: Vienna was not shortlisted. The card is back. Try again.")
        expect(section.locator(".card")).to_have_count(3)

        page = self.open("long-text")
        section = self.section(page, "long-text")
        expect(section.locator(".card.top")).to_have_attribute("aria-label", "Vienna and the villages along the river, with a day in the hills, Austria")
        heights = section.locator(".card").evaluate_all("cards => cards.map(card => card.offsetHeight)")
        self.assertEqual(len(heights), 3)
        for height in heights:
            self.assertAlmostEqual(height, heights[0], delta=1)

        page = self.open("slow-network")
        section = self.section(page, "slow-network")
        expect(self.line(page)).to_have_text("Saving takes longer than usual. The card stays until it is saved.")
        expect(section.get_by_role("button", name="Saving…")).to_be_disabled()
        expect(section.get_by_role("button", name="Skip")).to_be_disabled()
        expect(section.get_by_role("button", name="Undo")).to_be_disabled()
        opacity = section.locator('.card.top .mark.keep').evaluate("mark => getComputedStyle(mark).opacity")
        self.assertEqual(opacity, "1")

        page = self.open("focus")
        section = self.section(page, "focus")
        expect(self.line(page)).to_have_text("Left arrow skips. Right arrow shortlists. Backspace undoes.")
        self.assertIn("ring", section.locator(".cards").get_attribute("class"))
        outline = section.locator(".cards").evaluate("cards => getComputedStyle(cards).outlineStyle")
        self.assertNotEqual(outline, "none")

        page = self.open("last-card")
        section = self.section(page, "last-card")
        expect(section.locator(".card")).to_have_count(1)
        expect(section.locator(".card.top")).to_have_attribute("aria-label", "Naples, Italy")
        expect(section.get_by_role("button", name="Undo")).to_be_enabled()

    def test_skip_shortlist_and_undo_move_the_cards_and_keep_motion_and_focus(self):
        page = self.open("default")
        section = self.section(page, "default")
        section.get_by_role("button", name="Skip").click()
        expect(self.top(page)).to_have_attribute("aria-label", "Oslo, Norway")
        expect(self.line(page)).to_have_text("Skipped Vienna.")
        expect(self.line(page)).to_have_attribute("role", "status")
        expect(section.get_by_role("button", name="Undo")).to_be_enabled()
        page.wait_for_function("() => window.decision_animations.includes('card-fly')")
        page.wait_for_function("() => window.decision_animations.includes('card-rise')")
        page.wait_for_function("() => !document.querySelector('.card.flying')")
        page.locator("section:not([hidden])").get_by_role("button", name="Undo").click()
        expect(self.top(page)).to_have_attribute("aria-label", "Vienna, Austria")
        expect(self.line(page)).to_have_text("Restored Vienna.")
        expect(page.locator("section:not([hidden])").get_by_role("button", name="Undo")).to_be_disabled()
        page.wait_for_function("() => window.decision_animations.includes('card-back')")
        page.wait_for_function("() => window.decision_animations.includes('card-sink')")
        expect(page.locator("section:not([hidden]) .cards")).to_be_focused()

        page = self.open("default")
        section = self.section(page, "default")
        section.get_by_role("button", name="Shortlist").click()
        expect(self.top(page)).to_have_attribute("aria-label", "Oslo, Norway")
        expect(self.line(page)).to_have_text("Shortlisted Vienna.")

    def test_the_keys_drag_and_buttons_share_the_same_answers_and_end(self):
        page = self.open("default")
        section = self.section(page, "default")
        section.locator(".cards").focus()
        page.keyboard.press("ArrowRight")
        expect(self.top(page)).to_have_attribute("aria-label", "Oslo, Norway")
        expect(self.line(page)).to_have_text("Shortlisted Vienna.")
        page.keyboard.press("Backspace")
        expect(self.top(page)).to_have_attribute("aria-label", "Vienna, Austria")
        expect(self.line(page)).to_have_text("Restored Vienna.")
        expect(page.locator("section:not([hidden]) .cards")).to_be_focused()
        for key in ("ArrowLeft", "ArrowRight", "ArrowLeft"):
            page.keyboard.press(key)
        expect(self.line(page)).to_have_text("Skipped Naples.")
        end = page.locator("section:not([hidden]) .card.end")
        expect(end.get_by_text("All 3 places decided")).to_be_visible()
        expect(end.get_by_role("button", name="Start over")).to_be_visible()
        page.locator("section:not([hidden])").get_by_role("button", name="Undo").click()
        expect(self.top(page)).to_have_attribute("aria-label", "Naples, Italy")
        expect(self.line(page)).to_have_text("Restored Naples.")
        expect(page.locator("section:not([hidden]) .card.end")).to_have_count(0)
        page.locator("section:not([hidden])").get_by_role("button", name="Shortlist").click()
        end = page.locator("section:not([hidden]) .card.end")
        expect(end.get_by_role("button", name="Start over")).to_be_visible()
        end.get_by_role("button", name="Start over").click()
        expect(self.top(page)).to_have_attribute("aria-label", "Vienna, Austria")
        expect(self.line(page)).to_have_text("")

    def send_drag(self, page, x, y, moves, end):
        page.mouse.move(x, y)
        page.mouse.down()
        page.evaluate(
            """([x, y, moves, end]) => {
  const send = (type, ts, clientX) => {
    const event = new PointerEvent(type, { bubbles: true, cancelable: true, pointerId: 1, button: 0, clientX, clientY: y });
    Object.defineProperty(event, 'timeStamp', { value: ts });
    document.dispatchEvent(event);
  };
  const base = performance.now() + 50;
  for (const [dx, offset] of moves) send('pointermove', base + offset, x + dx);
  send(end[0], base + end[1], x + end[2]);
}""",
            [x, y, moves, end],
        )
        page.mouse.up()

    def test_a_drag_below_100_px_returns_and_a_drag_over_100_px_decides(self):
        page = self.open("default")
        top = self.top(page)
        box = top.bounding_box()
        x, y = box["x"] + box["width"] / 2, box["y"] + box["height"] / 2
        self.send_drag(page, x, y, [(20, 0), (40, 10)], ("pointerup", 510, 40))
        expect(self.top(page)).to_have_attribute("aria-label", "Vienna, Austria")
        expect(self.line(page)).to_have_text("")
        expect(top.locator(".mark.keep")).to_have_css("opacity", "0")

        self.send_drag(page, x, y, [(20, 0), (40, 10)], ("pointerup", 12, 40))
        expect(self.top(page)).to_have_attribute("aria-label", "Oslo, Norway")
        expect(self.line(page)).to_have_text("Shortlisted Vienna.")

        page = self.open("default")
        section = self.section(page, "default")
        top = self.top(page)
        box = top.bounding_box()
        x, y = box["x"] + box["width"] / 2, box["y"] + box["height"] / 2
        page.mouse.move(x, y)
        page.mouse.down()
        page.mouse.move(x - 120, y, steps=5)
        expect(top.locator(".mark.skip")).to_have_css("opacity", "1")
        page.mouse.up()
        expect(self.top(page)).to_have_attribute("aria-label", "Oslo, Norway")
        expect(self.line(page)).to_have_text("Skipped Vienna.")
        box = self.top(page).bounding_box()
        x, y = box["x"] + box["width"] / 2, box["y"] + box["height"] / 2
        page.mouse.move(x, y)
        page.mouse.down()
        page.mouse.move(x + 120, y, steps=5)
        page.mouse.up()
        expect(self.top(page)).to_have_attribute("aria-label", "Naples, Italy")
        expect(self.line(page)).to_have_text("Shortlisted Oslo.")

        page = self.open("default")
        top = self.top(page)
        box = top.bounding_box()
        x, y = box["x"] + box["width"] / 2, box["y"] + box["height"] / 2
        page.mouse.move(x, y)
        page.mouse.down()
        page.mouse.move(x - 130, y, steps=5)
        expect(top.locator(".mark.skip")).to_have_css("opacity", "1")
        page.evaluate("document.dispatchEvent(new PointerEvent('pointercancel', { bubbles: true, pointerId: 1 }))")
        page.mouse.up()
        expect(self.top(page)).to_have_attribute("aria-label", "Vienna, Austria")
        expect(self.line(page)).to_have_text("")
        expect(top.locator(".mark.skip")).to_have_css("opacity", "0")
        expect(page.locator("section:not([hidden]) .card.flying")).to_have_count(0)

    def test_the_empty_check_again_message_and_enabled_state(self):
        page = self.open("empty")
        section = self.section(page, "empty")
        section.get_by_role("button", name="Check again").click()
        expect(self.line(page)).to_have_text("Checked. No new places.")
        expect(section.get_by_role("button", name="Check again")).to_be_focused()

    def test_reduced_motion_fades_instead_of_flying(self):
        page = self.open("default", reduced_motion="reduce")
        section = self.section(page, "default")
        section.get_by_role("button", name="Skip").click()
        expect(self.top(page)).to_have_attribute("aria-label", "Oslo, Norway")
        page.wait_for_function("() => window.decision_animations.includes('card-fade')")
        animations = page.evaluate("() => window.decision_animations")
        self.assertNotIn("card-fly", animations)
        expect(section.get_by_role("button", name="Undo")).to_be_enabled()

    def test_each_interaction_keeps_the_screen_steady_on_each_device(self):
        for name, options in self.screens():
            with self.subTest(device=name):
                touch = bool(options.get("has_touch"))
                page = self.open("default", options=options)
                section = self.section(page, "default")
                initial = self.measure(page)
                self.assertFalse(initial["sideways"], f"The page scrolls sideways on {name}.")
                self.assertLess(initial["cls"], 0.1, f"The initial layout shift on {name} is {initial['cls']}.")
                fixed = initial["fixed"]

                page.keyboard.press("Tab")
                expect(section.locator(".cards")).to_be_focused()
                seen = self.check_steady(page, fixed, f"Tab on {name}")
                fixed = seen["fixed"]

                page.keyboard.press("ArrowLeft")
                expect(self.top(page)).to_have_attribute("aria-label", "Oslo, Norway")
                expect(self.line(page)).to_have_text("Skipped Vienna.")
                seen = self.check_steady(page, fixed, f"ArrowLeft on {name}")
                fixed = seen["fixed"]

                page.keyboard.press("Backspace")
                expect(self.top(page)).to_have_attribute("aria-label", "Vienna, Austria")
                expect(self.line(page)).to_have_text("Restored Vienna.")
                seen = self.check_steady(page, fixed, f"Backspace on {name}")
                fixed = seen["fixed"]

                page.keyboard.press("Escape")
                expect(self.top(page)).to_have_attribute("aria-label", "Vienna, Austria")
                seen = self.check_steady(page, fixed, f"Escape on {name}")
                fixed = seen["fixed"]

                visible = page.locator("section:not([hidden])")
                self.click_or_tap(page, visible.get_by_role("button", name="Shortlist"), touch)
                expect(self.top(page)).to_have_attribute("aria-label", "Oslo, Norway")
                expect(self.line(page)).to_have_text("Shortlisted Vienna.")
                seen = self.check_steady(page, fixed, f"Shortlist on {name}")
                fixed = seen["fixed"]

                visible = page.locator("section:not([hidden])")
                self.click_or_tap(page, visible.get_by_role("button", name="Undo"), touch)
                expect(self.top(page)).to_have_attribute("aria-label", "Vienna, Austria")
                expect(self.line(page)).to_have_text("Restored Vienna.")
                self.check_steady(page, fixed, f"Undo on {name}")

                page = self.open("empty", options=options)
                section = self.section(page, "empty")
                initial = self.measure(page)
                self.assertFalse(initial["sideways"], f"The empty state scrolls sideways on {name}.")
                fixed = initial["fixed"]
                self.click_or_tap(page, section.get_by_role("button", name="Check again"), touch)
                expect(self.line(page)).to_have_text("Checked. No new places.")
                self.check_steady(page, fixed, f"Check again on {name}")

                page = self.open("long-text", options=options)
                section = self.section(page, "long-text")
                initial = self.measure(page)
                self.assertFalse(initial["sideways"], f"The long text state scrolls sideways on {name}.")
                self.assertLess(initial["cls"], 0.1, f"The long text layout shift on {name} is {initial['cls']}.")
                fixed = initial["fixed"]
                page.keyboard.press("Tab")
                expect(section.locator(".cards")).to_be_focused()
                self.check_steady(page, fixed, f"Tab in the long text state on {name}")

    def test_the_three_buttons_stay_in_one_row_at_320_px(self):
        page = self.open("default", options={"viewport": {"width": 320, "height": 800}})
        section = self.section(page, "default")
        rows = section.locator(".deck-actions button").evaluate_all("buttons => new Set(buttons.map(button => Math.round(button.getBoundingClientRect().top))).size")
        self.assertEqual(rows, 1)
        self.assertFalse(self.measure(page)["sideways"])


if __name__ == "__main__":
    unittest.main()
