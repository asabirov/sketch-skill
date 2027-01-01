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
SKETCH = (ROOT / "patterns" / "media" / "video-player" / "sketch.html").as_uri()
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
        box = page.locator('.vp [data-act="full"]').bounding_box()
        spot = (box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)
        page.touchscreen.tap(*spot)
        expect(page.locator(".vp[data-awake]")).to_have_count(1)
        expect(page.locator('.vp_wrap[data-mode="page"]')).to_have_count(1)
        page.touchscreen.tap(*spot)
        expect(page.locator('.vp_wrap[data-mode="full"]')).to_have_count(1)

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
        for name in ("Play", "Show captions", "Settings", "Fullscreen", "Seek"):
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

    def test_the_full_screen_of_a_phone_is_the_picture_and_the_controls_sit_at_its_edges(self):
        for state in ("fullscreen", "phone-fullscreen"):
            with self.subTest(state=state):
                page = self.open_state(state, 390, 844)
                frame = page.locator(".vp").bounding_box()
                self.assertAlmostEqual(frame["width"], 390, delta=1)
                self.assertAlmostEqual(frame["height"], 844, delta=1)
                self.assertEqual(page.locator(".vp_picture").get_attribute("preserveAspectRatio"), "xMidYMid slice")
                if state == "phone-fullscreen":
                    page.wait_for_function("!document.querySelector('.vp').hasAttribute('data-awake')")
                    self.assertEqual(page.evaluate(SHOWN_CONTROLS, ".vp"), [])
                    page.touchscreen.tap(195, 300)
                    expect(page.get_by_role("button", name="Exit fullscreen")).to_be_visible()
                exit_box = page.get_by_role("button", name="Exit fullscreen").bounding_box()
                self.assertGreater(exit_box["y"], 844 - 120)

    def test_the_seek_tooltip_covers_no_title_in_a_narrow_frame(self):
        page = self.open_state("seek", 320, 568, touch=False)
        tip = page.evaluate(TOOLTIP_BOX)
        for control in page.evaluate(SHOWN_CONTROLS, "section:not([hidden])"):
            if control["name"] == "Turks and Caicos":
                self.assertFalse(overlap(tip, control["box"]), "the tooltip covers the title")


if __name__ == "__main__":
    unittest.main()
