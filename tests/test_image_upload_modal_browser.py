import os
import pathlib
import unittest

try:
    from playwright.sync_api import Error as PlaywrightError
    from playwright.sync_api import expect, sync_playwright
except ImportError:
    sync_playwright = None

ROOT = pathlib.Path(__file__).parents[1]
MODAL = (ROOT / "patterns" / "data" / "image-upload-modal" / "sketch.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"
MB = 1024 * 1024

PHONE = [(390, 844), (844, 390)]
SIZES = [(390, 844), (844, 390), (820, 1180), (1280, 800), (1920, 1080), (360, 800), (466, 678), (984, 1016), (1536, 864), (2560, 1440)]
DEVICES = ["Galaxy Z Fold 7", "Galaxy Z Fold 7 Cover", "Galaxy Z Flip 7", "Galaxy Z Flip 7 Cover"]
DUO = [(466, 678), (890, 626)]

CLS_OBSERVER = """
window.um_cls = 0;
new PerformanceObserver(list => {
  for (const entry of list.getEntries()) if (!entry.hadRecentInput) window.um_cls += entry.value;
}).observe({ type: 'layout-shift', buffered: true });
"""


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


def screens(devices):
    if os.environ.get("UI_MATRIX") != "full":
        return [(f"{w}x{h}", {"viewport": {"width": w, "height": h}}) for w, h in PHONE]
    touch = {"device_scale_factor": 3, "is_mobile": True, "has_touch": True}
    return (
        [(f"{w}x{h}", {"viewport": {"width": w, "height": h}}) for w, h in SIZES]
        + [(name, devices[name]) for name in DEVICES]
        + [(f"iPhone Duo {w}x{h}", {"viewport": {"width": w, "height": h}, **touch}) for w, h in DUO]
    )


class ImageUploadModalBrowserTest(unittest.TestCase):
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

    def open(self, options, state):
        context = self.browser.new_context(**options)
        self.addCleanup(context.close)
        context.add_init_script(CLS_OBSERVER)
        page = context.new_page()
        self.errors = []
        page.on("pageerror", lambda error: self.errors.append(str(error)))
        page.goto(f"{MODAL}#{state}")
        return page

    def check(self, page, dialog_box=None):
        facts = page.evaluate("""() => ({
            sideways: document.documentElement.scrollWidth > innerWidth,
            cls: window.um_cls,
            open: !!document.querySelector('dialog[open]'),
            focus_inside: !!document.activeElement?.closest('dialog[open]'),
        })""")
        self.assertFalse(facts["sideways"])
        self.assertLess(facts["cls"], 0.1)
        if facts["open"]:
            self.assertTrue(facts["focus_inside"])
        if dialog_box:
            now = page.locator("dialog[open]").bounding_box()
            for key in ("x", "y", "width", "height"):
                self.assertLessEqual(abs(now[key] - dialog_box[key]), 1, key)
        self.assertEqual(self.errors, [])

    def check_cover(self, page):
        facts = page.evaluate("""() => {
            const dialog = document.querySelector('dialog[open]');
            const style = getComputedStyle(dialog);
            const outline = dialog.querySelector(':scope > .sketch-outline');
            const box = dialog.getBoundingClientRect();
            return {
                width: innerWidth, height: innerHeight,
                page: getComputedStyle(document.body).backgroundColor,
                ink: getComputedStyle(document.body).color,
                fill: getComputedStyle(outline).display === 'none' ? style.backgroundColor : getComputedStyle(outline.firstChild).fill,
                backdrop: getComputedStyle(dialog, '::backdrop').backgroundColor,
                animation: style.animationName, opacity: style.opacity,
                box: { left: box.left, right: box.right, bottom: box.bottom },
                scrolls: dialog.scrollHeight > dialog.clientHeight,
                foot: dialog.querySelector('.um-foot').getBoundingClientRect().bottom,
            };
        }""")
        self.assertEqual(facts["fill"], facts["page"])
        self.assertEqual(facts["animation"], "none")
        self.assertEqual(facts["opacity"], "1")
        ink = [round(int(part) / 255, 4) for part in facts["ink"][4:-1].split(",")]
        backdrop = facts["backdrop"].removeprefix("color(srgb ").removesuffix(")").replace("/", " ").split()
        self.assertEqual([round(float(part), 4) for part in backdrop[:3]], ink)
        self.assertEqual(float(backdrop[3]), 0.4)
        self.assertFalse(facts["scrolls"])
        self.assertLessEqual(facts["foot"], facts["height"])
        if facts["width"] <= 600:
            self.assertEqual(facts["box"], {"left": 0, "right": facts["width"], "bottom": facts["height"]})

    def pick(self, page, name, mime, size):
        page.set_input_files("#um-input", files=[{"name": name, "mimeType": mime, "buffer": b"0" * size}])

    def test_whole_upload_stays_in_one_modal(self):
        for label, options in screens(self.playwright.devices):
            with self.subTest(screen=label):
                page = self.open(options, "no-image")
                opener = page.get_by_role("button", name="Upload logo")
                opener_box = opener.bounding_box()
                opener.click()
                expect(page.get_by_role("dialog", name="Upload logo")).to_be_visible()
                expect(page.get_by_role("dialog", name="Upload logo")).to_have_class("sketch-dialog sketch-motion-open")
                expect(page.get_by_role("button", name="Choose an image", exact=True)).to_be_focused()
                box = page.locator("dialog[open]").bounding_box()
                self.check(page, box)

                self.pick(page, "notes.pdf", "application/pdf", 10)
                expect(page.get_by_role("alert")).to_have_text("Error: notes.pdf is not a PNG, JPG or WebP image.")
                expect(page.get_by_role("button", name="Choose an image", exact=True)).to_be_focused()
                self.check(page, box)

                self.pick(page, "team-photo-raw.png", "image/png", 11 * MB)
                expect(page.get_by_role("alert")).to_have_text("Error: team-photo-raw.png is 11 MB. The limit is 10 MB.")
                self.check(page, box)

                self.pick(page, "team-logo.png", "image/png", 2 * MB)
                expect(page.get_by_role("button", name="Save", exact=True)).to_be_focused()
                self.check(page, box)
                page.get_by_role("slider", name="Zoom").fill("1.8")
                expect(page.locator("[data-zoom-words]")).to_have_text("1.8×")
                image = page.locator(".av-stage-photo")
                before = image.get_attribute("viewBox")
                page.get_by_role("application").press("ArrowLeft")
                self.assertNotEqual(image.get_attribute("viewBox"), before)
                self.check(page, box)

                page.get_by_role("button", name="Save", exact=True).click()
                expect(page.get_by_role("progressbar")).to_be_visible()
                expect(page.get_by_role("button", name="Cancel upload")).to_be_focused()
                self.check(page, box)
                page.keyboard.press("Escape")
                expect(page.get_by_role("button", name="Save", exact=True)).to_be_focused()
                expect(page.locator("[data-zoom-words]")).to_have_text("1.8×")
                self.check(page, box)

                page.get_by_role("button", name="Save", exact=True).click()
                page.wait_for_url("**#done", timeout=10000)
                expect(page.locator("dialog[open]")).to_have_count(0)
                expect(page.get_by_role("img", name="Current logo")).to_be_visible()
                changer = page.get_by_role("button", name="Change logo")
                expect(changer).to_be_focused()
                self.assertLessEqual(abs(changer.bounding_box()["y"] - opener_box["y"]), 1)
                self.check(page)

    def test_escape_closes_and_keeps_the_old_image(self):
        for label, options in screens(self.playwright.devices):
            with self.subTest(screen=label):
                page = self.open(options, "done")
                page.get_by_role("button", name="Change logo").click()
                expect(page.get_by_role("dialog", name="Change logo")).to_be_visible()
                page.keyboard.press("Escape")
                expect(page.locator("dialog[open]")).to_have_count(0)
                expect(page.get_by_role("img", name="Current logo")).to_be_visible()
                expect(page.get_by_role("button", name="Change logo")).to_be_focused()
                self.check(page)

    def test_try_again_sends_the_same_crop(self):
        for label, options in screens(self.playwright.devices) + [("390x664", {"viewport": {"width": 390, "height": 664}})]:
            with self.subTest(screen=label):
                page = self.open(options, "upload-failed")
                retry = page.get_by_role("button", name="Try again")
                expect(retry).to_be_focused()
                self.check_cover(page)
                self.assertIn("The upload failed", retry.evaluate("button => document.getElementById(button.getAttribute('aria-describedby')).textContent"))
                box = page.locator("dialog[open]").bounding_box()
                view = page.locator(".av-stage-photo").get_attribute("viewBox")
                retry.click()
                expect(page.get_by_role("progressbar")).to_be_visible()
                self.assertEqual(page.locator(".av-stage-photo").get_attribute("viewBox"), view)
                self.check(page, box)

    def test_a_drop_outside_the_modal_opens_no_file(self):
        page = self.open({"viewport": {"width": 390, "height": 844}}, "pick")
        drop = """target => {
            const data = new DataTransfer();
            data.items.add(new File(['%PDF'], 'notes.pdf', { type: 'application/pdf' }));
            const event = new DragEvent('drop', { dataTransfer: data, bubbles: true, cancelable: true });
            document.querySelector(target).dispatchEvent(event);
            return event.defaultPrevented;
        }"""
        self.assertTrue(page.evaluate(drop, "h1"))
        self.assertTrue(page.url.endswith("#pick"))
        self.assertTrue(page.evaluate(drop, ".ff-zone"))
        expect(page.get_by_role("alert")).to_have_text("Error: notes.pdf is not a PNG, JPG or WebP image.")
        self.check(page)


if __name__ == "__main__":
    unittest.main()
