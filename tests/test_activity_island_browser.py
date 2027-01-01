import os
import pathlib
import re
import unittest

try:
    from playwright.sync_api import Error as PlaywrightError
    from playwright.sync_api import expect, sync_playwright
except ImportError:
    sync_playwright = None

from browser_fonts import GEIST_FONT_FACE, wait_for_geist

ROOT = pathlib.Path(__file__).parents[1]
SKETCH = (ROOT / "patterns" / "notices" / "activity-island" / "sketch.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class ActivityIslandBrowserTest(unittest.TestCase):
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

    def open(self, state=None, reduced_motion=None, width=390, height=844):
        options = {"viewport": {"width": width, "height": height}}
        if reduced_motion:
            options["reduced_motion"] = reduced_motion
        context = self.browser.new_context(**options)
        self.addCleanup(context.close)
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        self.errors = []
        page.on("pageerror", lambda error: self.errors.append(str(error)))
        page.goto(SKETCH + (f"#{state}" if state else ""))
        wait_for_geist(page)
        return page

    def section(self, page, state):
        return page.locator(f'section[data-state="{state}"]')

    def test_call_state_shows_the_actions_and_compact_shows_the_time(self):
        page = self.open()
        default = self.section(page, "default")
        expect(default).to_be_visible()
        call = default.get_by_role("group", name="Incoming call")
        expect(call).to_contain_text("Mira Chen")
        expect(call.get_by_role("button", name="Decline")).to_be_visible()
        expect(call.get_by_role("button", name="Accept")).to_be_visible()
        expect(call.get_by_role("button", name="Decline")).to_have_css("width", "32px")
        expect(call.get_by_role("button", name="Accept")).to_have_css("width", "32px")
        page.goto(page.url.split("#")[0] + "#compact")
        compact = self.section(page, "compact")
        expect(compact).to_be_visible()
        expect(compact.get_by_role("group", name="The time")).to_contain_text("9:41")
        self.assertEqual(self.errors, [])

    def test_timer_shows_the_time_and_the_digits_are_hidden_from_readers(self):
        page = self.open("timer")
        timer = self.section(page, "timer")
        expect(timer).to_be_visible()
        pill = timer.get_by_role("group", name="Timer")
        expect(pill).to_contain_text("Timer")
        digits = pill.locator(".digits")
        expect(digits).to_have_attribute("aria-hidden", "true")
        expect(digits).to_have_text("2:34")
        timer.get_by_role("button", name="Dismiss").click()
        compact = self.section(page, "compact")
        expect(compact).to_be_visible()
        expect(compact.get_by_role("button", name="Dismiss")).to_be_focused()
        self.assertEqual(self.errors, [])

    def test_music_shows_the_track_and_moving_bars(self):
        page = self.open("music")
        music = self.section(page, "music")
        expect(music).to_be_visible()
        pill = music.get_by_role("group", name="Music")
        expect(pill).to_contain_text("Morning walk")
        expect(pill).to_contain_text("Quiet Hours")
        bars = pill.locator(".bars i")
        expect(bars).to_have_count(4)
        expect(pill.locator(".bars")).to_have_attribute("aria-hidden", "true")
        self.assertEqual(bars.first.evaluate("el => getComputedStyle(el).animationName"), "bar-beat")
        self.assertEqual(self.errors, [])

    def test_error_long_text_and_narrow_screen_hard_cases(self):
        page = self.open("error")
        error = self.section(page, "error")
        expect(error).to_be_visible()
        pill = error.get_by_role("group", name="Call failed")
        expect(pill).to_contain_text("Mira Chen")
        expect(pill.get_by_role("button", name="Retry")).to_be_visible()

        page.goto(page.url.split("#")[0] + "#long-text")
        long_text = self.section(page, "long-text")
        expect(long_text).to_be_visible()
        call = long_text.get_by_role("group", name="Incoming call")
        expect(call.locator(".island-title")).to_contain_text("international accessibility research group")
        box = call.bounding_box()
        self.assertLessEqual(box["width"], 320)
        for name in ("Decline", "Accept"):
            self.assertEqual(call.get_by_role("button", name=name).bounding_box()["width"], 32)

        narrow_page = self.open("narrow-screen", width=320, height=844)
        narrow = self.section(narrow_page, "narrow-screen")
        expect(narrow).to_be_visible()
        scene_box = narrow.bounding_box()
        self.assertLessEqual(scene_box["width"], 320)
        narrow_pill = narrow.get_by_role("group", name="Incoming call")
        pill_box = narrow_pill.bounding_box()
        self.assertLessEqual(pill_box["x"], scene_box["x"] + scene_box["width"])
        self.assertGreaterEqual(pill_box["x"], scene_box["x"])
        self.assertFalse(narrow_page.evaluate("() => document.documentElement.scrollWidth > innerWidth"))
        self.assertEqual(self.errors, [])

    def test_focus_ring_and_reduced_motion_states(self):
        page = self.open("focus")
        focus = self.section(page, "focus")
        expect(focus).to_be_visible()
        accept = focus.get_by_role("button", name="Accept")
        expect(accept).to_have_class("round accept ring")
        self.assertEqual(accept.evaluate("el => getComputedStyle(el).outlineStyle"), "solid")

        calm_page = self.open("reduced-motion", reduced_motion="reduce")
        calm = self.section(calm_page, "reduced-motion")
        expect(calm).to_be_visible()
        bars = calm.get_by_role("group", name="Music").locator(".bars i")
        expect(bars).to_have_count(4)
        self.assertEqual(bars.first.evaluate("el => getComputedStyle(el).animationName"), "none")

        moving_page = self.open("reduced-motion")
        moving = self.section(moving_page, "reduced-motion")
        moving_bars = moving.get_by_role("group", name="Music").locator(".bars i")
        self.assertEqual(moving_bars.first.evaluate("el => getComputedStyle(el).animationName"), "none")
        self.assertEqual(self.errors, [])

    def test_second_activity_pills_sit_side_by_side_and_open_their_activity(self):
        page = self.open("second-activity")
        state = self.section(page, "second-activity")
        expect(state).to_be_visible()
        timer_pill = state.get_by_role("button", name="Open the timer")
        music_pill = state.get_by_role("button", name="Open the track")
        expect(timer_pill).to_be_visible()
        expect(music_pill).to_be_visible()
        timer_box = timer_pill.bounding_box()
        music_box = music_pill.bounding_box()
        self.assertLessEqual(abs(timer_box["y"] - music_box["y"]), 1)
        self.assertLessEqual(timer_box["x"] + timer_box["width"], music_box["x"])
        timer_pill.click()
        timer = self.section(page, "timer")
        expect(timer).to_be_visible()
        expect(timer.get_by_role("group", name="Timer")).to_be_focused()

        page.goto(page.url.split("#")[0] + "#second-activity")
        state = self.section(page, "second-activity")
        state.get_by_role("button", name="Open the track").click()
        music = self.section(page, "music")
        expect(music).to_be_visible()
        expect(music.get_by_role("group", name="Music")).to_be_focused()
        self.assertEqual(self.errors, [])

    def test_chips_and_pill_buttons_change_the_activity_and_keep_focus(self):
        page = self.open()
        default = self.section(page, "default")
        default.get_by_role("button", name="Timer").click()
        timer = self.section(page, "timer")
        expect(timer).to_be_visible()
        expect(page).to_have_url(re.compile(r"#timer$"))
        expect(timer.get_by_role("button", name="Timer")).to_be_focused()
        timer.get_by_role("button", name="Music").click()
        music = self.section(page, "music")
        expect(music).to_be_visible()
        expect(music.get_by_role("button", name="Music")).to_be_focused()
        music.get_by_role("button", name="Dismiss").click()
        compact = self.section(page, "compact")
        expect(compact).to_be_visible()
        expect(compact.get_by_role("button", name="Dismiss")).to_be_focused()
        compact.get_by_role("button", name="Call").click()
        default = self.section(page, "default")
        expect(default).to_be_visible()
        default.get_by_role("button", name="Accept").click()
        compact = self.section(page, "compact")
        expect(compact).to_be_visible()
        expect(compact.get_by_role("group", name="The time")).to_be_focused()
        compact.get_by_role("button", name="Call").click()
        self.section(page, "default").get_by_role("button", name="Decline").click()
        compact = self.section(page, "compact")
        expect(compact).to_be_visible()
        expect(compact.get_by_role("group", name="The time")).to_be_focused()
        compact.get_by_role("button", name="Call").click()
        expect(self.section(page, "default")).to_be_visible()
        page.goto(page.url.split("#")[0] + "#error")
        error = self.section(page, "error")
        error.get_by_role("button", name="Retry").click()
        default = self.section(page, "default")
        expect(default).to_be_visible()
        expect(default.get_by_role("group", name="Incoming call")).to_be_focused()
        self.assertEqual(self.errors, [])

    def test_reduced_motion_changes_the_state_without_the_size_animation(self):
        page = self.open(reduced_motion="reduce")
        default = self.section(page, "default")
        default.get_by_role("button", name="Timer").click()
        timer = self.section(page, "timer")
        expect(timer).to_be_visible()
        expect(timer.locator(".island.morphing")).to_have_count(0)
        self.assertEqual(self.errors, [])


if __name__ == "__main__":
    unittest.main()
