"""Browser checks of the kit dialog, in the headless Chromium of Playwright.

Up to 600 px, the kit dialog is a full-width sheet at the foot of the screen, with a solid page fill and a backdrop that dims the page.
Above 600 px, it stays a centred window. It fades in only when its trigger opens it.

Install: pip install -r requirements-dev.txt && python3 -m playwright install chromium
Without Playwright or its browser, these tests skip. With REQUIRE_BROWSER_TESTS=1, they fail instead.
"""
import os
import pathlib
import unittest

try:
    from playwright.sync_api import Error as PlaywrightError
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None

ROOT = pathlib.Path(__file__).parents[1]
EDIT = (ROOT / "patterns" / "data" / "edit-dialog" / "sketch.html").as_uri()
SHEETS = (
    (EDIT, "open", "edit_open"),
    ((ROOT / "patterns" / "settings" / "settings" / "sketch.html").as_uri(), "sign-out-confirm", "fw_confirm"),
    ((ROOT / "templates" / "menu" / "command-palette" / "sketch.html").as_uri(), "palette", "palette"),
)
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
PAGE = "rgb(251, 251, 248)"
INK_40 = "color(srgb 0.105882 0.105882 0.0980392 / 0.4)"
DARK_PAGE_80 = "color(srgb 0.0784314 0.0823529 0.0745098 / 0.8)"

DIALOG = """id => {
  const dialog = document.getElementById(id);
  const box = dialog.getBoundingClientRect();
  const style = getComputedStyle(dialog);
  const outline = dialog.querySelector(':scope > .sketch-outline');
  return {
    open: dialog.open,
    box: [box.left, box.right, box.bottom].map(Math.round),
    fill: style.backgroundColor,
    border_bottom: style.borderBottomWidth,
    outline_shown: !!outline && getComputedStyle(outline).display !== 'none',
    backdrop: getComputedStyle(dialog, '::backdrop').backgroundColor,
    fades: document.getAnimations().filter(animation => animation.effect.target === dialog).map(animation => animation.effect.pseudoElement || 'box'),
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
        page = context.new_page()
        page.goto(f"{url}?theme={theme}#{state}")
        page.wait_for_function("() => window.initSketch")
        return page

    def test_a_dialog_on_a_phone_is_a_solid_sheet_over_a_dim_backdrop(self):
        for url, state, dialog_id in SHEETS:
            with self.subTest(dialog=dialog_id):
                page = self.open(state, motion="reduce", url=url)
                page.wait_for_function("id => document.getElementById(id).open", arg=dialog_id)
                dialog = page.evaluate(DIALOG, dialog_id)
                self.assertEqual(dialog["box"], [0, 390, 844])
                self.assertEqual(dialog["fill"], PAGE)
                self.assertEqual(dialog["border_bottom"], "0px")
                self.assertFalse(dialog["outline_shown"])
                self.assertEqual(dialog["backdrop"], INK_40)
                self.assertFalse(dialog["sideways"])

    def test_the_dark_backdrop_dims_with_the_page(self):
        page = self.open("open", theme="dark")
        page.wait_for_function("() => document.getElementById('edit_open').open")
        self.assertEqual(page.evaluate(DIALOG, "edit_open")["backdrop"], DARK_PAGE_80)

    def test_the_sheet_ends_at_600_px_and_a_wider_screen_keeps_the_centred_window(self):
        sheet = self.open("open", width=600, height=800)
        sheet.wait_for_function("() => document.getElementById('edit_open').open")
        self.assertEqual(sheet.evaluate(DIALOG, "edit_open")["box"], [0, 600, 800])
        window = self.open("open", width=601, height=800)
        window.wait_for_function("() => document.getElementById('edit_open').open")
        dialog = window.evaluate(DIALOG, "edit_open")
        left, right, bottom = dialog["box"]
        self.assertAlmostEqual(left + right, 601, delta=1)
        self.assertLessEqual(right - left, 480)
        self.assertLess(bottom, 800)
        self.assertTrue(dialog["outline_shown"])

    def test_only_the_trigger_fades_the_dialog_and_its_backdrop_in(self):
        for opened_by, motion, fades in (("trigger", "no-preference", ["::backdrop", "box"]), ("trigger", "reduce", []), ("address", "no-preference", [])):
            with self.subTest(opened_by=opened_by, motion=motion):
                if opened_by == "trigger":
                    page = self.open("saved", motion=motion)
                    page.get_by_role("button", name="Edit the display name").click()
                    dialog_id = "edit_saved"
                else:
                    page = self.open("open", motion=motion)
                    page.wait_for_function("() => document.getElementById('edit_open').open")
                    dialog_id = "edit_open"
                dialog = page.evaluate(DIALOG, dialog_id)
                self.assertTrue(dialog["open"])
                self.assertEqual(sorted(dialog["fades"]), fades)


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
                page = context.new_page()
                page.goto(f"{EDIT}#saved")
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


if __name__ == "__main__":
    unittest.main()
