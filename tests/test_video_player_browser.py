"""Browser checks of the video-player sketch, in the headless Chromium of Playwright.

A change of the address draws a new state without a reload. The kit must then draw its frame, panels and icons again.

At most one tooltip is open at any time. The kit shows a tooltip for each anchor that holds the pointer or the focus (assets/sketch.css:680), so the sketch keeps one tooltip for the whole player.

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


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class VideoPlayerBrowserTest(unittest.TestCase):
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

    def test_each_state_keeps_its_frame_and_icons_after_an_address_change(self):
        page = self.browser.new_page(viewport={"width": 1280, "height": 800})
        self.addCleanup(page.close)
        page.goto(SKETCH)
        states = page.evaluate("[...document.querySelectorAll('section[data-state]')].map(section => section.dataset.state)")
        self.assertTrue(states)
        for state in states[1:] + states[:1]:
            with self.subTest(state=state):
                page.evaluate("state => { location.hash = state; }", state)
                section = page.locator(f'section[data-state="{state}"]')
                expect(section.locator(".vp > .sketch-outline")).to_have_count(1)
                expect(section.locator("i[data-icon], i[data-glyph]")).to_have_count(0)

    def test_small_player_is_16_by_9_and_shows_controls_over_the_picture(self):
        for width, height, wide in [(1280, 800, 320), (390, 844, 250)]:
            page = self.browser.new_page(viewport={"width": width, "height": height})
            self.addCleanup(page.close)
            page.goto(SKETCH + "#miniplayer")
            frame = page.locator(".vp")
            box = frame.bounding_box()
            self.assertAlmostEqual(box["width"] / box["height"], 16 / 9, delta=0.02)
            self.assertGreaterEqual(box["width"], 240)
            self.assertLessEqual(box["width"], 320)
            self.assertAlmostEqual(box["x"] + box["width"], width - 16, delta=1)
            self.assertAlmostEqual(box["y"] + box["height"], height - 16, delta=1)
            page.wait_for_function("!document.querySelector('.vp').hasAttribute('data-awake')")
            expect(page.locator(".vp_row")).to_have_css("opacity", "0")
            page.mouse.move(box["x"] + box["width"] / 2, box["y"] + 12)
            for name in ("Back to page", "Close small player", "Pause"):
                expect(page.locator(f'.vp [aria-label="{name}"]')).to_be_visible()
            expect(page.locator(".vp_row")).to_have_css("opacity", "1")
            expect(page.locator(".vp_dock")).to_contain_text("Playing in the small player")

    def test_small_player_goes_back_to_the_page(self):
        page = self.browser.new_page(viewport={"width": 1280, "height": 800})
        self.addCleanup(page.close)
        page.goto(SKETCH + "#miniplayer")
        page.mouse.move(1100, 700)
        page.locator('.vp [data-act="expand"]').click()
        expect(page.locator('.vp_wrap[data-mode="page"]')).to_have_count(1)
        page.keyboard.press("i")
        expect(page.locator('.vp_wrap[data-mode="mini"]')).to_have_count(1)
        box = page.locator(".vp").bounding_box()
        spot = (box["x"] + box["width"] * 0.8, box["y"] + box["height"] * 0.7)
        page.mouse.move(*spot)
        page.mouse.dblclick(*spot)
        expect(page.locator('.vp_wrap[data-mode="page"]')).to_have_count(1)

    def test_the_keys_work_in_the_small_player_and_the_key_i_gives_the_focus_back(self):
        page = self.browser.new_page(viewport={"width": 1280, "height": 800})
        self.addCleanup(page.close)
        page.goto(SKETCH + "#paused")
        page.locator('.vp [data-act="mini"]').click()
        expect(page.locator('.vp_wrap[data-mode="mini"]')).to_have_count(1)
        expect(page.locator('.vp [data-act="play"]')).to_be_focused()
        page.keyboard.press("k")
        expect(page.locator('.vp[data-run]')).to_have_count(1)
        page.keyboard.press(" ")
        expect(page.locator('.vp[data-run]')).to_have_count(0)
        seconds = float(page.locator(".vp").get_attribute("data-seconds"))
        page.keyboard.press("ArrowRight")
        self.assertEqual(float(page.locator(".vp").get_attribute("data-seconds")), seconds + 5)
        page.keyboard.press("ArrowLeft")
        self.assertEqual(float(page.locator(".vp").get_attribute("data-seconds")), seconds)
        page.keyboard.press("i")
        expect(page.locator('.vp_wrap[data-mode="page"]')).to_have_count(1)
        expect(page.locator('.vp [data-act="mini"]')).to_be_focused()
        page.keyboard.press("i")
        expect(page.locator('.vp_wrap[data-mode="mini"]')).to_have_count(1)
        expect(page.locator('.vp [data-act="play"]')).to_be_focused()
        page.keyboard.press("i")
        expect(page.locator('.vp_wrap[data-mode="page"]')).to_have_count(1)
        self.assertTrue(page.evaluate("!!document.activeElement.closest('.vp')"))

    def test_the_key_i_opens_no_small_player_in_a_narrow_frame(self):
        page = self.browser.new_page(viewport={"width": 390, "height": 844})
        self.addCleanup(page.close)
        page.goto(SKETCH + "#paused")
        page.locator('.vp [data-act="play"]').focus()
        page.keyboard.press("i")
        expect(page.locator('.vp_wrap[data-mode="page"]')).to_have_count(1)
        expect(page.locator('.vp [data-act="play"]')).to_be_focused()

    def test_the_first_tap_shows_the_hidden_controls_and_presses_none(self):
        context = self.browser.new_context(viewport={"width": 390, "height": 844}, has_touch=True, is_mobile=True)
        self.addCleanup(context.close)
        page = context.new_page()
        page.goto(SKETCH + "#controls-hidden")
        page.wait_for_function("!document.querySelector('.vp').hasAttribute('data-awake')")
        box = page.locator('.vp [data-act="captions"]').bounding_box()
        spot = (box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)
        page.touchscreen.tap(*spot)
        expect(page.locator(".vp[data-awake]")).to_have_count(1)
        expect(page.locator(".vp[data-captions]")).to_have_count(0)
        page.touchscreen.tap(*spot)
        expect(page.locator(".vp[data-captions]")).to_have_count(1)

    def test_the_first_tap_in_the_small_player_shows_the_controls_and_closes_nothing(self):
        context = self.browser.new_context(viewport={"width": 390, "height": 844}, has_touch=True, is_mobile=True)
        self.addCleanup(context.close)
        page = context.new_page()
        page.goto(SKETCH + "#miniplayer")
        page.wait_for_function("!document.querySelector('.vp').hasAttribute('data-awake')")
        box = page.locator('.vp [data-act="close-mini"]').bounding_box()
        spot = (box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)
        page.touchscreen.tap(*spot)
        expect(page.locator(".vp[data-awake]")).to_have_count(1)
        expect(page.locator('.vp_wrap[data-mode="mini"]')).to_have_count(1)
        expect(page.locator(".vp[data-run]")).to_have_count(1)
        page.touchscreen.tap(*spot)
        expect(page.locator('.vp_wrap[data-mode="page"]')).to_have_count(1)
        expect(page.locator(".vp[data-run]")).to_have_count(0)

    def test_speed_list_has_a_panel_after_an_address_change(self):
        page = self.browser.new_page(viewport={"width": 1280, "height": 800})
        self.addCleanup(page.close)
        page.goto(SKETCH)
        page.evaluate("location.hash = 'speed-list'")
        menu = page.locator('section[data-state="speed-list"] .sketch-menu')
        expect(menu).to_be_visible()
        expect(menu.locator(":scope > .sketch-outline")).to_be_visible()


OPEN_TOOLTIPS = r"""() => [...document.querySelectorAll('[role="tooltip"], .sketch-tooltip')].filter(tip => {
    const style = getComputedStyle(tip), box = tip.getBoundingClientRect();
    return style.visibility !== 'hidden' && style.display !== 'none' && Number(style.opacity) > 0 && box.width > 0 && box.height > 0;
}).map(tip => tip.textContent.trim().replace(/\s+/g, ' '))"""

CONTROLS = """() => [...document.querySelectorAll('button, a[href], [role="slider"][tabindex]')].map((control, at) => {
    control.dataset.probe = at;
    const box = control.getBoundingClientRect(), style = getComputedStyle(control);
    let opacity = 1;
    for (let node = control; node; node = node.parentElement) opacity *= Number(getComputedStyle(node).opacity);
    const seen = box.width > 0 && box.height > 0 && style.visibility !== 'hidden' && opacity > 0 && !control.closest('[hidden], .sketch-menu');
    return { at, seen, name: control.getAttribute('aria-label') || control.textContent.trim(), tip: control.dataset.tip || '', worded: control.tagName === 'A' && control.innerText.trim() !== '', disabled: control.disabled === true, box: [box.left, box.top, box.right, box.bottom] };
}).filter(control => control.seen)"""

FRAME = "at => { const box = document.querySelector(`[data-probe=\"${at}\"]`).closest('.vp, .vp_dock, .vp_info').getBoundingClientRect(); return [box.left, box.top, box.right, box.bottom]; }"
TOOLTIP_BOX = "() => { const box = document.querySelector('.vp_tooltip').getBoundingClientRect(); return [box.left, box.top, box.right, box.bottom]; }"


def overlap(first, second):
    return min(first[2], second[2]) - max(first[0], second[0]) > 0.5 and min(first[3], second[3]) - max(first[1], second[1]) > 0.5


class OneTooltipBrowserTest(unittest.TestCase):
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

    def open_state(self, state, width=1280, height=800):
        page = self.browser.new_page(viewport={"width": width, "height": height}, timezone_id="UTC")
        self.addCleanup(page.close)
        page.goto(f"{SKETCH}#{state}")
        expect(page.locator(f'section[data-state="{state}"] .vp')).to_be_visible()
        if width < 520 and state != "miniplayer":
            page.evaluate("document.querySelector('.vp').removeAttribute('data-run')")
            if not page.evaluate("document.querySelector('.vp').hasAttribute('data-awake')"):
                box = page.locator(".vp").bounding_box()
                page.mouse.click(box["x"] + box["width"] / 2, box["y"] + box["height"] / 3)
            expect(page.locator(".vp")).to_have_attribute("data-awake", "")
        page.mouse.move(0, 0)
        return page

    def tooltips(self, page):
        return page.evaluate(OPEN_TOOLTIPS)

    def test_the_owner_sequence_shows_one_tooltip(self):
        page = self.open_state("paused")
        page.click('[data-act="speed"]')
        self.assertEqual(self.tooltips(page), [])
        page.click('[data-speed-value="4"]')
        page.hover('.vp [data-act="captions"]')
        self.assertEqual(self.tooltips(page), ["Show captions"])
        tip, button = page.evaluate(TOOLTIP_BOX), page.locator('.vp [data-act="captions"]').bounding_box()
        self.assertLessEqual(tip[3], button["y"], "the tooltip sits above the captions button")
        for other in page.evaluate(CONTROLS):
            self.assertFalse(overlap(tip, other["box"]), f'the tooltip covers the control {other["name"]}')

    def test_the_pointer_opens_one_tooltip_for_each_control(self):
        for state, size in [("paused", (1280, 800)), ("narrow", (390, 844)), ("miniplayer", (1280, 800)), ("miniplayer", (390, 844)), ("fullscreen", (1280, 800)), ("fullscreen", (390, 844)), ("long-text", (390, 844))]:
            page = self.open_state(state, *size)
            for control in page.evaluate(CONTROLS):
                if control["disabled"] or control["worded"] or not control["tip"]:
                    continue
                with self.subTest(state=state, size=size, control=control["name"]):
                    page.locator(f'[data-probe="{control["at"]}"]').hover()
                    self.assertEqual(self.tooltips(page), [control["tip"]])
                    tip, frame = page.evaluate(TOOLTIP_BOX), page.evaluate(FRAME, control["at"])
                    self.assertTrue(tip[0] >= frame[0] and tip[1] >= frame[1] and tip[2] <= frame[2] and tip[3] <= frame[3], f"the tooltip {tip} leaves the frame {frame}")
                    for other in page.evaluate(CONTROLS):
                        if other["at"] != control["at"]:
                            self.assertFalse(overlap(tip, other["box"]), f'the tooltip covers the control {other["name"]}')

    def test_the_keyboard_focus_opens_one_tooltip_for_each_control(self):
        page = self.open_state("paused")
        page.locator('[data-act="play"]').focus()
        page.keyboard.press("Shift+Tab")
        page.keyboard.press("Tab")
        names = []
        for _ in range(6):
            tips = self.tooltips(page)
            self.assertLessEqual(len(tips), 1)
            names += tips
            page.keyboard.press("Tab")
        self.assertIn("Play", names)
        self.assertIn("Show captions", names)

    def test_the_pointer_and_the_focus_together_show_the_latest_one(self):
        page = self.open_state("paused")
        page.locator('[data-act="play"]').focus()
        self.assertEqual(self.tooltips(page), ["Play"])
        page.hover('.vp [data-act="captions"]')
        self.assertEqual(self.tooltips(page), ["Show captions"])
        page.keyboard.press("Tab")
        self.assertEqual(len(self.tooltips(page)), 1)
        self.assertNotEqual(self.tooltips(page), ["Show captions"])
        page.mouse.move(0, 0)
        self.assertEqual(len(self.tooltips(page)), 1)

    def test_a_press_and_an_open_panel_keep_one_tooltip(self):
        page = self.open_state("paused")
        page.hover('[data-act="play"]')
        page.mouse.down()
        self.assertLessEqual(len(self.tooltips(page)), 1)
        page.mouse.up()
        page.hover('[data-act="speed"]')
        self.assertEqual(self.tooltips(page), ["Playback speed"])
        page.mouse.down()
        self.assertLessEqual(len(self.tooltips(page)), 1)
        page.mouse.up()
        expect(page.locator('[data-act="speed"]')).to_have_attribute("aria-expanded", "true")
        self.assertEqual(self.tooltips(page), [])
        page.hover('.vp [data-act="captions"]')
        self.assertEqual(self.tooltips(page), [])
        page.keyboard.press("Escape")
        expect(page.locator('[data-act="speed"]')).to_have_attribute("aria-expanded", "false")
        self.assertLessEqual(len(self.tooltips(page)), 1)

    def test_the_seek_bar_tooltip_replaces_the_button_tooltip(self):
        page = self.open_state("paused")
        page.hover('.vp [data-act="captions"]')
        bar = page.locator(".vp_seek").bounding_box()
        page.mouse.move(bar["x"] + bar["width"] * 0.5, bar["y"] + bar["height"] / 2)
        tips = self.tooltips(page)
        self.assertEqual(len(tips), 1)
        self.assertRegex(tips[0], r"\d:\d\d")

    def test_escape_dismisses_the_open_tooltip(self):
        page = self.open_state("paused")
        page.hover('[data-act="play"]')
        self.assertEqual(self.tooltips(page), ["Play"])
        page.keyboard.press("Escape")
        self.assertEqual(self.tooltips(page), [])

    def test_no_control_has_a_native_tooltip(self):
        page = self.open_state("paused", 390, 844)
        self.assertEqual(page.locator(".vp [title]").count(), 0)


SHOWN_CONTROLS = """(root) => [...document.querySelectorAll(root + ' :is(button, a[href], [role="slider"], h2)')].map(control => {
    const box = control.getBoundingClientRect(), style = getComputedStyle(control);
    let opacity = 1;
    for (let node = control; node; node = node.parentElement) opacity *= Number(getComputedStyle(node).opacity);
    const shown = box.width > 0 && box.height > 0 && style.visibility !== 'hidden' && opacity > 0.05 && !control.closest('[hidden]');
    return { shown, name: control.getAttribute('aria-label') || control.textContent.trim(), box: [box.left, box.top, box.right, box.bottom] };
}).filter(control => control.shown)"""


class VideoPlayerPhoneBrowserTest(unittest.TestCase):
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

    def open_state(self, state, width=390, height=844, touch=True):
        context = self.browser.new_context(viewport={"width": width, "height": height}, timezone_id="UTC", has_touch=touch, reduced_motion="reduce")
        self.addCleanup(context.close)
        page = context.new_page()
        page.goto(f"{SKETCH}#{state}")
        expect(page.locator(f'section[data-state="{state}"] .vp')).to_be_visible()
        return page

    def test_the_phone_picture_is_clear_of_controls_and_text_at_rest(self):
        for state in ("paused", "controls-hidden", "phone-paused", "phone-captions"):
            for width, height in ((320, 568), (390, 844), (430, 932)):
                with self.subTest(state=state, width=width):
                    page = self.open_state(state, width, height)
                    page.wait_for_function("!document.querySelector('.vp').hasAttribute('data-awake')")
                    frame = page.locator(".vp").bounding_box()
                    self.assertAlmostEqual(frame["width"] / frame["height"], 16 / 9, delta=0.03)
                    frame_box = [frame["x"], frame["y"], frame["x"] + frame["width"], frame["y"] + frame["height"]]
                    inside = [control["name"] for control in page.evaluate(SHOWN_CONTROLS, "section:not([hidden])") if overlap(frame_box, control["box"]) and not control["name"] == "Welcome to the island."]
                    self.assertEqual(inside, [], "a control or the title covers the picture at rest")

    def test_a_tap_shows_the_controls_over_a_dim_layer_and_a_second_tap_hides_them(self):
        page = self.open_state("phone-paused")
        box = page.locator(".vp").bounding_box()
        page.touchscreen.tap(box["x"] + box["width"] / 2, box["y"] + 20)
        expect(page.locator(".vp")).to_have_attribute("data-awake", "")
        # Why: two taps closer than the double-tap gap of the browser count as one double tap.
        page.wait_for_timeout(400)
        for name in ("Play", "Show captions", "Settings", "Seek"):
            expect(page.locator(f'.vp [aria-label="{name}"]')).to_be_visible()
        page.touchscreen.tap(box["x"] + box["width"] / 2, box["y"] + 20)
        expect(page.locator(".vp")).not_to_have_attribute("data-awake", "")

    def test_a_double_tap_skips_10_seconds_and_opens_no_full_screen(self):
        page = self.open_state("phone-controls")
        box = page.locator(".vp").bounding_box()
        page.mouse.dblclick(box["x"] + box["width"] * 0.15, box["y"] + box["height"] * 0.5)
        self.assertEqual(float(page.locator(".vp").get_attribute("data-seconds")), 32)
        page.mouse.dblclick(box["x"] + box["width"] * 0.85, box["y"] + box["height"] * 0.5)
        self.assertEqual(float(page.locator(".vp").get_attribute("data-seconds")), 42)
        expect(page.locator('.vp_wrap[data-mode="page"]')).to_have_count(1)

    def test_the_speed_sheet_stays_in_the_window_and_the_desktop_list_stays_in_the_frame(self):
        for width, height in ((320, 568), (390, 844), (430, 932), (568, 320), (844, 390), (1280, 800)):
            with self.subTest(width=width):
                page = self.open_state("speed-list", width, height, touch=False)
                if width < 520:
                    sheet = page.get_by_role("dialog", name="Playback speed")
                    expect(sheet).to_be_visible()
                    box = sheet.bounding_box()
                    self.assertGreaterEqual(box["x"], 0)
                    self.assertLessEqual(box["x"] + box["width"], width + 0.5)
                    self.assertLessEqual(box["y"] + box["height"], height + 0.5)
                    expect(sheet.get_by_role("button", name="1× Normal")).to_have_attribute("aria-pressed", "true")
                    self.assertEqual(sheet.locator(".vp_chip").count(), 6)
                else:
                    menu = page.locator('section[data-state="speed-list"] .sketch-menu')
                    expect(menu).to_be_visible()
                    frame, box = page.locator(".vp").bounding_box(), menu.bounding_box()
                    self.assertGreaterEqual(box["x"], frame["x"] - 0.5)
                    self.assertGreaterEqual(box["y"], frame["y"] - 0.5)
                    self.assertLessEqual(box["x"] + box["width"], frame["x"] + frame["width"] + 0.5)
                    self.assertLessEqual(box["y"] + box["height"], frame["y"] + frame["height"] + 0.5)

    def test_the_settings_sheet_opens_the_speed_sheet_and_the_captions(self):
        for width, height in ((390, 844), (844, 390)):
            with self.subTest(width=width):
                page = self.open_state("phone-controls", width, height)
                page.get_by_role("button", name="Settings").click()
                sheet = page.get_by_role("dialog", name="Settings")
                expect(sheet).to_be_visible()
                box = sheet.bounding_box()
                self.assertLessEqual(box["x"] + box["width"], width + 0.5)
                self.assertLessEqual(box["y"] + box["height"], height + 0.5)
                sheet.get_by_role("button", name="Captions").click()
                expect(sheet.get_by_role("button", name="Captions")).to_have_attribute("aria-pressed", "true")
                sheet.get_by_role("button", name="Speed").click()
                dialog = page.get_by_role("dialog", name="Playback speed")
                dialog.get_by_role("button", name="1.5×").click()
                expect(dialog.locator("[data-speed-now]")).to_have_text("1.5×")
                dialog.get_by_role("button", name="Slower").click()
                expect(dialog.locator("[data-speed-now]")).to_have_text("1.25×")
                dialog.get_by_role("button", name="Back to settings").click()
                expect(page.get_by_role("dialog", name="Settings")).to_be_visible()
                page.keyboard.press("Escape")
                expect(page.locator(".vp_layer")).to_be_hidden()
                expect(page.get_by_role("button", name="Settings")).to_be_focused()

    def test_the_small_player_covers_no_text_of_the_page_and_no_toast(self):
        for width, height in ((568, 320), (844, 390), (390, 844), (320, 568), (1280, 800)):
            with self.subTest(width=width):
                page = self.open_state("miniplayer", width, height, touch=False)
                mini = page.locator(".vp").bounding_box()
                mini_box = [mini["x"], mini["y"], mini["x"] + mini["width"], mini["y"] + mini["height"]]
                texts = page.evaluate("""() => [...document.querySelectorAll('.vp_dock .vp_title, .vp_dock .vp_note b, .vp_dock .vp_note button, .vp_dock .vp_site')].filter(node => node.getClientRects().length).map(node => { const box = node.getBoundingClientRect(); return [node.textContent.trim() || node.getAttribute('aria-label'), [box.left, box.top, box.right, box.bottom]]; })""")
                self.assertGreaterEqual(len(texts), 3)
                for name, box in texts:
                    self.assertFalse(overlap(mini_box, box), f"the small player covers {name}")
                page.locator(".vp_dock .vp_site").click()
                toast = page.locator(".sketch-toast[role='status']:not([hidden])")
                expect(toast).to_be_visible()
                box = toast.bounding_box()
                self.assertFalse(overlap(mini_box, [box["x"], box["y"], box["x"] + box["width"], box["y"] + box["height"]]), "the toast covers the small player")

    def test_buffering_covers_no_control(self):
        for width, height in ((320, 568), (390, 844), (430, 932), (568, 320), (1280, 800)):
            with self.subTest(width=width):
                page = self.open_state("slow-network", width, height, touch=False)
                if width < 520:
                    page.locator(".vp").evaluate("node => { node.removeAttribute('data-run'); node.setAttribute('data-run', ''); }")
                    box = page.locator(".vp").bounding_box()
                    page.mouse.click(box["x"] + box["width"] / 2, box["y"] + 12)
                    expect(page.locator(".vp")).to_have_attribute("data-awake", "")
                wait = page.locator(".vp_wait").bounding_box()
                wait_box = [wait["x"], wait["y"], wait["x"] + wait["width"], wait["y"] + wait["height"]]
                covered = [control["name"] for control in page.evaluate(SHOWN_CONTROLS, ".vp") if control["name"] not in ("Turks and Caicos",) and overlap(wait_box, control["box"])]
                self.assertEqual(covered, [])

    def test_the_caption_line_keeps_the_height_of_the_frame_and_goes_to_the_foot(self):
        heights = []
        for state in ("paused", "captions"):
            page = self.open_state(state, 320, 568)
            heights.append(page.locator(".vp").bounding_box()["height"])
        self.assertAlmostEqual(heights[0], heights[1], delta=1)
        frame, line = page.locator(".vp").bounding_box(), page.locator(".vp_caption").bounding_box()
        self.assertGreater(line["y"] + line["height"] / 2, frame["y"] + frame["height"] * 0.6)
        self.assertLessEqual(line["y"] + line["height"], frame["y"] + frame["height"])

    def test_a_state_with_no_video_shows_no_dead_control(self):
        for state in ("empty", "error", "loading", "phone-empty", "phone-failed", "phone-loading"):
            for width, height in ((390, 844), (1280, 800)):
                with self.subTest(state=state, width=width):
                    page = self.open_state(state, width, height, touch=False)
                    disabled = page.evaluate("[...document.querySelectorAll('.vp :disabled')].filter(node => node.getClientRects().length).map(node => node.getAttribute('aria-label'))")
                    self.assertEqual(disabled, [])

    def test_the_failed_and_loading_states_use_the_library_records(self):
        page = self.open_state("phone-failed")
        expect(page.locator('.vp .loading_centre[role="alert"]')).to_be_visible()
        page.get_by_role("button", name="Retry").click()
        expect(page.locator(".vp .loading_words")).to_contain_text("Loading video")
        expect(page.locator(".vp .loading_line")).to_be_visible()
        expect(page.locator(".vp")).to_be_visible()
        page = self.open_state("phone-empty")
        expect(page.locator(".vp .first_centre h2")).to_have_text("No video available")

    def test_a_phone_has_no_full_screen_state_and_no_full_screen_control(self):
        page = self.browser.new_page(viewport={"width": 390, "height": 844})
        self.addCleanup(page.close)
        page.goto(SKETCH)
        states = page.evaluate("[...document.querySelectorAll('section[data-state]')].map(section => section.dataset.state)")
        self.assertNotIn("phone-fullscreen", states)
        page = self.open_state("fullscreen", 390, 844)
        frame = page.locator(".vp").bounding_box()
        self.assertAlmostEqual(frame["width"], 358, delta=1)
        expect(page.locator('.vp_wrap[data-mode="page"]')).to_have_count(1)
        expect(page.locator('.vp [data-act="full"]')).to_be_hidden()
        page.locator(".vp").focus()
        page.keyboard.press("f")
        expect(page.locator('.vp_wrap[data-mode="page"]')).to_have_count(1)

    def test_the_seek_tooltip_covers_no_title_in_a_narrow_frame(self):
        page = self.open_state("seek", 320, 568, touch=False)
        tip = page.evaluate(TOOLTIP_BOX)
        for control in page.evaluate(SHOWN_CONTROLS, "section:not([hidden])"):
            if control["name"] == "Turks and Caicos":
                self.assertFalse(overlap(tip, control["box"]), "the tooltip covers the title")

    def test_a_phone_in_landscape_gets_the_phone_layout_and_keeps_the_whole_frame_in_the_window(self):
        for state in ("paused", "playing", "captions", "controls-hidden"):
            for width, height in ((568, 320), (844, 390)):
                with self.subTest(state=state, width=width):
                    page = self.open_state(state, width, height)
                    expect(page.locator(".vp_wrap[data-phone]")).to_have_count(1)
                    page.wait_for_function("!document.querySelector('.vp').hasAttribute('data-awake')")
                    frame = page.locator(".vp").bounding_box()
                    self.assertGreaterEqual(frame["y"], 0)
                    self.assertLessEqual(frame["y"] + frame["height"], height)
                    self.assertLessEqual(frame["x"] + frame["width"], width)
                    self.assertAlmostEqual(frame["width"] / frame["height"], 16 / 9, delta=0.03)
                    frame_box = [frame["x"], frame["y"], frame["x"] + frame["width"], frame["y"] + frame["height"]]
                    inside = [control["name"] for control in page.evaluate(SHOWN_CONTROLS, "section:not([hidden])") if overlap(frame_box, control["box"]) and control["name"] != "Welcome to the island."]
                    self.assertEqual(inside, [], "a control covers the picture at rest")
                    page.touchscreen.tap(frame["x"] + frame["width"] / 2, frame["y"] + 20)
                    expect(page.locator(".vp")).to_have_attribute("data-awake", "")
                    names = {control["name"]: control["box"] for control in page.evaluate(SHOWN_CONTROLS, ".vp")}
                    self.assertIn("Settings", names)
                    self.assertNotIn("Small player", names)
                    self.assertNotIn("Fullscreen", names)
                    for name, box in names.items():
                        self.assertLessEqual(box[3], height, f"{name} is below the window")
                    seek = page.locator(".vp_seek").bounding_box()
                    self.assertLessEqual(seek["y"] + seek["height"], height)

    def test_a_small_window_with_a_mouse_keeps_the_wide_player_and_the_frame_stays_in_the_window(self):
        for width, height in ((568, 320), (844, 390)):
            with self.subTest(width=width):
                page = self.open_state("paused", width, height, touch=False)
                expect(page.locator(".vp_wrap[data-phone]")).to_have_count(0)
                expect(page.get_by_role("button", name="Playback speed, 1×")).to_be_visible()
                frame = page.locator(".vp").bounding_box()
                self.assertLessEqual(frame["y"] + frame["height"], height)
                self.assertLessEqual(frame["x"] + frame["width"], width)
                seek = page.locator(".vp_seek").bounding_box()
                self.assertLessEqual(seek["y"] + seek["height"], height)

    def test_the_chosen_speed_and_the_captions_button_stay_readable_after_a_tap(self):
        contrast = """(selector) => {
            const node = document.querySelector(selector);
            const channels = text => text.match(/[\\d.]+/g).map(Number);
            const light = rgb => { const [r, g, b] = rgb.map(value => { const unit = value / 255; return unit <= 0.03928 ? unit / 12.92 : ((unit + 0.055) / 1.055) ** 2.4; }); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
            let fill = [255, 255, 255];
            for (let up = node; up; up = up.parentElement) {
                const color = channels(getComputedStyle(up).backgroundColor);
                if (color.length === 3 || color[3] > 0.9) { fill = color.slice(0, 3); break; }
            }
            const text = channels(getComputedStyle(node).color).slice(0, 3);
            const [high, low] = [light(fill), light(text)].sort((a, b) => b - a);
            return (high + 0.05) / (low + 0.05);
        }"""
        page = self.open_state("phone-controls")
        page.get_by_role("button", name="Settings").click()
        page.get_by_role("dialog", name="Settings").get_by_role("button", name="Speed").click()
        chip = page.get_by_role("dialog", name="Playback speed").get_by_role("button", name="1.5×")
        chip.tap()
        expect(chip).to_have_attribute("aria-pressed", "true")
        self.assertGreaterEqual(page.evaluate(contrast, '.vp_chip[aria-pressed="true"]'), 4.5)
        page = self.open_state("phone-controls")
        box = page.locator(".vp").bounding_box()
        button = page.locator('.vp [data-act="captions"]')
        button.tap()
        expect(button).to_have_attribute("data-on", "")
        self.assertGreaterEqual(page.evaluate(contrast, '.vp [data-act="captions"]'), 4.5)

    def test_the_link_in_the_settings_sheet_closes_the_sheet_and_shows_its_message_above_the_page(self):
        for width, height in ((320, 568), (390, 844), (844, 390)):
            with self.subTest(width=width):
                page = self.open_state("phone-settings", width, height)
                page.locator(".vp_sheet").get_by_role("link", name="Watch on the video site").click()
                expect(page.locator(".vp_layer")).to_be_hidden()
                toast = page.locator(".sketch-toast[role='status']:not([hidden])")
                expect(toast).to_be_visible()
                box = toast.bounding_box()
                on_top = page.evaluate(
                    "([x, y]) => Boolean(document.elementFromPoint(x, y)?.closest('.sketch-toast'))",
                    [box["x"] + box["width"] / 2, box["y"] + box["height"] / 2],
                )
                self.assertTrue(on_top)

    def test_the_text_of_the_small_player_dock_keeps_a_readable_width(self):
        for width, height in ((320, 568), (390, 844), (430, 932), (568, 320), (844, 390), (1280, 800)):
            with self.subTest(width=width):
                page = self.open_state("miniplayer", width, height, touch=False)
                note = page.locator(".vp_dock .vp_note b").bounding_box()
                line = page.evaluate("parseFloat(getComputedStyle(document.querySelector('.vp_dock .vp_note b')).lineHeight)")
                self.assertLessEqual(note["height"], line * 2.2, "the note goes to more than 2 lines")
                self.assertGreaterEqual(note["width"], 90)
                button = page.locator('.vp_dock [data-act="expand"]').bounding_box()
                self.assertLessEqual(button["height"], 60, "Back to page wraps")

    def test_speed_opens_as_a_second_sheet_over_settings(self):
        page = self.open_state("phone-controls", 390, 844)
        page.get_by_role("button", name="Settings").click()
        settings = page.locator('.vp_sheet[data-level="settings"]')
        speed = page.locator('.vp_sheet[data-level="speed"]')
        expect(speed).to_be_hidden()
        page.get_by_role("button", name="Speed").click()
        expect(speed).to_be_visible()
        expect(settings).to_be_visible()
        expect(settings).to_have_attribute("inert", "")
        self.assertEqual(settings.get_attribute("data-back"), "1")
        top = speed.bounding_box()["y"]
        lower = settings.bounding_box()["y"]
        self.assertGreater(top - lower, 5)
        self.assertLess(top - lower, 20)
        expect(speed.get_by_role("button", name="Back to Settings")).to_be_visible()
        expect(speed.get_by_role("button", name="Close all")).to_be_visible()

    def test_escape_closes_only_the_top_sheet_and_returns_the_focus_to_its_opener(self):
        page = self.open_state("phone-controls", 390, 844)
        page.get_by_role("button", name="Settings").click()
        page.get_by_role("button", name="Speed").click()
        expect(page.locator('.vp_sheet[data-level="speed"]')).to_be_visible()
        page.keyboard.press("Escape")
        expect(page.locator('.vp_sheet[data-level="speed"]')).to_be_hidden()
        expect(page.locator('.vp_sheet[data-level="settings"]')).to_be_visible()
        expect(page.locator('.vp_sheet[data-level="settings"]')).not_to_have_attribute("inert", "")
        expect(page.get_by_role("button", name="Speed")).to_be_focused()
        page.keyboard.press("Escape")
        expect(page.locator(".vp_layer")).to_be_hidden()
        expect(page.get_by_role("button", name="Settings")).to_be_focused()

    def test_back_goes_one_sheet_down_and_close_all_closes_both(self):
        page = self.open_state("phone-speed", 390, 844)
        expect(page.locator('.vp_sheet[data-level="speed"]')).to_be_visible()
        page.get_by_role("button", name="Back to Settings").click()
        expect(page.locator('.vp_sheet[data-level="speed"]')).to_be_hidden()
        expect(page.locator('.vp_sheet[data-level="settings"]')).to_be_visible()
        page.get_by_role("button", name="Speed").click()
        page.get_by_role("button", name="Close all").click()
        expect(page.locator(".vp_layer")).to_be_hidden()
        expect(page.get_by_role("button", name="Settings")).to_be_focused()

    def test_tab_stays_in_the_top_sheet(self):
        page = self.open_state("phone-speed", 390, 844, touch=False)
        inside = "() => Boolean(document.activeElement.closest('.vp_sheet[data-level=\"speed\"]'))"
        for _ in range(14):
            page.keyboard.press("Tab")
            self.assertTrue(page.evaluate(inside), "the focus left the top sheet")
        for _ in range(14):
            page.keyboard.press("Shift+Tab")
            self.assertTrue(page.evaluate(inside), "the focus left the top sheet")

    def test_a_failed_or_loading_video_on_a_phone_shows_the_words_of_the_link(self):
        for state in ("phone-failed", "phone-loading"):
            with self.subTest(state=state):
                page = self.open_state(state, 390, 844)
                link = page.locator(".vp_info .vp_site")
                expect(link.locator(".vp_site_words")).to_be_visible()

    def test_buffering_on_a_small_phone_keeps_clear_of_the_time(self):
        page = self.open_state("slow-network", 320, 568)
        box = page.locator(".vp").bounding_box()
        page.touchscreen.tap(box["x"] + box["width"] / 2, box["y"] + 30)
        expect(page.locator(".vp")).to_have_attribute("data-awake", "")
        wait = page.locator(".vp_wait").bounding_box()
        time = page.locator(".vp_time").bounding_box()
        self.assertFalse(overlap([wait["x"], wait["y"], wait["x"] + wait["width"], wait["y"] + wait["height"]], [time["x"], time["y"], time["x"] + time["width"], time["y"] + time["height"]]))


    def test_all_6_speeds_show_in_one_row_in_a_phone_window_under_500_px_high(self):
        for width, height in ((568, 320), (844, 390)):
            with self.subTest(width=width):
                page = self.open_state("phone-speed", width, height)
                chips = page.locator(".vp_chip")
                self.assertEqual(chips.count(), 6)
                boxes = [chips.nth(at).bounding_box() for at in range(6)]
                for box in boxes:
                    self.assertAlmostEqual(box["y"], boxes[0]["y"], delta=1)
                    self.assertGreaterEqual(box["height"], 44)
                    self.assertLessEqual(box["y"] + box["height"], height)
                    self.assertLessEqual(box["x"] + box["width"], width)

    def test_the_info_row_starts_below_a_landscape_window_and_shows_no_sliver(self):
        for width, height in ((568, 320), (844, 390)):
            with self.subTest(width=width):
                page = self.open_state("paused", width, height)
                for selector in (".vp_info .vp_title", ".vp_info .vp_site"):
                    box = page.locator(selector).first.bounding_box()
                    self.assertGreaterEqual(box["y"], height, f"{selector} shows at the lower edge of the window")

    def test_the_toast_of_the_site_link_covers_no_part_of_the_seek_bar_in_landscape(self):
        for width, height in ((568, 320), (844, 390)):
            with self.subTest(width=width):
                page = self.open_state("paused", width, height)
                page.locator(".vp_info .vp_site").first.evaluate("node => node.click()")
                toast = page.locator(".sketch-toast")
                expect(toast).to_be_visible()
                tip = toast.bounding_box()
                seek = page.locator(".vp_seek").bounding_box()
                self.assertFalse(overlap([tip["x"], tip["y"], tip["x"] + tip["width"], tip["y"] + tip["height"]], [seek["x"], seek["y"], seek["x"] + seek["width"], seek["y"] + seek["height"]]), "the toast covers the seek bar")


if __name__ == "__main__":
    unittest.main()
