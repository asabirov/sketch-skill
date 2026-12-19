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
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        self.errors = []
        page.on("pageerror", lambda error: self.errors.append(str(error)))
        page.goto(f"{MODAL}#{state}")
        wait_for_geist(page)
        return page

    def settle(self, page):
        page.wait_for_function("() => !document.getAnimations().some(motion => motion.effect.target?.matches('dialog'))")

    def check(self, page, dialog_box=None):
        self.settle(page)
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

    def check_cover(self, page, fits=True):
        self.settle(page)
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
                blur: getComputedStyle(dialog, '::backdrop').backdropFilter,
                moves: dialog.classList.contains('sketch-dialog-moves'), opacity: style.opacity,
                box: { left: box.left, right: box.right, bottom: box.bottom },
                scrolls: dialog.scrollHeight > dialog.clientHeight,
                foot: dialog.querySelector(':scope > .sketch-row').getBoundingClientRect().bottom,
            };
        }""")
        self.assertEqual(facts["fill"], facts["page"])
        self.assertFalse(facts["moves"])
        self.assertEqual(facts["opacity"], "1")
        page_rgb = [round(int(part) / 255, 4) for part in facts["page"][4:-1].split(",")]
        backdrop = facts["backdrop"].removeprefix("color(srgb ").removesuffix(")").replace("/", " ").split()
        self.assertEqual([round(float(part), 4) for part in backdrop[:3]], page_rgb)
        self.assertEqual(float(backdrop[3]), 0.4)
        self.assertEqual(facts["blur"], "blur(8px)")
        if fits:
            self.assertFalse(facts["scrolls"])
            self.assertLessEqual(facts["foot"], facts["height"])
        side = (facts["width"] - min(480, max(312, facts["width"] - 64), facts["width"] - 32)) / 2
        self.assertLessEqual(abs(facts["box"]["left"] - side), 0.5)
        self.assertLessEqual(abs(facts["box"]["right"] - (facts["width"] - side)), 0.5)
        self.assertLessEqual(facts["box"]["bottom"], facts["height"] - 16)

    def pick(self, page, name, mime, size):
        page.set_input_files("#um-input", files=[{"name": name, "mimeType": mime, "buffer": b"0" * size}])

    def view_width(self, page):
        return float(page.locator(".av-stage-photo").get_attribute("viewBox").split()[2])

    def test_whole_upload_stays_in_one_modal(self):
        for label, options in screens(self.playwright.devices):
            with self.subTest(screen=label):
                page = self.open(options, "no-image")
                opener = page.get_by_role("button", name="Upload logo")
                opener_box = opener.bounding_box()
                opener.click()
                dialog = page.get_by_role("dialog", name="Upload logo")
                expect(dialog).to_be_visible()
                expect(dialog).to_have_class("sketch-dialog um-dialog sketch-dialog-moves")
                expect(dialog).to_have_accessible_description("Use an image of at least 256 × 256 pixels.")
                zone = page.get_by_role("button", name="Drag and drop here or click to upload")
                expect(zone).to_be_focused()
                expect(zone).to_have_accessible_name("Drag and drop here or click to upload PNG, JPG or WebP, up to 10 MB")
                expect(page.get_by_role("button", name="Cancel")).to_be_visible()
                expect(page.get_by_role("button", name="Save", exact=True)).to_be_disabled()
                expect(page.get_by_role("button", name="Remove")).to_have_count(0)
                self.check(page)
                pick_box = page.locator("dialog[open]").bounding_box()

                with page.expect_file_chooser() as chooser:
                    zone.click()
                chooser.value.set_files(files=[{"name": "notes.pdf", "mimeType": "application/pdf", "buffer": b"0" * 10}])
                expect(page.get_by_role("alert")).to_have_text("Error: notes.pdf is not a PNG, JPG or WebP image.")
                expect(zone).to_be_focused()
                self.check(page, pick_box)

                self.pick(page, "team-photo-raw.png", "image/png", 11 * MB)
                expect(page.get_by_role("alert")).to_have_text("Error: team-photo-raw.png is 11 MB. The limit is 10 MB.")
                self.check(page, pick_box)

                self.pick(page, "team-logo.png", "image/png", 2 * MB)
                expect(page.get_by_role("dialog", name="Edit logo")).to_have_accessible_description("Scroll to resize the image. Drag to move it.")
                expect(page.get_by_role("slider")).to_have_count(0)
                self.check(page)
                crop_box = page.locator("dialog[open]").bounding_box()
                stage = page.get_by_role("application")
                expect(stage).to_be_focused()
                self.assertEqual(self.view_width(page), 600)
                stage.hover()
                page.mouse.wheel(0, -100)
                self.assertAlmostEqual(self.view_width(page), 600 / 1.1, places=3)
                stage.press("+")
                self.assertAlmostEqual(self.view_width(page), 600 / 1.2, places=3)
                stage.press("-")
                self.assertAlmostEqual(self.view_width(page), 600 / 1.1, places=3)
                for _ in range(30):
                    stage.press("+")
                self.assertAlmostEqual(self.view_width(page), 200, places=3)
                image = page.locator(".av-stage-photo")
                before = image.get_attribute("viewBox")
                stage.press("ArrowLeft")
                self.assertNotEqual(image.get_attribute("viewBox"), before)
                zoomed = image.get_attribute("viewBox")
                self.check(page, crop_box)

                page.get_by_role("button", name="Save", exact=True).click()
                expect(page.get_by_role("progressbar", name="Uploading team-logo.png")).to_be_visible()
                expect(page.get_by_role("button", name="Cancel", exact=True)).to_be_focused()
                self.check(page, crop_box)
                page.keyboard.press("Escape")
                expect(stage).to_be_focused()
                self.assertEqual(image.get_attribute("viewBox"), zoomed)
                self.check(page, crop_box)

                page.get_by_role("button", name="Save", exact=True).click()
                page.wait_for_url("**#done", timeout=10000)
                expect(page.locator("dialog[open]")).to_have_count(0)
                expect(page.get_by_role("status")).to_have_text("Logo updated.")
                expect(page.get_by_role("img", name="Current logo")).to_be_visible()
                changer = page.get_by_role("button", name="Edit logo")
                expect(changer).to_be_focused()
                self.assertLessEqual(abs(changer.bounding_box()["y"] - opener_box["y"]), 1)
                self.check(page)

                changer.click()
                expect(page.get_by_role("dialog", name="Edit logo")).to_be_visible()
                expect(page.locator("dialog[open] .um-name")).to_have_text("team-logo.png")
                expect(page.get_by_role("button", name="Remove")).to_be_visible()
                expect(page.get_by_role("button", name="Upload new logo Drag and drop here or click to upload")).to_be_focused()
                expect(page.get_by_role("button", name="Save", exact=True)).to_be_disabled()
                self.check(page)

    def test_two_fingers_zoom_the_image_on_a_phone(self):
        context = self.browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=3, is_mobile=True, has_touch=True)
        self.addCleanup(context.close)
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        page.goto(f"{MODAL}#edit")
        wait_for_geist(page)
        stage = page.get_by_role("application").bounding_box()
        x, y = stage["x"] + stage["width"] / 2, stage["y"] + stage["height"] / 2
        touch = context.new_cdp_session(page)
        fingers = lambda gap: [{"x": x - gap, "y": y, "id": 0}, {"x": x + gap, "y": y, "id": 1}]
        touch.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": fingers(40)})
        for gap in (50, 60, 70, 80):
            touch.send("Input.dispatchTouchEvent", {"type": "touchMove", "touchPoints": fingers(gap)})
        touch.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
        self.assertAlmostEqual(self.view_width(page), 300, places=3)

    def test_escape_closes_and_keeps_the_old_image(self):
        for label, options in screens(self.playwright.devices):
            with self.subTest(screen=label):
                page = self.open(options, "done")
                page.get_by_role("button", name="Edit logo").click()
                expect(page.get_by_role("dialog", name="Edit logo")).to_be_visible()
                page.keyboard.press("Escape")
                expect(page.locator("dialog[open]")).to_have_count(0)
                page.wait_for_function("() => !document.getElementById('um-dialog').classList.contains('sketch-dialog-moves')")
                expect(page.get_by_role("img", name="Current logo")).to_be_visible()
                expect(page.get_by_role("button", name="Edit logo")).to_be_focused()
                self.check(page)

    def test_try_again_sends_the_same_crop(self):
        for label, options in screens(self.playwright.devices) + [("390x664", {"viewport": {"width": 390, "height": 664}})]:
            with self.subTest(screen=label):
                page = self.open(options, "upload-failed")
                retry = page.get_by_role("button", name="Try again")
                self.check_cover(page)
                self.assertIn("The upload failed", retry.evaluate("button => document.getElementById(button.getAttribute('aria-describedby')).textContent"))
                box = page.locator("dialog[open]").bounding_box()
                view = page.locator(".av-stage-photo").get_attribute("viewBox")
                retry.click()
                expect(page.get_by_role("progressbar")).to_be_visible()
                self.assertEqual(page.locator(".av-stage-photo").get_attribute("viewBox"), view)
                self.check(page, box)

    def test_the_ring_shows_the_percent_over_the_image_and_cancel_stops_the_upload(self):
        for reduce, motion in (("no-preference", "stroke-dashoffset 0.3s linear"), ("reduce", "none 0s")):
            with self.subTest(reduced_motion=reduce):
                page = self.open({"viewport": {"width": 390, "height": 844}, "reduced_motion": reduce}, "edit")
                page.get_by_role("button", name="Save", exact=True).click()
                ring = page.get_by_role("progressbar", name="Uploading team-logo.png")
                expect(ring).to_be_visible()
                fill = page.locator(".um-ring-fill")
                stage = page.locator("dialog[open] .av-stage").bounding_box()
                box = ring.bounding_box()
                self.assertAlmostEqual(box["x"] + box["width"] / 2, stage["x"] + stage["width"] / 2, delta=1)
                self.assertAlmostEqual(box["y"] + box["height"] / 2, stage["y"] + stage["height"] / 2, delta=1)
                self.assertEqual(fill.evaluate("circle => { const s = getComputedStyle(circle); return `${s.transitionProperty} ${s.transitionDuration} ${s.transitionTimingFunction}`.replace(' ease', ''); }"), motion)
                page.wait_for_function("() => +document.querySelector('.um-ring').getAttribute('aria-valuenow') > 0")
                value = ring.get_attribute("aria-valuenow")
                expect(page.locator(".um-percent")).to_have_text(f"{value}%")
                self.assertAlmostEqual(float(fill.get_attribute("stroke-dashoffset")), 2 * 3.14159265 * 42 * (1 - int(value) / 100), delta=2)
                page.get_by_role("button", name="Cancel", exact=True).click()
                expect(ring).to_have_count(0)
                expect(page.get_by_role("dialog", name="Edit logo")).to_be_visible()
                page.wait_for_timeout(1500)
                expect(page.get_by_role("dialog", name="Edit logo")).to_be_visible()
                self.assertTrue(page.url.endswith("#edit"))
                self.assertEqual(self.errors, [])

    def test_remove_takes_the_image_away_only_at_save(self):
        for label, options in screens(self.playwright.devices):
            with self.subTest(screen=label):
                page = self.open(options, "current")
                expect(page.get_by_role("dialog", name="Edit logo")).to_have_accessible_description("Use an image of at least 256 × 256 pixels.")
                save = page.get_by_role("button", name="Save", exact=True)
                expect(save).to_be_disabled()
                self.check_cover(page, fits=options.get("viewport", {}).get("height", 800) >= 600)
                box = page.locator("dialog[open]").bounding_box()
                page.get_by_role("button", name="Remove").click()
                expect(save).to_be_enabled()
                expect(save).to_be_focused()
                expect(page.locator("dialog[open] .um-name")).to_have_text("No logo")
                self.check(page, box)
                page.get_by_role("button", name="Cancel").click()
                expect(page.locator("dialog[open]")).to_have_count(0)
                expect(page.get_by_role("img", name="Current logo")).to_be_visible()
                self.check(page)

                page.get_by_role("button", name="Edit logo").click()
                expect(page.locator("dialog[open] .um-name")).to_have_text("team-logo.png")
                page.get_by_role("button", name="Remove").click()
                save.click()
                page.wait_for_url("**#removed")
                expect(page.locator("dialog[open]")).to_have_count(0)
                expect(page.get_by_role("status")).to_have_text("Logo removed.")
                expect(page.get_by_role("img", name="No logo")).to_be_visible()
                expect(page.get_by_role("button", name="Upload logo")).to_be_focused()
                self.check(page)

    def test_a_long_file_name_shortens_and_keeps_the_remove_button_whole(self):
        current_row = """() => {
            const row = document.querySelector('dialog[open] .um-current');
            const name = row.querySelector('.um-name'), remove = row.querySelector('[data-act="remove"]');
            return { name_height: name.offsetHeight, remove_width: remove.offsetWidth, label_out: remove.scrollWidth > remove.clientWidth };
        }"""
        for label, options in screens(self.playwright.devices) + [("360x800", {"viewport": {"width": 360, "height": 800}})]:
            with self.subTest(screen=label):
                page = self.open(options, "current")
                self.settle(page)
                short = page.evaluate(current_row)
                page = self.open(options, "no-image")
                page.get_by_role("button", name="Upload logo").click()
                self.pick(page, "northwind-studio-logo-2026.png", "image/png", 1000)
                page.get_by_role("button", name="Save", exact=True).click()
                page.wait_for_url("**#done", timeout=10000)
                page.get_by_role("button", name="Edit logo").click()
                expect(page.locator("dialog[open] .um-name")).to_have_text("northwind-studio-logo-2026.png")
                self.settle(page)
                long = page.evaluate(current_row)
                self.assertEqual(long["remove_width"], short["remove_width"])
                self.assertFalse(long["label_out"])
                self.assertEqual(long["name_height"], short["name_height"])
                self.check(page)

    def test_a_new_file_cancels_a_pending_remove(self):
        page = self.open({"viewport": {"width": 390, "height": 844}}, "remove-pending")
        self.pick(page, "new-logo.png", "image/png", 1000)
        page.get_by_role("button", name="Replace image").click()
        expect(page.locator("dialog[open] .um-name")).to_have_text("team-logo.png")
        expect(page.get_by_role("button", name="Remove")).to_be_visible()
        expect(page.get_by_role("button", name="Save", exact=True)).to_be_disabled()

    def test_replace_image_goes_back_to_the_pick_step(self):
        page = self.open({"viewport": {"width": 390, "height": 844}}, "edit")
        page.get_by_role("button", name="Replace image").click()
        expect(page.get_by_role("dialog", name="Upload logo")).to_be_visible()
        expect(page.get_by_role("button", name="Drag and drop here or click to upload")).to_be_focused()
        page.get_by_role("button", name="Cancel").click()
        expect(page.locator("dialog[open]")).to_have_count(0)
        self.check(page)

    def test_a_state_opened_by_its_address_shows_no_focus_ring(self):
        for state in ("pick", "wrong-type", "edit", "edit-zoomed", "uploading", "upload-failed", "current", "remove-pending"):
            with self.subTest(state=state):
                page = self.open({"viewport": {"width": 390, "height": 844}}, state)
                self.settle(page)
                rings = page.evaluate("""() => [...document.querySelectorAll('dialog[open], dialog[open] *')]
                    .filter(part => part.matches(':focus-visible') && getComputedStyle(part).outlineStyle !== 'none')
                    .map(part => part.className)""")
                self.assertEqual(rings, [])
                expect(page.locator("dialog[open]")).to_be_focused()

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
        expect(page.get_by_role("dialog", name="Upload logo")).to_be_visible()
        expect(page.get_by_role("alert")).to_have_text("Error: notes.pdf is not a PNG, JPG or WebP image.")
        self.check(page)


if __name__ == "__main__":
    unittest.main()
