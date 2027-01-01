import os
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parent))

try:
    from playwright.sync_api import Error as PlaywrightError
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None

from browser_fonts import GEIST_FONT_FACE, wait_for_geist

ROOT = pathlib.Path(__file__).parents[1]
EDIT = (ROOT / "patterns" / "data" / "edit-dialog" / "sketch.html").as_uri()
SETTINGS = (ROOT / "patterns" / "settings" / "settings" / "sketch.html").as_uri()
SETTINGS_DIALOG = (ROOT / "patterns" / "settings" / "settings" / "sketch-dialog.html").as_uri()
WINDOWS = (
    (EDIT, "open", "edit_open"),
    (SETTINGS, "sign-out-confirm", "fw_confirm"),
    ((ROOT / "templates" / "navigation" / "menu-command-palette" / "sketch.html").as_uri(), "palette", "palette"),
)
LIBRARY = tuple((ROOT / path).as_uri() + "#" + state for path, state in (
    ("patterns/data/edit-dialog/sketch.html", "open"),
    ("patterns/settings/recovery-codes/sketch.html", "replace-confirm"),
    ("patterns/settings/notification-settings/sketch-by-group.html", "by-group-group-edit"),
    ("patterns/settings/members-list/sketch.html", "invite"),
    ("patterns/settings/members-list/sketch.html", "remove"),
    ("patterns/account/step-up-check/sketch.html", "code"),
    ("patterns/onboarding/explainer-dialog/sketch.html", "dialog-open"),
    ("patterns/data/image-upload-modal/sketch-avatar-upload.html", "avatar-upload-crop"),
    ("patterns/onboarding/first-steps-checklist/sketch.html", "task-dialog"),
    ("patterns/data/image-upload-modal/sketch.html", "pick"),
    ("patterns/data/image-upload-modal/sketch.html", "edit"),
    ("patterns/data/image-upload-modal/sketch.html", "uploading"),
    ("patterns/data/image-upload-modal/sketch.html", "current"),
    ("patterns/settings/per-section-save-settings/sketch.html", "logo-upload"),
    ("patterns/settings/per-section-save-settings/sketch.html", "logo-current"),
    ("patterns/settings/per-section-save-settings/sketch.html", "logo-edit"),
    ("patterns/settings/sign-in-methods/sketch.html", "new-codes"),
))
OPEN_DIALOG = """() => {
  const dialog = document.querySelector('dialog.sketch-dialog[open]');
  const box = dialog.getBoundingClientRect();
  const style = getComputedStyle(dialog);
  const heading = dialog.querySelector('h2');
  const text = dialog.querySelector(':scope > .text');
  const inner = text ? getComputedStyle(text) : null;
  const pad = side => parseFloat(style['padding' + side]) + (inner ? parseFloat(inner['padding' + side]) : 0);
  const buttons = [...dialog.querySelectorAll('.sketch-button')].filter(button => button.checkVisibility({ visibilityProperty: true, opacityProperty: true }));
  const foot = buttons.at(-1).getBoundingClientRect();
  const row = buttons.filter(button => button.parentElement === buttons.at(-1).parentElement);
  return {
    padding: [pad('Top'), pad('Right'), pad('Left')],
    under_foot: Math.round(box.bottom - foot.bottom),
    foot_right: Math.round(text ? text.getBoundingClientRect().right - parseFloat(inner.paddingRight) - foot.right : box.right - parseFloat(style.borderRightWidth) - parseFloat(style.paddingRight) - foot.right),
    foot_rows: new Set(row.map(button => Math.round(button.getBoundingClientRect().top))).size,
    main_last: row.length < 2 || !buttons.at(-1).classList.contains('secondary'),
    title: heading && [getComputedStyle(heading).fontSize, getComputedStyle(heading).fontWeight],
  };
}"""
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"
PHONE = [(390, 844), (844, 390)]
SIZES = [(390, 844), (844, 390), (820, 1180), (1280, 800), (1920, 1080), (360, 800), (466, 678), (984, 1016), (1536, 864), (2560, 1440)]
DEVICES = ["Galaxy Z Fold 7", "Galaxy Z Fold 7 Cover", "Galaxy Z Flip 7", "Galaxy Z Flip 7 Cover"]
DUO = [(466, 678), (890, 626)]
CLS_OBSERVER = """
window.kit_cls = 0;
new PerformanceObserver(list => {
  for (const entry of list.getEntries()) if (!entry.hadRecentInput) window.kit_cls += entry.value;
}).observe({ type: 'layout-shift', buffered: true });
"""
PAGE_40 = "color(srgb 0.984314 0.984314 0.972549 / 0.4)"
DARK_PAGE_40 = "color(srgb 0.0784314 0.0823529 0.0745098 / 0.4)"
BLUR = "blur(8px)"
SEARCH = (ROOT / "patterns" / "navigation" / "global-search" / "sketch.html").as_uri()
NEW_AGENT = (ROOT / "patterns" / "agents" / "new-agent" / "sketch.html").as_uri()
CONTENT_HIGH = tuple((ROOT / "patterns" / "settings" / path).as_uri() + "#" + state for path, state in (
    ("per-section-save-settings/sketch.html", "logo-edit"),
    ("sign-in-methods/sketch.html", "remove-confirm"),
    ("sign-in-methods/sketch.html", "new-codes"),
))
HEIGHT = """() => {
  const dialog = document.querySelector('dialog.sketch-dialog[open]');
  const box = dialog.getBoundingClientRect();
  const kit = dialog.style.cssText;
  dialog.style.inset = 'auto';
  dialog.style.top = '0px';
  const content = dialog.getBoundingClientRect().height;
  dialog.style.cssText = kit;
  return { height: box.height, content, above: box.top, below: innerHeight - box.bottom };
}"""
OLDER_WEBKIT = """
new MutationObserver((records, watch) => {
  if (!document.head) return;
  watch.disconnect();
  document.head.append(Object.assign(document.createElement('style'), { textContent: 'html [data-sketch] dialog.sketch-dialog.sketch-dialog { height: auto; }' }));
}).observe(document, { childList: true, subtree: true });
"""
FRAME_DRAWN = "() => new Promise(requestAnimationFrame).then(() => new Promise(requestAnimationFrame))"

OPEN_EASING = "cubic-bezier(0.23, 1, 0.32, 1)"
CLOSE_EASING = "cubic-bezier(0.4, 0, 1, 1)"
ANIMATION = """id => document.getAnimations()
  .filter(animation => animation.effect.target === document.getElementById(id))
  .map(animation => {
    const style = getComputedStyle(animation.effect.target, animation.effect.pseudoElement || undefined);
    return [animation.animationName, animation.effect.pseudoElement || 'box', animation.effect.getTiming().duration, style.animationTimingFunction];
  })"""
MOTION = """id => document.getAnimations()
  .filter(animation => animation.effect.target === document.getElementById(id))
  .map(animation => {
    const timing = animation.effect.getTiming();
    const [from, to] = animation.effect.getKeyframes().map(frame => frame[animation.transitionProperty]);
    return [animation.effect.pseudoElement || 'box', animation.transitionProperty, timing.duration, timing.easing, from, to];
  })"""

WEBKIT_MISSING = "the Playwright WebKit is not installed. Run: python3 -m playwright install webkit"

DIALOG = """id => {
  const dialog = document.getElementById(id);
  const box = dialog.getBoundingClientRect();
  const style = getComputedStyle(dialog);
  const outline = dialog.querySelector(':scope > .sketch-outline');
  return {
    open: dialog.open,
    box: [box.left, box.right, box.top, box.bottom].map(Math.round),
    outline_shown: !!outline && getComputedStyle(outline).display !== 'none',
    outline_shift: outline ? new DOMMatrix(getComputedStyle(outline).transform).f : null,
    scrolls: dialog.scrollHeight > dialog.clientHeight,
    backdrop: [getComputedStyle(dialog, '::backdrop').backgroundColor, getComputedStyle(dialog, '::backdrop').backdropFilter],
    sideways: document.documentElement.scrollWidth > innerWidth,
  };
}"""


def screens(devices):
    if os.environ.get("UI_MATRIX") != "full":
        return [(f"{w}x{h}", {"viewport": {"width": w, "height": h}}) for w, h in PHONE]
    touch = {"device_scale_factor": 3, "is_mobile": True, "has_touch": True}
    return (
        [(f"{w}x{h}", {"viewport": {"width": w, "height": h}}) for w, h in SIZES]
        + [(name, devices[name]) for name in DEVICES]
        + [(f"iPhone Duo {w}x{h}", {"viewport": {"width": w, "height": h}, **touch}) for w, h in DUO]
    )


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class KitDialogBrowserTest(unittest.TestCase):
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

    def open(self, state, width=390, height=844, motion="no-preference", theme="light", url=EDIT):
        context = self.browser.new_context(viewport={"width": width, "height": height}, reduced_motion=motion)
        self.addCleanup(context.close)
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        page.goto(f"{url}?theme={theme}#{state}")
        wait_for_geist(page)
        page.wait_for_function("() => window.initSketch")
        return page

    def test_a_dialog_on_a_phone_is_a_centred_window_over_a_blurred_backdrop(self):
        for url, state, dialog_id in WINDOWS:
            with self.subTest(dialog=dialog_id):
                page = self.open(state, motion="reduce", url=url)
                page.wait_for_function("id => document.getElementById(id).open", arg=dialog_id)
                dialog = page.evaluate(DIALOG, dialog_id)
                self.assertEqual(dialog["box"][:2], [32, 358])
                self.assertGreater(dialog["box"][3], 0)
                self.assertLess(dialog["box"][3], 844)
                self.assertTrue(dialog["outline_shown"])
                self.assertEqual(dialog["backdrop"], [PAGE_40, BLUR])
                self.assertFalse(dialog["sideways"])

    def test_the_settings_confirmation_takes_the_kit_motion_values(self):
        page = self.open("sign-out-confirm", width=1280, height=800, url=SETTINGS)
        page.wait_for_function("() => document.getElementById('fw_confirm').open")
        opening = page.evaluate(ANIMATION, "fw_confirm")
        self.assertEqual(opening, [
            ["enter", "box", 120, OPEN_EASING],
            ["sketch-motion-open", "::backdrop", 120, OPEN_EASING],
        ])
        page.wait_for_function("() => !document.getAnimations().length")
        page.keyboard.press("Escape")
        closing = page.evaluate(ANIMATION, "fw_confirm")
        self.assertEqual(closing, [
            ["exit", "box", 100, CLOSE_EASING],
            ["sketch-motion-close", "::backdrop", 100, CLOSE_EASING],
        ])

    def test_the_row_of_the_open_settings_section_focuses_its_title(self):
        page = self.open("general", width=1280, height=800, url=SETTINGS)
        page.get_by_role("link", name="General").click()
        self.assertTrue(page.evaluate("() => document.activeElement.matches('.fw_head h1')"))
        self.assertEqual(page.evaluate("() => location.hash"), "#general")
        self.assertEqual(page.evaluate("() => document.querySelector('.fw_head h1').textContent"), "General")
        page.get_by_role("link", name="Appearance").click()
        page.wait_for_function("() => document.querySelector('.fw_head h1').textContent === 'Appearance'")
        self.assertEqual(page.evaluate("() => location.hash"), "#appearance")

    def test_a_confirm_window_keeps_32_px_from_each_side_of_a_phone(self):
        for width, height, box in ((390, 844, [32, 358]), (360, 800, [24, 336]), (1280, 800, [400, 880])):
            with self.subTest(width=width):
                page = self.open("remove-confirm", width=width, height=height, motion="reduce", url=(ROOT / "patterns" / "settings" / "sign-in-methods" / "sketch.html").as_uri())
                window = page.locator("dialog.sketch-dialog[open]")
                self.assertEqual([round(window.evaluate("dialog => dialog.getBoundingClientRect()." + side)) for side in ("left", "right")], box)

    def test_each_library_dialog_has_the_same_padding_title_and_foot(self):
        for url in LIBRARY:
            for width, height in ((360, 800), (390, 844), (1280, 800)):
                with self.subTest(url=url.rsplit("/", 2)[-2:], width=width):
                    context = self.browser.new_context(viewport={"width": width, "height": height}, reduced_motion="reduce")
                    self.addCleanup(context.close)
                    context.add_init_script(GEIST_FONT_FACE)
                    page = context.new_page()
                    page.goto(url)
                    wait_for_geist(page)
                    page.wait_for_function("() => document.querySelector('dialog.sketch-dialog[open]')")
                    dialog = page.evaluate(OPEN_DIALOG)
                    self.assertEqual(dialog["padding"], [24, 24, 24])
                    self.assertEqual(dialog["under_foot"], 24)
                    self.assertEqual(dialog["foot_right"], 0)
                    self.assertEqual(dialog["foot_rows"], 1)
                    self.assertTrue(dialog["main_last"])
                    self.assertIn(dialog["title"], (None, ["20px", "700"]))

    def test_the_dialog_box_shows_no_focus_ring_of_its_own(self):
        page = self.open("palette", url=WINDOWS[2][0])
        page.wait_for_function("() => document.getElementById('palette').open")
        page.keyboard.press("Tab")
        page.evaluate("() => document.getElementById('palette').focus()")
        self.assertEqual(page.evaluate("() => getComputedStyle(document.getElementById('palette')).outlineStyle"), "none")

    def test_the_dark_backdrop_blurs_with_the_page(self):
        page = self.open("open", theme="dark")
        page.wait_for_function("() => document.getElementById('edit_open').open")
        self.assertEqual(page.evaluate(DIALOG, "edit_open")["backdrop"], [DARK_PAGE_40, BLUR])

    def test_a_dialog_taller_than_the_screen_scrolls_inside_and_keeps_its_outline(self):
        page = self.open("open", width=390, height=500, motion="reduce")
        page.wait_for_function("() => document.getElementById('edit_open').open")
        page.evaluate("""() => {
          const tall = document.createElement('div');
          tall.style.height = '900px';
          document.getElementById('edit_open').prepend(tall);
        }""")
        page.locator("#edit_open").evaluate("dialog => { dialog.scrollTop = 200; dialog.dispatchEvent(new Event('scroll')); }")
        dialog = page.evaluate(DIALOG, "edit_open")
        self.assertEqual(dialog["box"], [32, 358, 16, 484])
        self.assertTrue(dialog["scrolls"])
        self.assertEqual(dialog["outline_shift"], 200)

    def test_the_search_window_keeps_16_px_to_the_bottom_of_a_short_screen(self):
        page = self.open("results", width=844, height=390, motion="reduce", url=SEARCH)
        window = page.locator("dialog.search_window[open]")
        box = window.bounding_box()
        self.assertEqual(round(390 - box["y"] - box["height"]), 16)
        list_bottom = window.locator(".search_list").evaluate("list => list.getBoundingClientRect().bottom")
        foot_top = window.locator(".search_foot").evaluate("foot => foot.getBoundingClientRect().top")
        self.assertLessEqual(list_bottom, foot_top)

    def test_a_sketch_scrim_blurs_the_page_and_its_dialog_is_a_centred_window(self):
        for url in (NEW_AGENT, NEW_AGENT.replace("sketch.html", "sketch-initials.html"), NEW_AGENT.replace("sketch.html", "sketch-picture.html")):
            for height in (844, 1400):
                with self.subTest(url=url.rsplit("/", 1)[-1], height=height):
                    page = self.open("empty" if url == NEW_AGENT else url.rsplit("-", 1)[-1][:-5] + "-empty", height=height, motion="reduce", url=url)
                    page.wait_for_function("() => !document.getElementById('create_dialog').hidden")
                    facts = page.evaluate("""() => {
                      const box = document.getElementById('create_dialog').getBoundingClientRect();
                      const scrim = getComputedStyle(document.querySelector('.create_scrim'));
                      return { box: [box.left, box.right].map(Math.round), above_minus_below: Math.round(box.top - (innerHeight - box.bottom)), top: box.top, scrim: [scrim.backgroundColor, scrim.backdropFilter] };
                    }""")
                    self.assertEqual(facts["box"], [32, 358])
                    self.assertLessEqual(abs(facts["above_minus_below"]), 1)
                    self.assertGreaterEqual(facts["top"], 16)
                    self.assertEqual(facts["scrim"], [PAGE_40, BLUR])

    def test_each_scrim_blurs_except_the_wide_account_menu(self):
        for path, state, width, height, scrim in (
            ("prototypes/communication/support-chat/agent.html", "a11-assign-menu", 390, 844, [PAGE_40, BLUR]),
            ("prototypes/communication/support-chat/agent.html", "a12-snooze-menu", 1280, 800, [PAGE_40, BLUR]),
            ("patterns/navigation/bottom-sheet/sketch.html", "open", 390, 844, [PAGE_40, BLUR]),
            ("patterns/navigation/bottom-sheet/sketch.html", "open", 1280, 800, ["rgba(0, 0, 0, 0)", "none"]),
            ("patterns/navigation/bottom-sheet/sketch.html", "dragging", 844, 390, ["rgba(0, 0, 0, 0)", "none"]),
        ):
            with self.subTest(path=path, state=state, width=width):
                page = self.open(state, width=width, height=height, motion="reduce", url=(ROOT / path).as_uri())
                shown = page.evaluate("""() => [...document.querySelectorAll('.sketch-scrim')]
                  .filter(scrim => scrim.checkVisibility())
                  .map(scrim => [getComputedStyle(scrim).backgroundColor, getComputedStyle(scrim).backdropFilter])""")
                self.assertEqual(shown, [scrim])

    def test_only_the_trigger_moves_the_dialog_and_its_backdrop(self):
        for opened_by, motion, width in (("trigger", "no-preference", 390), ("trigger", "no-preference", 1280), ("trigger", "reduce", 390), ("address", "no-preference", 390)):
            with self.subTest(opened_by=opened_by, motion=motion, width=width):
                page = self.open("saved" if opened_by == "trigger" else "open", width=width, motion=motion)
                if opened_by == "trigger":
                    page.get_by_role("button", name="Edit the display name").click()
                    dialog_id = "edit_saved"
                else:
                    page.wait_for_function("() => document.getElementById('edit_open').open")
                    dialog_id = "edit_open"
                self.assertTrue(page.evaluate(DIALOG, dialog_id)["open"])
                opening = page.evaluate(MOTION, dialog_id)
                page.wait_for_function("() => !document.getAnimations().length")
                page.keyboard.press("Escape")
                closing = page.evaluate(MOTION, dialog_id)
                if motion == "reduce" or opened_by == "address":
                    self.assertEqual(opening, [])
                    self.assertEqual(closing, [])
                    continue
                rise = "0px 8px"
                self.assertEqual(opening, [
                    ["box", "opacity", 120, OPEN_EASING, "0", "1"],
                    ["box", "translate", 120, OPEN_EASING, rise, "none"],
                    ["::backdrop", "opacity", 120, OPEN_EASING, "0", "1"],
                ])
                self.assertEqual([step for step in closing if step[1] in ("opacity", "translate")], [
                    ["box", "opacity", 100, CLOSE_EASING, "1", "0"],
                    ["box", "translate", 100, CLOSE_EASING, "none", rise],
                    ["::backdrop", "opacity", 100, CLOSE_EASING, "1", "0"],
                ])
                if width == 390:
                    self.assertEqual(page.evaluate(DIALOG, dialog_id)["box"][:2], [32, 358])

    def test_a_dialog_from_a_menu_returns_focus_to_the_menu_trigger(self):
        page = self.open("saved", motion="reduce")
        page.evaluate("""() => {
          document.body.insertAdjacentHTML('beforeend', '<button class="sketch-button" type="button" data-sketch-popover="test_menu">Actions</button>'
            + '<div class="sketch-menu" id="test_menu" aria-label="Actions"><button class="sketch-menu-item" type="button" data-sketch-open="edit_saved">Rename</button></div>');
          window.initSketch();
        }""")
        trigger = page.get_by_role("button", name="Actions")
        trigger.click()
        page.get_by_role("menuitem", name="Rename").click()
        page.wait_for_function("() => document.getElementById('edit_saved').open")
        page.keyboard.press("Escape")
        page.evaluate("() => new Promise(requestAnimationFrame)")
        self.assertTrue(trigger.evaluate("button => button === document.activeElement"))

    def check_step(self, page, box=None):
        facts = page.evaluate("""() => ({
            sideways: document.documentElement.scrollWidth > innerWidth,
            cls: window.kit_cls,
            open: !!document.querySelector('dialog[open]'),
            focus_inside: !!document.activeElement?.closest('dialog[open]'),
        })""")
        self.assertFalse(facts["sideways"])
        self.assertLess(facts["cls"], 0.1)
        if facts["open"]:
            self.assertTrue(facts["focus_inside"])
        if box:
            now = page.locator("dialog[open]").bounding_box()
            for key in ("x", "y", "width", "height"):
                self.assertLessEqual(abs(now[key] - box[key]), 1, key)
        return facts

    def test_the_dialog_keeps_focus_and_place_on_each_screen(self):
        for name, options in screens(self.playwright.devices):
            with self.subTest(screen=name):
                context = self.browser.new_context(**options, reduced_motion="reduce")
                self.addCleanup(context.close)
                context.add_init_script(CLS_OBSERVER)
                context.add_init_script(GEIST_FONT_FACE)
                page = context.new_page()
                page.goto(f"{EDIT}#saved")
                wait_for_geist(page)
                page.evaluate("() => document.fonts.ready.then(() => new Promise(requestAnimationFrame)).then(() => new Promise(requestAnimationFrame)).then(() => { window.kit_cls = 0; })")
                trigger = page.get_by_role("button", name="Edit the display name")
                trigger.click()
                page.wait_for_function("() => document.getElementById('edit_saved').open")
                self.check_step(page)
                box = page.locator("dialog[open]").bounding_box()
                page.keyboard.type("x")
                self.check_step(page, box)
                page.keyboard.press("Tab")
                self.check_step(page, box)
                page.keyboard.press("Escape")
                self.assertFalse(self.check_step(page)["open"])
                self.assertTrue(trigger.evaluate("button => button === document.activeElement"))

    def test_the_settings_dialog_variation_keeps_its_place_on_each_screen(self):
        states = ("dialog", "dialog-search-results", "dialog-search-empty", "dialog-narrow-sections", "dialog-row-focus", "dialog-long-name")
        for name, options in screens(self.playwright.devices):
            for theme in ("light", "dark"):
                for state in states:
                    with self.subTest(screen=name, theme=theme, state=state):
                        context = self.browser.new_context(**options, reduced_motion="reduce")
                        self.addCleanup(context.close)
                        context.add_init_script(CLS_OBSERVER)
                        context.add_init_script(GEIST_FONT_FACE)
                        page = context.new_page()
                        errors = []
                        page.on("pageerror", lambda error: errors.append(str(error)))
                        page.goto(f"{SETTINGS_DIALOG}?theme={theme}#{state}")
                        wait_for_geist(page)
                        page.evaluate("() => document.fonts.ready.then(() => new Promise(requestAnimationFrame)).then(() => new Promise(requestAnimationFrame)).then(() => { window.kit_cls = 0; })")
                        facts = page.evaluate("""() => ({
                          open: !!document.querySelector('dialog[open]'),
                          theme: document.documentElement.dataset.theme,
                          sideways: document.documentElement.scrollWidth > innerWidth,
                          cls: window.kit_cls,
                        })""")
                        self.assertTrue(facts["open"])
                        self.assertEqual(facts["theme"], theme)
                        self.assertFalse(facts["sideways"])
                        self.assertLess(facts["cls"], 0.1)
                        self.assertEqual(errors, [])
                        page.keyboard.press("Escape")
                        page.wait_for_function("() => !document.querySelector('dialog[open]')")
                        trigger = page.get_by_role("button", name="Settings").first
                        self.assertTrue(trigger.evaluate("button => button === document.activeElement"))

    def test_the_settings_dialog_window_keeps_focus_and_place(self):
        for name, options in screens(self.playwright.devices):
            with self.subTest(screen=name):
                context = self.browser.new_context(**options, reduced_motion="reduce")
                self.addCleanup(context.close)
                context.add_init_script(CLS_OBSERVER)
                context.add_init_script(GEIST_FONT_FACE)
                page = context.new_page()
                page.goto(f"{SETTINGS_DIALOG}#dialog")
                wait_for_geist(page)
                page.evaluate("() => document.fonts.ready.then(() => new Promise(requestAnimationFrame)).then(() => new Promise(requestAnimationFrame)).then(() => { window.kit_cls = 0; })")
                page.keyboard.press("Escape")
                page.wait_for_function("() => !document.querySelector('dialog[open]')")
                trigger = page.get_by_role("button", name="Settings").first
                trigger.click()
                page.wait_for_function("() => document.querySelector('dialog[open]')?.id === 'window_dialog'")
                self.check_step(page)
                box = page.locator("dialog[open]").bounding_box()
                close_box = page.locator("#window_dialog .sc_close").bounding_box()
                profile = page.get_by_role("button", name="Profile")
                if not profile.is_visible():
                    page.locator("#window_dialog .sc_back").click()
                profile.click()
                self.check_step(page, box)
                close_now = page.locator("#window_dialog .sc_close").bounding_box()
                for key in ("x", "y", "width", "height"):
                    self.assertLessEqual(abs(close_now[key] - close_box[key]), 1, key)
                self.assertEqual(page.locator("#window_dialog .sc_title").text_content(), "Profile")
                page.keyboard.press("Escape")
                self.assertFalse(self.check_step(page)["open"])
                self.assertTrue(trigger.evaluate("button => button === document.activeElement"))


class KitDialogHeightBrowserTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sync_playwright is None:
            skip_or_fail("Playwright is not installed. Run: pip install -r requirements-dev.txt")
        cls.playwright = sync_playwright().start()
        cls.browsers = {}
        for engine in ("chromium", "webkit"):
            if engine == "webkit" and not pathlib.Path(cls.playwright.webkit.executable_path).exists():
                cls.browsers[engine] = None
                continue
            try:
                cls.browsers[engine] = getattr(cls.playwright, engine).launch()
            except PlaywrightError as error:
                for browser in filter(None, cls.browsers.values()):
                    browser.close()
                cls.playwright.stop()
                skip_or_fail(f"the Playwright {engine} does not start. Run: python3 -m playwright install {engine} ({error.message.splitlines()[0]})")

    @classmethod
    def tearDownClass(cls):
        for browser in filter(None, cls.browsers.values()):
            browser.close()
        cls.playwright.stop()

    def launched(self, engine):
        if self.browsers[engine] is None:
            self.skipTest(WEBKIT_MISSING)
        return self.browsers[engine]

    def open(self, browser, url, engine, width=390, height=844):
        context = browser.new_context(viewport={"width": width, "height": height}, reduced_motion="reduce")
        self.addCleanup(context.close)
        context.add_init_script(GEIST_FONT_FACE)
        if engine == "older WebKit":
            context.add_init_script(OLDER_WEBKIT)
        page = context.new_page()
        page.goto(url)
        wait_for_geist(page)
        page.wait_for_function("() => document.querySelector('dialog.sketch-dialog[open]')")
        # Why: the kit places an older WebKit window in a ResizeObserver callback, and that callback runs when the browser draws the first frame.
        page.evaluate(FRAME_DRAWN)
        return page

    def test_each_window_is_as_tall_as_its_content_and_centred(self):
        for name in self.browsers:
            for engine in ("kit", "older WebKit"):
                for url in CONTENT_HIGH:
                    with self.subTest(browser=name, engine=engine, window=url.rsplit("/", 2)[-2:]):
                        window = self.open(self.launched(name), url, engine).evaluate(HEIGHT)
                        self.assertLessEqual(window["height"], window["content"] + 1)
                        self.assertLessEqual(abs(window["above"] - window["below"]), 1)

    def test_a_window_with_its_own_top_margin_keeps_it_in_an_older_webkit(self):
        for name in self.browsers:
            for engine in ("kit", "older WebKit"):
                with self.subTest(browser=name, engine=engine):
                    page = self.open(self.launched(name), SEARCH + "#results", engine)
                    self.assertEqual(round(page.locator("dialog.search_window[open]").bounding_box()["y"]), 96)
    def test_an_older_webkit_window_keeps_its_place_while_it_closes_and_clears_it_after(self):
        cleared = "id => !document.getElementById(id).style.insetBlock && !document.getElementById(id).style.top"
        for name in self.browsers:
            with self.subTest(browser=name):
                context = self.launched(name).new_context(viewport={"width": 390, "height": 844}, reduced_motion="no-preference")
                self.addCleanup(context.close)
                context.add_init_script(GEIST_FONT_FACE)
                context.add_init_script(OLDER_WEBKIT)
                page = context.new_page()
                page.goto(EDIT + "#saved")
                wait_for_geist(page)
                page.get_by_role("button", name="Edit the display name").click()
                page.wait_for_function("() => document.getElementById('edit_saved').open && !document.getAnimations().length")
                opened = page.evaluate(HEIGHT)
                self.assertLessEqual(opened["height"], opened["content"] + 1)
                heights = page.evaluate("""async () => {
                  const dialog = document.getElementById('edit_saved');
                  dialog.querySelector('[data-sketch-close]').click();
                  const heights = [];
                  while (dialog.checkVisibility()) {
                    heights.push(dialog.getBoundingClientRect().height);
                    await new Promise(requestAnimationFrame);
                  }
                  return heights;
                }""")
                self.assertLessEqual(max(heights, default=0), opened["height"] + 1)
                page.wait_for_function(cleared, arg="edit_saved")
                page.evaluate("() => { location.hash = 'open'; }")
                page.wait_for_function("() => document.getElementById('edit_open').style.top")
                page.evaluate("() => { location.hash = 'saved'; }")
                page.wait_for_function(cleared, arg="edit_open")

if __name__ == "__main__":
    unittest.main()
