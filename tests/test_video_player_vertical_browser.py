"""Browser checks of the tall frame of the video-player sketch, in the headless Chromium of Playwright.

The tall frame shows a video whose picture is 9:16. Its picture keeps that shape at each size, and no control or word leaves the frame.
The link to the site of the video ends in a toast. The toast covers no control, in a small window and beside a tall frame.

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

ROOT = pathlib.Path(__file__).parents[1]
SKETCH = pathlib.Path(os.environ.get("VIDEO_PLAYER_SKETCH", ROOT / "patterns" / "media" / "video-player" / "sketch.html")).as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"

SIZES = ((320, 568), (390, 844), (430, 932), (844, 390), (768, 1024), (1024, 768), (1280, 800), (1440, 900))
TALL_STATES = ("vertical-paused", "vertical-controls", "vertical-playing", "vertical-captions", "vertical-long-text")

SHOWN_CONTROLS = """() => [...document.querySelectorAll('.vp_wrap :is(button, a[href], [role="slider"])')].filter(node => !node.closest('.vp_layer')).map(node => {
    const box = node.getBoundingClientRect(), style = getComputedStyle(node);
    let opacity = 1;
    for (let up = node; up; up = up.parentElement) opacity *= Number(getComputedStyle(up).opacity);
    const shown = box.width > 0 && box.height > 0 && style.visibility !== 'hidden' && opacity > 0.05 && !node.closest('[hidden]');
    return { shown, name: node.getAttribute('aria-label') || node.textContent.trim(), box: [box.left, box.top, box.right, box.bottom] };
}).filter(control => control.shown)"""

WORDS = """() => [...document.querySelectorAll('.vp_wrap :is(.vp_title, .vp_time, [data-caption], .vp_wait)')].filter(node => node.getClientRects().length && !node.closest('[hidden]') && getComputedStyle(node).visibility !== 'hidden').map(node => {
    const box = node.getBoundingClientRect();
    return { name: node.className, box: [box.left, box.top, box.right, box.bottom], clipped: node.scrollHeight > node.clientHeight + 1 || node.scrollWidth > node.clientWidth + 1, text: node.textContent.trim() };
})"""


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


def overlap(a, b):
    return min(a[2], b[2]) > max(a[0], b[0]) + 0.5 and min(a[3], b[3]) > max(a[1], b[1]) + 0.5


def inside(inner, outer, slack=1.5):
    return inner[0] >= outer[0] - slack and inner[1] >= outer[1] - slack and inner[2] <= outer[2] + slack and inner[3] <= outer[3] + slack


class VerticalVideoPlayerBrowserTest(unittest.TestCase):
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

    def open_state(self, state, width, height, touch=True, dark=False, reduced=True):
        context = self.browser.new_context(viewport={"width": width, "height": height}, timezone_id="UTC", has_touch=touch, reduced_motion="reduce" if reduced else "no-preference")
        self.addCleanup(context.close)
        page = context.new_page()
        page.goto(f"{SKETCH}#{state}")
        if dark:
            page.evaluate("document.documentElement.dataset.theme = 'dark'")
        expect(page.locator(f'section[data-state="{state}"] .vp')).to_be_visible()
        return page

    def touch_for(self, width):
        return width < 1280

    def test_the_picture_keeps_the_shape_9_by_16_at_each_size_in_light_and_dark(self):
        for dark in (False, True):
            for width, height in SIZES:
                for state in TALL_STATES:
                    with self.subTest(state=state, width=width, height=height, dark=dark):
                        page = self.open_state(state, width, height, self.touch_for(width), dark)
                        expect(page.locator(".vp_wrap[data-tall]")).to_have_count(1)
                        frame = page.locator(".vp").bounding_box()
                        self.assertAlmostEqual(frame["width"] / frame["height"], 9 / 16, delta=0.01)
                        self.assertGreaterEqual(frame["x"], 0)
                        self.assertGreaterEqual(frame["y"], 0)
                        self.assertLessEqual(frame["x"] + frame["width"], width)
                        self.assertLessEqual(frame["y"] + frame["height"], height + 0.5, "the frame is taller than the window")
                        picture = page.locator(".vp_picture")
                        self.assertEqual(picture.get_attribute("viewBox"), "0 0 90 160")
                        self.assertEqual(picture.get_attribute("preserveAspectRatio"), "xMidYMid meet")
                        shown = picture.bounding_box()
                        self.assertAlmostEqual(shown["width"] / shown["height"], 9 / 16, delta=0.01)
                        self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), width, "the page scrolls sideways")

    def test_no_control_and_no_word_leaves_the_frame(self):
        for width, height in SIZES:
            for state in TALL_STATES:
                with self.subTest(state=state, width=width, height=height):
                    page = self.open_state(state, width, height, self.touch_for(width))
                    frame = page.locator(".vp").bounding_box()
                    frame_box = [frame["x"], frame["y"], frame["x"] + frame["width"], frame["y"] + frame["height"]]
                    controls = page.evaluate(SHOWN_CONTROLS)
                    self.assertTrue(controls, "the state shows no control")
                    for control in controls:
                        self.assertTrue(inside(control["box"], frame_box), f"{control['name']} leaves the frame")
                    for word in page.evaluate(WORDS):
                        self.assertTrue(inside(word["box"], frame_box), f"{word['text']} leaves the frame")
                        if state != "vertical-long-text":
                            self.assertFalse(word["clipped"], f"{word['text']} is cut")

    def test_a_long_title_stops_at_line_2_and_never_goes_under_the_link(self):
        for width, height in SIZES:
            with self.subTest(width=width, height=height):
                page = self.open_state("vertical-long-text", width, height, self.touch_for(width))
                title = page.locator(".vp_info .vp_title").bounding_box()
                link = page.locator(".vp_info .vp_site").bounding_box()
                self.assertLessEqual(title["x"] + title["width"], link["x"] + 1)
                line = page.evaluate("parseFloat(getComputedStyle(document.querySelector('.vp_info .vp_title')).lineHeight)")
                self.assertLessEqual(title["height"], 2 * line + 1)

    def test_each_control_has_a_target_of_44_px_and_a_name(self):
        for width, height in SIZES:
            for state in ("vertical-paused", "vertical-controls"):
                with self.subTest(state=state, width=width):
                    page = self.open_state(state, width, height, self.touch_for(width))
                    for control in page.evaluate(SHOWN_CONTROLS):
                        self.assertTrue(control["name"], "a control has no name")
                        self.assertGreaterEqual(control["box"][2] - control["box"][0], 43.5, control["name"])
                        self.assertGreaterEqual(control["box"][3] - control["box"][1], 43.5, control["name"])

    def test_at_rest_the_picture_shows_the_title_the_link_and_the_thin_line_only(self):
        for width, height in ((390, 844), (844, 390), (768, 1024), (1280, 800)):
            with self.subTest(width=width):
                page = self.open_state("vertical-paused", width, height, self.touch_for(width))
                names = sorted(control["name"] for control in page.evaluate(SHOWN_CONTROLS))
                self.assertEqual(names, ["Watch on the video site"])
                expect(page.locator(".vp_info .vp_title")).to_be_visible()
                expect(page.locator(".vp_line")).to_be_visible()
                expect(page.locator(".vp_ui")).to_have_css("opacity", "0")

    def test_a_tap_shows_the_controls_and_hides_the_title_and_the_thin_line(self):
        page = self.open_state("vertical-paused", 390, 844)
        frame = page.locator(".vp").bounding_box()
        page.touchscreen.tap(frame["x"] + frame["width"] / 2, frame["y"] + frame["height"] / 3)
        expect(page.locator(".vp")).to_have_attribute("data-awake", "")
        names = sorted(control["name"] for control in page.evaluate(SHOWN_CONTROLS))
        self.assertEqual(names, ["Play", "Seek", "Settings", "Show captions"])
        expect(page.locator(".vp_info")).to_be_hidden()
        expect(page.locator(".vp_line")).to_be_hidden()
        page.wait_for_timeout(700)
        page.touchscreen.tap(frame["x"] + frame["width"] / 2, frame["y"] + frame["height"] / 3)
        expect(page.locator(".vp")).not_to_have_attribute("data-awake", "")
        expect(page.locator(".vp_info .vp_title")).to_be_visible()

    def test_the_tall_frame_has_no_full_screen_and_no_small_player(self):
        page = self.open_state("vertical-controls", 1280, 800, touch=False)
        names = [control["name"] for control in page.evaluate(SHOWN_CONTROLS)]
        for name in ("Fullscreen", "Small player", "Mute", "Unmute"):
            self.assertNotIn(name, names)
        page.locator(".vp").focus()
        page.keyboard.press("f")
        page.keyboard.press("i")
        expect(page.locator('.vp_wrap[data-mode="page"]')).to_have_count(1)

    def test_a_mouse_shows_the_controls_on_a_move_and_a_click_plays_and_pauses(self):
        page = self.open_state("vertical-paused", 1280, 800, touch=False)
        frame = page.locator(".vp").bounding_box()
        spot = (frame["x"] + frame["width"] / 2, frame["y"] + frame["height"] / 3)
        page.mouse.move(*spot)
        page.mouse.move(spot[0] + 6, spot[1] + 6)
        expect(page.locator(".vp")).to_have_attribute("data-awake", "")
        page.mouse.click(*spot)
        expect(page.locator(".vp[data-run]")).to_have_count(1)
        expect(page.get_by_role("button", name="Pause")).to_be_visible()
        page.mouse.click(*spot)
        expect(page.locator(".vp[data-run]")).to_have_count(0)
        page.mouse.move(frame["x"] + frame["width"] + 60, frame["y"] + 20)
        page.mouse.move(frame["x"] + frame["width"] + 80, frame["y"] + 20)
        expect(page.locator(".vp")).to_have_attribute("data-awake", "")

    def test_a_mouse_hides_the_controls_while_the_video_plays_and_the_pointer_leaves(self):
        page = self.open_state("vertical-controls", 1280, 800, touch=False)
        page.locator('.vp [data-act="play"]').click()
        expect(page.locator(".vp[data-run]")).to_have_count(1)
        frame = page.locator(".vp").bounding_box()
        page.mouse.move(frame["x"] + frame["width"] + 100, frame["y"] + 40)
        page.mouse.move(frame["x"] + frame["width"] + 120, frame["y"] + 40)
        expect(page.locator(".vp")).not_to_have_attribute("data-awake", "")
        expect(page.locator(".vp_info .vp_title")).to_be_visible()

    def test_the_keys_and_the_focus_work_in_the_tall_frame(self):
        page = self.open_state("vertical-paused", 1280, 800, touch=False)
        page.locator(".vp").focus()
        page.keyboard.press("k")
        expect(page.locator(".vp[data-run]")).to_have_count(1)
        page.keyboard.press(" ")
        expect(page.locator(".vp[data-run]")).to_have_count(0)
        page.keyboard.press("c")
        expect(page.locator(".vp[data-captions]")).to_have_count(1)
        expect(page.locator("[data-caption]")).to_be_visible()
        page.keyboard.press("ArrowRight")
        self.assertEqual(float(page.locator(".vp").get_attribute("data-seconds")), 5)
        page.keyboard.press("Tab")
        self.assertTrue(page.evaluate("document.activeElement.matches('.vp_wrap button, .vp_wrap a, .vp_wrap [role=slider]')"))
        self.assertTrue(page.evaluate("document.activeElement.matches(':focus-visible')"))
        outline = page.evaluate("getComputedStyle(document.activeElement).outlineStyle")
        self.assertNotEqual(outline, "none")
        expect(page.locator(".vp")).to_be_visible()
        self.assertEqual(page.locator(".vp_info").evaluate("node => getComputedStyle(node).visibility"), "hidden")

    def test_a_control_shows_one_tooltip_inside_the_frame(self):
        page = self.open_state("vertical-controls", 1280, 800, touch=False)
        page.get_by_role("button", name="Settings").hover()
        tips = page.locator(".vp_tooltip[data-open]")
        expect(tips).to_have_count(1)
        tip = tips.bounding_box()
        frame = page.locator(".vp").bounding_box()
        self.assertTrue(inside([tip["x"], tip["y"], tip["x"] + tip["width"], tip["y"] + tip["height"]], [frame["x"], frame["y"], frame["x"] + frame["width"], frame["y"] + frame["height"]]))
        self.assertEqual(page.evaluate("document.querySelectorAll('[title]').length"), 0)

    def test_the_title_and_the_controls_change_at_once_with_reduced_motion(self):
        page = self.open_state("vertical-paused", 390, 844, reduced=True)
        for selector in (".vp_info", ".vp_ui"):
            self.assertEqual(page.locator(selector).evaluate("node => getComputedStyle(node).transitionDuration"), "0s")
        page = self.open_state("vertical-paused", 390, 844, reduced=False)
        self.assertEqual(page.locator(".vp_info").evaluate("node => getComputedStyle(node).transitionDuration"), "0.3s, 0s")

    def test_the_sheets_of_the_tall_frame_come_from_the_library_record(self):
        for width, height in ((390, 844), (844, 390), (1280, 800)):
            with self.subTest(width=width):
                page = self.open_state("vertical-settings", width, height, self.touch_for(width))
                expect(page.locator('.vp_sheet[data-level="settings"]')).to_be_visible()
                page.get_by_role("button", name="Speed").click()
                expect(page.locator('.vp_sheet[data-level="speed"]')).to_be_visible()
                sheet = page.locator('.vp_sheet[data-level="speed"]').bounding_box()
                self.assertLessEqual(sheet["y"] + sheet["height"], height + 0.5)
                self.assertGreaterEqual(sheet["y"], 0)
                page.keyboard.press("Escape")
                expect(page.locator('.vp_sheet[data-level="speed"]')).to_be_hidden()
                page.keyboard.press("Escape")
                expect(page.locator(".vp_layer")).to_be_hidden()

    def test_the_message_of_the_link_covers_no_control_in_a_small_window(self):
        for width, height in ((568, 320), (667, 375), (844, 390), (932, 430)):
            for touch in (True, False):
                with self.subTest(width=width, touch=touch):
                    page = self.open_state("paused", width, height, touch)
                    frame = page.locator(".vp").bounding_box()
                    if touch:
                        page.touchscreen.tap(frame["x"] + frame["width"] / 2, frame["y"] + frame["height"] / 2)
                    page.locator(".vp_site").first.evaluate("node => node.click()")
                    toast = page.locator(".sketch-toast")
                    expect(toast).to_be_visible()
                    tip = toast.bounding_box()
                    tip_box = [tip["x"], tip["y"], tip["x"] + tip["width"], tip["y"] + tip["height"]]
                    for control in page.evaluate(SHOWN_CONTROLS):
                        self.assertFalse(overlap(tip_box, control["box"]), f"the message covers {control['name']}")
                    seek = page.locator(".vp_seek").bounding_box()
                    self.assertFalse(overlap(tip_box, [seek["x"], seek["y"], seek["x"] + seek["width"], seek["y"] + seek["height"]]), "the message covers the seek bar")

    def test_the_message_of_the_link_covers_no_control_beside_a_tall_frame(self):
        for width, height in SIZES:
            for state in ("vertical-paused", "vertical-controls"):
                with self.subTest(state=state, width=width, height=height):
                    page = self.open_state(state, width, height, self.touch_for(width))
                    if state == "vertical-paused":
                        page.locator(".vp_site").first.evaluate("node => node.click()")
                    else:
                        page.get_by_role("button", name="Settings").click()
                        page.get_by_role("link", name="Watch on the video site").click()
                    toast = page.locator(".sketch-toast")
                    expect(toast).to_be_visible()
                    tip = toast.bounding_box()
                    tip_box = [tip["x"], tip["y"], tip["x"] + tip["width"], tip["y"] + tip["height"]]
                    self.assertTrue(inside(tip_box, [0, 0, width, height], 0.5), "the message leaves the window")
                    for control in page.evaluate(SHOWN_CONTROLS):
                        self.assertFalse(overlap(tip_box, control["box"]), f"the message covers {control['name']}")
                    if state == "vertical-controls":
                        page.locator(".vp").evaluate("node => node.setAttribute('data-awake', '')")
                        for control in page.evaluate(SHOWN_CONTROLS):
                            self.assertFalse(overlap(tip_box, control["box"]), f"the message covers {control['name']} after a tap")


if __name__ == "__main__":
    unittest.main()
