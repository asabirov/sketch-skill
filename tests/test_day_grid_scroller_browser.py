"""Browser checks of the day grid scroller sketch, in the headless Chromium of Playwright.

Install: pip install -r requirements-dev.txt && python3 -m playwright install chromium
Without Playwright or its browser, these tests skip. With REQUIRE_BROWSER_TESTS=1, they fail instead.
"""
import os
import pathlib
import re
import unittest

try:
    from playwright.sync_api import Error as PlaywrightError
    from playwright.sync_api import TimeoutError as PlaywrightTimeout
    from playwright.sync_api import expect, sync_playwright
except ImportError:
    sync_playwright = None

from browser_fonts import GEIST_FONT_FACE, wait_for_geist

ROOT = pathlib.Path(__file__).parents[1]
SKETCH = (ROOT / "patterns" / "analytics" / "day-grid-scroller" / "sketch.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"
STATES = ("newest", "oldest", "focused", "short", "hover")
SIZES = ((390, 844), (844, 390), (820, 1180), (1280, 800), (1920, 1080),
         (360, 800), (466, 678), (984, 1016), (1536, 864), (2560, 1440))
# The Playwright devices of the keyboard checks, and the two screens of an iPhone Duo.
DEVICES = ("Galaxy Z Fold 7", "Galaxy Z Fold 7 Cover", "Galaxy Z Flip 7", "Galaxy Z Flip 7 Cover")
DUO = {"device_scale_factor": 3, "is_mobile": True, "has_touch": True}
# A layout shift counts as the onCLS score of web-vitals counts it, without the input exclusion window.
WATCH_SHIFT = "() => { window.shift = 0; new PerformanceObserver(list => list.getEntries().forEach(e => { if (!e.hadRecentInput) window.shift += e.value; })).observe({ type: 'layout-shift', buffered: true }); }"
MEASURE = """day => {
    const rect = node => { const r = node.getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom]; };
    const tip = day.closest('[data-state]').querySelector('.day_tip');
    const fixed = [...document.querySelectorAll('*')].filter(node => getComputedStyle(node).position === 'fixed').map(rect);
    return { day: rect(day), tip: tip.hidden ? null : rect(tip), fixed, shift: window.shift,
             width: innerWidth, height: innerHeight, page: document.documentElement.scrollWidth };
}"""
# The time a condition can take before the check fails. It is a limit, not a sleep.
WAIT_MS = 3000


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class DayGridScrollerBrowserTest(unittest.TestCase):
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

    def open(self, state, width=390, height=844, **options):
        options.setdefault("viewport", {"width": width, "height": height})
        context = self.browser.new_context(**options, timezone_id="UTC")
        self.addCleanup(context.close)
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        page.goto(f"{SKETCH}#{state}")
        wait_for_geist(page)
        section = page.locator(f'section[data-state="{state}"]')
        expect(section).to_be_visible()
        return page, section

    def wait_until(self, page, condition, message, arg=None):
        try:
            page.wait_for_function(condition, arg=arg, timeout=WAIT_MS)
        except PlaywrightTimeout:
            self.fail(message)

    def day(self, section, date):
        return section.get_by_role("img", name=re.compile(f"^{date}, "))

    def hint_of(self, day):
        return day.get_attribute("aria-label").replace(", ", ": ", 1)

    def scroll_left(self, section):
        return section.locator(".day_scroll").evaluate("box => box.scrollLeft")

    def focused_hint(self, page):
        return page.evaluate("() => document.activeElement.getAttribute('aria-label').replace(', ', ': ')")

    def screens(self):
        screens = [{"viewport": {"width": w, "height": h}} for w, h in SIZES]
        screens += [{k: v for k, v in self.playwright.devices[name].items() if k != "default_browser_type"} for name in DEVICES]
        return screens + [{"viewport": {"width": w, "height": h}, **DUO} for w, h in ((466, 678), (890, 626))]

    def check_screen(self, seen, fixed, action):
        for name in ("day", "tip"):
            self.assertIsNotNone(seen[name], f"No {name} shows after {action}.")
            left, top, right, bottom = seen[name]
            self.assertTrue(left >= 0 and top >= 0 and right <= seen["width"] and bottom <= seen["height"],
                            f"After {action}, the {name} is outside the screen: {seen[name]}")
        for before, after in zip(fixed or [], seen["fixed"]):
            self.assertLessEqual(max(abs(a - b) for a, b in zip(before, after)), 1, f"A fixed element moved after {action}.")
        self.assertLess(seen["shift"], 0.1, f"The layout shift after {action} is {seen['shift']}.")
        self.assertLessEqual(seen["page"], seen["width"], f"The page scrolls sideways after {action}.")

    def swipe(self, page, start, *legs):
        touch = page.context.new_cdp_session(page)
        x, y = start
        touch.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": x, "y": y}]})
        for dx, dy in legs:
            for step in range(1, 11):
                touch.send("Input.dispatchTouchEvent", {"type": "touchMove", "touchPoints": [{"x": x + dx * step / 10, "y": y + dy * step / 10}]})
            x, y = x + dx, y + dy
        touch.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})

    def middle(self, locator):
        box = locator.bounding_box()
        return box["x"] + box["width"] / 2, box["y"] + box["height"] / 2

    def test_the_grid_opens_at_the_newest_end(self):
        page, section = self.open("newest")
        at_end = section.locator(".day_scroll").evaluate("box => box.scrollWidth - box.clientWidth - box.scrollLeft")
        self.assertGreater(section.locator(".day_scroll").evaluate("box => box.scrollWidth - box.clientWidth"), 0)
        self.assertLessEqual(at_end, 1)
        expect(self.day(section, "Wed 2 Dec 2026")).to_be_in_viewport()

    def test_a_drag_of_the_thumb_and_a_press_on_the_track_scroll_the_grid(self):
        page, section = self.open("newest")
        thumb = section.locator(".day_thumb").bounding_box()
        start = self.scroll_left(section)
        page.mouse.move(thumb["x"] + thumb["width"] / 2, thumb["y"] + thumb["height"] / 2)
        page.mouse.down()
        page.mouse.move(thumb["x"] + thumb["width"] / 2 - 60, thumb["y"] + thumb["height"] / 2)
        page.mouse.up()
        self.wait_until(page, "([box, start]) => box.scrollLeft < start", "A drag of the thumb to the left did not scroll the grid.",
                        [section.locator(".day_scroll").element_handle(), start])
        dragged = self.scroll_left(section)
        width = section.locator(".day_scroll").evaluate("box => box.clientWidth")
        track = section.locator(".day_bar").bounding_box()
        page.mouse.click(track["x"] + 2, track["y"] + track["height"] / 2)
        self.assertAlmostEqual(self.scroll_left(section), max(0, dragged - width), delta=1)

    def test_a_vertical_wheel_scrolls_the_grid_sideways_while_it_has_room(self):
        page, section = self.open("newest", 844, 390)
        box = section.locator(".day_scroll")
        day = self.day(section, "Tue 1 Dec 2026")
        day.hover()
        # At the newest end the grid has no room to the right, so the page takes the wheel.
        page.mouse.wheel(0, 100)
        self.wait_until(page, "() => scrollY > 0", "At the end of the grid, the wheel did not scroll the page.")
        self.assertLessEqual(box.evaluate("box => box.scrollWidth - box.clientWidth - box.scrollLeft"), 1)
        page_y = page.evaluate("scrollY")
        start = self.scroll_left(section)
        day.hover()
        page.mouse.wheel(0, -100)
        self.wait_until(page, "([box, start]) => box.scrollLeft < start", "A wheel up did not scroll the grid to the left.",
                        [box.element_handle(), start])
        self.assertEqual(page.evaluate("scrollY"), page_y)

    def test_the_hint_shows_on_hover_and_on_keyboard_focus(self):
        page, section = self.open("newest")
        tip = section.locator(".day_tip")
        expect(tip).to_be_hidden()
        day = self.day(section, "Tue 1 Dec 2026")
        day.hover()
        expect(tip).to_be_visible()
        expect(tip).to_have_text(self.hint_of(day))
        page.mouse.move(0, 0)
        expect(tip).to_be_hidden()
        page.keyboard.press("Tab")
        expect(section.get_by_role("img", name=re.compile("^Wed 2 Dec 2026, "))).to_be_focused()
        expect(tip).to_have_text(self.focused_hint(page))
        page.keyboard.press("ArrowUp")
        expect(tip).to_have_text(self.hint_of(day))
        page, section = self.open("focused")
        expect(section.locator(".day_tip")).to_have_text(self.focused_hint(page))
        page, section = self.open("hover")
        expect(section.locator(".day_tip")).to_have_text(self.hint_of(self.day(section, "Wed 2 Dec 2026")))

    def test_the_first_tab_goes_to_the_newest_day(self):
        # The state `focused` must not take the focus while the kit still shows every state.
        for width, height in SIZES:
            for state in ("newest", "oldest"):
                with self.subTest(width=width, state=state):
                    page, section = self.open(state, width, height)
                    page.keyboard.press("Tab")
                    expect(self.day(section, "Wed 2 Dec 2026")).to_be_focused()

    def test_a_click_enter_and_space_show_nothing_new(self):
        page, section = self.open("newest")
        tip = section.locator(".day_tip")
        day = self.day(section, "Tue 1 Dec 2026")
        day.hover()
        expect(tip).to_have_text(self.hint_of(day))
        before = page.evaluate("() => [location.href, document.activeElement.tagName, document.querySelectorAll('*').length]")
        day.click()
        expect(tip).to_have_text(self.hint_of(day))
        self.assertEqual(page.evaluate("() => [location.href, document.activeElement.tagName, document.querySelectorAll('*').length]"), before)
        page.mouse.move(0, 0)
        page.keyboard.press("Tab")
        hint = self.focused_hint(page)
        expect(tip).to_have_text(hint)
        before = page.evaluate("() => [location.href, document.activeElement.ariaLabel, document.querySelectorAll('*').length, scrollY]")
        for key in ("Enter", "Space"):
            with self.subTest(key=key):
                page.keyboard.press(key)
                expect(tip).to_have_text(hint)
                self.assertEqual(page.evaluate("() => [location.href, document.activeElement.ariaLabel, document.querySelectorAll('*').length, scrollY]"), before)

    def test_escape_hides_the_hint(self):
        page, section = self.open("newest")
        tip = section.locator(".day_tip")
        self.day(section, "Tue 1 Dec 2026").hover()
        expect(tip).to_be_visible()
        page.keyboard.press("Escape")
        expect(tip).to_be_hidden()
        page.mouse.move(0, 0)
        page.keyboard.press("Tab")
        expect(tip).to_be_visible()
        page.keyboard.press("Escape")
        expect(tip).to_be_hidden()

    def test_a_key_that_scrolls_the_grid_under_a_still_pointer_keeps_the_hint_on_the_focused_day(self):
        # Finding 1 of the review of d338649.
        page, section = self.open("focused")
        tip = section.locator(".day_tip")
        box = section.locator(".day_scroll")
        page.mouse.move(200, 200)
        expect(tip).to_be_visible()
        page.evaluate("() => { window.overs = 0; document.addEventListener('pointerover', () => { window.overs += 1; }); }")
        for step in range(3):
            with self.subTest(step=step):
                start = self.scroll_left(section)
                overs = page.evaluate("overs")
                page.keyboard.press("ArrowLeft")
                self.wait_until(page, "([box, start]) => box.scrollLeft < start", "ArrowLeft did not scroll the grid.", [box.element_handle(), start])
                # The scroll moves a new day under the still pointer, and the browser then sends a pointerover.
                self.wait_until(page, "overs => window.overs > overs", "No pointerover came after the scroll.", overs)
                expect(tip).to_have_text(self.focused_hint(page))
        page.mouse.move(203, 200)
        under = page.evaluate("() => document.elementFromPoint(203, 200).closest('.day_cell').getAttribute('aria-label').replace(', ', ': ')")
        expect(tip).to_have_text(under)

    def test_the_hint_stays_on_the_screen_after_a_page_scroll(self):
        # Finding 2 of the review of d338649.
        page, section = self.open("newest", 844, 390)
        tip = section.locator(".day_tip")
        day = self.day(section, "Tue 1 Dec 2026")
        inside = "tip => { const r = tip.getBoundingClientRect(); return !tip.hidden && r.top >= 0 && r.bottom <= innerHeight; }"
        with self.subTest(case="hover after the scroll"):
            page.evaluate("() => scrollTo(0, document.documentElement.scrollHeight)")
            self.wait_until(page, "() => scrollY > 0", "The page does not scroll at 844x390.")
            day.hover()
            expect(tip).to_have_text(self.hint_of(day))
            self.assertTrue(tip.evaluate(inside), f"The hint is outside the screen: {tip.bounding_box()}")
        with self.subTest(case="scroll under the hint"):
            page.mouse.move(0, 0)
            page.evaluate("() => scrollTo(0, 0)")
            self.wait_until(page, "() => scrollY === 0", "The page did not scroll to the top.")
            day.hover()
            expect(tip).to_have_text(self.hint_of(day))
            page.evaluate("() => scrollTo(0, document.documentElement.scrollHeight)")
            self.wait_until(page, inside, "After the page scroll, the hint is outside the screen.", tip.element_handle())

    def test_keyboard_focus_and_its_hint_stay_on_the_screen(self):
        # Finding 1 of the review of fc99d2d: at 844x390, ArrowDown took the focus below the screen.
        for options in self.screens():
            with self.subTest(screen=f"{options['viewport']['width']}x{options['viewport']['height']}"):
                page, section = self.open("newest", **options)
                page.evaluate(WATCH_SHIFT)
                fixed = None
                for key in ("Tab", "ArrowLeft", "ArrowDown", "ArrowDown", "ArrowDown", "ArrowDown"):
                    page.keyboard.press(key)
                    seen = page.evaluate(MEASURE, page.evaluate_handle("document.activeElement"))
                    self.check_screen(seen, fixed, key)
                    fixed = seen["fixed"]
                expect(section.get_by_role("img", name=re.compile("^Sun 29 Nov 2026, "))).to_be_focused()
                page.keyboard.press("Escape")
                expect(section.locator(".day_tip")).to_be_hidden()
                expect(section.get_by_role("img", name=re.compile("^Sun 29 Nov 2026, "))).to_be_focused()

    def test_no_state_has_a_legend(self):
        for state in STATES:
            with self.subTest(state=state):
                _, section = self.open(state)
                self.assertGreater(section.locator('.day_grid [style*="--level"]').count(), 0)
                self.assertEqual(section.locator('[style*="--level"]:not(.day_grid *)').count(), 0)
                self.assertNotRegex(section.inner_text(), r"\b(Less|More)\b")

    def test_a_tap_shows_the_hint_and_a_tap_outside_or_a_scroll_hides_it(self):
        page, section = self.open("newest", has_touch=True, is_mobile=True)
        tip = section.locator(".day_tip")
        first = self.day(section, "Tue 1 Dec 2026")
        first.tap()
        expect(tip).to_be_visible()
        expect(tip).to_have_text(self.hint_of(first))
        self.assertEqual(page.evaluate("document.activeElement.tagName"), "BODY")
        for name, outside in (("title", section.get_by_role("heading")), ("weekday label", section.locator(".day_label", has_text="Wed")),
                              ("bar", section.locator(".day_thumb"))):
            with self.subTest(outside=name):
                first.tap()
                expect(tip).to_be_visible()
                outside.tap()
                expect(tip).to_be_hidden()
        first.tap()
        expect(tip).to_be_visible()
        start = self.scroll_left(section)
        self.swipe(page, self.middle(self.day(section, "Fri 13 Nov 2026")), (150, 0))
        self.wait_until(page, "([box, start]) => box.scrollLeft < start", "A swipe did not scroll the grid.",
                        [section.locator(".day_scroll").element_handle(), start])
        expect(tip).to_be_hidden()

    def test_a_drag_of_the_thumb_keeps_the_hint_of_a_tapped_day_in_view(self):
        page, section = self.open("newest", has_touch=True, is_mobile=True)
        day = self.day(section, "Tue 17 Nov 2026")
        day.tap()
        start = self.scroll_left(section)
        self.swipe(page, self.middle(section.locator(".day_thumb")), (-12, 0))
        self.wait_until(page, "([box, start]) => box.scrollLeft < start && !box.parentElement.querySelector('.dragging')", "The drag did not scroll the grid and end.",
                        [section.locator(".day_scroll").element_handle(), start])
        tip = section.locator(".day_tip")
        expect(tip).to_be_visible()
        expect(tip).to_have_text(self.hint_of(day))

    def test_a_drag_of_the_thumb_that_turns_back_keeps_the_hint_of_a_tapped_day(self):
        page, section = self.open("newest", has_touch=True, is_mobile=True)
        day = self.day(section, "Tue 27 Oct 2026")
        day.tap()
        tip = section.locator(".day_tip")
        expect(tip).to_be_visible()
        page.evaluate("() => { window.ends = 0; document.addEventListener('touchend', () => { window.ends += 1; }); }")
        self.swipe(page, self.middle(section.locator(".day_thumb")), (-20, 0), (18, 0))
        self.wait_until(page, "() => window.ends === 1", "The drag did not end.")
        expect(tip).to_be_visible()
        expect(tip).to_have_text(self.hint_of(day))

    def test_a_page_scroll_that_takes_the_tapped_day_out_of_view_hides_the_hint(self):
        page, section = self.open("newest", 390, 300, has_touch=True, is_mobile=True)
        tip = section.locator(".day_tip")
        day = self.day(section, "Mon 30 Nov 2026")
        day.tap()
        expect(tip).to_be_visible()
        page.evaluate("() => scrollTo(0, document.documentElement.scrollHeight)")
        self.wait_until(page, "day => day.getBoundingClientRect().bottom <= 0", "The day did not leave the screen.", day.element_handle())
        expect(tip).to_be_hidden()

    def test_a_swipe_shows_no_hint(self):
        page, section = self.open("newest", has_touch=True, is_mobile=True)
        page.evaluate("""() => {
            window.hints = 0;
            const tip = document.querySelector('[data-state="newest"] .day_tip');
            new MutationObserver(() => { if (!tip.hidden) window.hints += 1; }).observe(tip, { attributes: true });
            window.ends = 0;
            for (const name of ['touchend', 'touchcancel']) document.addEventListener(name, () => { window.ends += 1; });
        }""")
        day = self.middle(self.day(section, "Fri 13 Nov 2026"))
        for ends, (name, by) in enumerate((("no room at the newest end", (-100, 0)), ("room", (150, 0))), 1):
            with self.subTest(swipe=name):
                start = self.scroll_left(section)
                self.swipe(page, day, by)
                self.wait_until(page, "ends => window.ends === ends", "The swipe did not end.", ends)
                if name == "room":
                    self.wait_until(page, "([box, start]) => box.scrollLeft < start", "A swipe did not scroll the grid.",
                                    [section.locator(".day_scroll").element_handle(), start])
                self.assertEqual(page.evaluate("hints"), 0)
                expect(section.locator(".day_tip")).to_be_hidden()
        self.day(section, "Fri 13 Nov 2026").tap()
        self.wait_until(page, "() => window.hints > 0", "A tap after the swipes did not show the hint.")

    def test_a_tapped_day_and_its_hint_stay_on_the_screen(self):
        for options in self.screens():
            with self.subTest(screen=f"{options['viewport']['width']}x{options['viewport']['height']}"):
                page, section = self.open("newest", **{**options, "has_touch": True})
                tip = section.locator(".day_tip")
                page.evaluate(WATCH_SHIFT)
                fixed = None
                before = page.evaluate("() => [location.href, document.activeElement.tagName]")
                for date in ("Wed 2 Dec 2026", "Mon 23 Nov 2026"):
                    day = self.day(section, date)
                    day.tap()
                    expect(tip).to_have_text(self.hint_of(day))
                    seen = page.evaluate(MEASURE, day.element_handle())
                    self.check_screen(seen, fixed, f"a tap on {date}")
                    fixed = seen["fixed"]
                    self.assertEqual(page.evaluate("() => [location.href, document.activeElement.tagName]"), before)
                page.keyboard.press("Escape")
                expect(tip).to_be_hidden()

    def test_the_page_never_scrolls_sideways(self):
        for width, height in ((390, 844), (820, 1180), (1280, 800), (1920, 1080)):
            for state in STATES:
                with self.subTest(width=width, state=state):
                    page, _ = self.open(state, width, height)
                    self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), width)


if __name__ == "__main__":
    unittest.main()
