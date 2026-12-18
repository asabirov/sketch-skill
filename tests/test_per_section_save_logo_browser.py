"""Browser checks of the Logo row of the per-section save settings, in the headless Chromium of Playwright.

The Logo row shows the logo as a round picture with an Edit link below it. Edit opens the modal of
data/image-upload-modal at its pick step, with the current logo and Remove when the row has one. The
modal does the pick, the edit and the upload with its ring. Remove takes the logo away only at Save.
Each save shows a kit toast that names the change, and a refused save shows an error toast with Retry.
The pattern and the template draw the same page, so each check runs on both files.

By default, the checks run on a phone in portrait and in landscape. With UI_FULL=1, they also run
on each size of the design rules and on the foldable devices.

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

from browser_fonts import GEIST_FONT_FACE, wait_for_geist

ROOT = pathlib.Path(__file__).parents[1]
FILES = {
    "pattern": (ROOT / "patterns" / "settings" / "per-section-save-settings" / "sketch.html").as_uri(),
    "template": (ROOT / "templates" / "settings" / "per-section-save" / "sketch.html").as_uri(),
}
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"
PHONE = [("phone 390x844", {"viewport": {"width": 390, "height": 844}}), ("phone landscape 844x390", {"viewport": {"width": 844, "height": 390}})]
SIZES = ["820x1180", "1280x800", "1920x1080", "360x800", "466x678", "984x1016", "1536x864", "2560x1440"]
DEVICES = ["Galaxy Z Fold 7", "Galaxy Z Fold 7 Cover", "Galaxy Z Flip 7", "Galaxy Z Flip 7 Cover"]
DUO = [(f"iPhone Duo {w}x{h}", {"viewport": {"width": w, "height": h}, "device_scale_factor": 3, "is_mobile": True, "has_touch": True}) for w, h in ((466, 678), (890, 626))]
SHIFTS = """
window.__shift = 0;
new PerformanceObserver(list => { for (const entry of list.getEntries()) if (!entry.hadRecentInput) window.__shift += entry.value; })
  .observe({type: 'layout-shift', buffered: true});
"""

HIT_44 = """button => {
  const box = button.getBoundingClientRect(), x = box.left + box.width / 2, y = box.top + box.height / 2;
  return [[x, y - 21.5], [x, y + 21.5], [x - 21.5, y], [x + 21.5, y]].every(([px, py]) => button.contains(document.elementFromPoint(px, py)));
}"""


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class PerSectionSaveLogoBrowserTest(unittest.TestCase):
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

    def targets(self):
        targets = list(PHONE)
        if os.environ.get("UI_FULL") == "1":
            targets += [(size, {"viewport": dict(zip(("width", "height"), map(int, size.split("x"))))}) for size in SIZES]
            targets += [(name, self.playwright.devices[name]) for name in DEVICES]
            targets += DUO
        return targets

    def open(self, url, state, options=None):
        context = self.browser.new_context(**(options or PHONE[0][1]))
        self.addCleanup(context.close)
        page = context.new_page()
        page.add_init_script(SHIFTS)
        page.add_init_script(GEIST_FONT_FACE)
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        self.addCleanup(lambda: self.assertEqual(errors, []))
        page.goto(f"{url}#{state}")
        wait_for_geist(page)
        return page

    def row(self, page, state):
        return page.locator(f'section[data-state="{state}"] [data-row="logo"]')

    def assert_steady(self, page):
        self.assertEqual(page.evaluate("document.documentElement.scrollWidth - innerWidth"), 0)
        self.assertLess(page.evaluate("window.__shift"), 0.1)

    def dialog(self, page, state):
        return page.locator(f'section[data-state="{state}"] dialog')

    def crop_area(self, dialog):
        return dialog.get_by_role("application", name="Crop area. Plus and minus zoom the image. The arrow keys move it.")

    def save(self, dialog):
        return dialog.get_by_role("button", name="Save", exact=True)

    def test_edit_opens_the_current_logo_and_escape_closes_it(self):
        for name, options in self.targets():
            for kind, url in FILES.items():
                with self.subTest(target=name, file=kind):
                    page = self.open(url, "idle", options)
                    row = self.row(page, "idle")
                    expect(row.get_by_role("img", name="Current logo")).to_be_visible()
                    expect(row.get_by_role("button")).to_have_count(1)
                    edit = row.get_by_role("button", name="Edit")
                    edit.scroll_into_view_if_needed()
                    self.assertTrue(edit.evaluate(HIT_44))
                    rest = edit.evaluate("button => getComputedStyle(button).textDecorationColor")
                    edit.hover()
                    self.assertNotEqual(edit.evaluate("button => getComputedStyle(button).textDecorationColor"), rest)
                    edit.click()
                    expect(page).to_have_url(f"{url}#logo-current")
                    dialog = self.dialog(page, "logo-current")
                    expect(dialog.get_by_role("heading", name="Edit logo")).to_be_visible()
                    expect(dialog.locator(".um-name")).to_have_text("harbor-logo.png")
                    zone = dialog.get_by_role("button", name="Drag and drop here or click to upload")
                    expect(zone).to_be_focused()
                    expect(zone).to_have_accessible_name("Upload new logo Drag and drop here or click to upload PNG, JPG or WebP, up to 10 MB")
                    expect(self.save(dialog)).to_be_disabled()
                    box = dialog.bounding_box()
                    page.keyboard.press("Tab")
                    self.assertTrue(dialog.evaluate("node => node.contains(document.activeElement)"))
                    after = dialog.bounding_box()
                    self.assertLessEqual(max(abs(box[k] - after[k]) for k in box), 1)
                    self.assert_steady(page)
                    page.keyboard.press("Escape")
                    expect(page).to_have_url(f"{url}#idle")
                    expect(edit).to_be_focused()
                    self.assert_steady(page)

    def toast(self, page, kind="done"):
        return page.locator(f'.as_toast[data-toast="{kind}"]')

    def test_remove_takes_the_logo_away_only_at_save(self):
        for name, options in self.targets():
            for kind, url in FILES.items():
                with self.subTest(target=name, file=kind):
                    page = self.open(url, "idle", options)
                    row = self.row(page, "idle")
                    edit = row.get_by_role("button", name="Edit")
                    edit.click()
                    dialog = self.dialog(page, "logo-current")
                    dialog.get_by_role("button", name="Remove").click()
                    expect(page).to_have_url(f"{url}#logo-remove")
                    dialog = self.dialog(page, "logo-remove")
                    expect(dialog.locator(".um-name")).to_have_text("No logo")
                    expect(self.save(dialog)).to_be_enabled()
                    expect(self.save(dialog)).to_be_focused()
                    dialog.get_by_role("button", name="Cancel").click()
                    expect(page).to_have_url(f"{url}#idle")
                    expect(row.get_by_role("img", name="Current logo")).to_be_visible()
                    edit.click()
                    self.dialog(page, "logo-current").get_by_role("button", name="Remove").click()
                    self.save(self.dialog(page, "logo-remove")).click()
                    expect(page).to_have_url(f"{url}#idle")
                    expect(row.get_by_role("img", name="No logo")).to_be_visible()
                    expect(edit).to_be_focused()
                    expect(self.toast(page).get_by_role("status")).to_have_text("Logo removed.")
                    expect(page.get_by_role("button", name="Undo")).to_have_count(0)
                    expect(page.locator("section:not([hidden]) main")).not_to_contain_text("Removed")
                    self.assert_steady(page)

    def test_update_shows_a_toast_that_names_the_change(self):
        for name, options in self.targets():
            for kind, url in FILES.items():
                with self.subTest(target=name, file=kind):
                    page = self.open(url, "name-editor", options)
                    page.locator('section[data-state="name-editor"]').get_by_role("button", name="Update").click()
                    expect(page).to_have_url(f"{url}#idle")
                    expect(self.toast(page).get_by_role("status")).to_have_text("Display name updated.")
                    main = page.locator('section[data-state="idle"] main')
                    for word in ("Saving", "Saved"):
                        expect(main).not_to_contain_text(word)
                    self.assert_steady(page)

    def test_a_theme_pick_shows_its_toast_over_the_window(self):
        for kind, url in FILES.items():
            with self.subTest(file=kind):
                page = self.open(url, "theme-editor")
                dialog = page.locator('section[data-state="theme-editor"] dialog')
                dialog.get_by_role("radio", name="Dark").click()
                expect(dialog.locator(".as_toast").get_by_role("status")).to_have_text("Theme updated.")
                expect(self.toast(page)).to_be_visible()

    def test_a_refused_save_shows_an_error_toast_with_retry(self):
        for name, options in self.targets():
            for kind, url in FILES.items():
                with self.subTest(target=name, file=kind):
                    page = self.open(url, "failed", options)
                    row = page.locator('section[data-state="failed"] [data-row="name"]')
                    expect(row.locator(".as_value")).to_have_text("Sam Rivera")
                    expect(row).not_to_contain_text("Error")
                    failed = self.toast(page, "failed")
                    expect(failed.get_by_role("alert")).to_have_text("Display name was not saved.")
                    box = failed.bounding_box()
                    failed.get_by_role("button", name="Retry").focus()
                    after = failed.bounding_box()
                    self.assertLessEqual(max(abs(box[k] - after[k]) for k in box), 1)
                    page.evaluate("scrollTo(0, document.documentElement.scrollHeight)")
                    delete = page.locator('section[data-state="failed"]').get_by_role("button", name="Delete account").bounding_box()
                    self.assertLessEqual(delete["y"] + delete["height"], failed.bounding_box()["y"])
                    failed.get_by_role("button", name="Retry").click()
                    expect(failed).to_be_hidden()
                    expect(self.toast(page).get_by_role("status")).to_have_text("Display name updated.")
                    expect(row.get_by_role("button", name="Edit")).to_be_focused()
                    expect(row.locator(".as_value")).to_have_text("Sam Rivera")
                    self.assert_steady(page)

    def test_escape_closes_the_error_toast_and_keeps_the_focus_on_the_row(self):
        for kind, url in FILES.items():
            with self.subTest(file=kind):
                page = self.open(url, "failed")
                failed = self.toast(page, "failed")
                failed.get_by_role("button", name="Retry").focus()
                page.keyboard.press("Escape")
                expect(failed).to_be_hidden()
                expect(page.locator('section[data-state="failed"] [data-row="name"]').get_by_role("button", name="Edit")).to_be_focused()
                expect(page).to_have_url(f"{url}#failed")

    def test_an_empty_row_opens_upload_and_cancel_goes_back(self):
        for kind, url in FILES.items():
            with self.subTest(file=kind):
                page = self.open(url, "no-logo")
                row = self.row(page, "no-logo")
                expect(row.get_by_role("img", name="No logo")).to_be_visible()
                row.get_by_role("button", name="Edit").press("Enter")
                dialog = page.locator('section[data-state="logo-upload"] dialog')
                expect(dialog.get_by_role("heading", name="Upload logo")).to_be_visible()
                expect(dialog.get_by_role("button", name="Remove")).to_have_count(0)
                expect(self.save(dialog)).to_be_disabled()
                dialog.get_by_role("button", name="Cancel").click()
                expect(page).to_have_url(f"{url}#no-logo")
                expect(row.get_by_role("button", name="Edit")).to_be_focused()

    def view(self, locator):
        return locator.locator("svg").first.get_attribute("viewBox")

    def test_a_chosen_file_is_edited_and_saved_with_the_ring_and_a_toast(self):
        for name, options in self.targets():
            for kind, url in FILES.items():
                with self.subTest(target=name, file=kind):
                    page = self.open(url, "logo-removed", options)
                    row = self.row(page, "logo-removed")
                    expect(self.toast(page).get_by_role("status")).to_have_text("Logo removed.")
                    row.get_by_role("button", name="Edit").click()
                    dialog = self.dialog(page, "logo-upload")
                    expect(dialog.get_by_role("heading", name="Upload logo")).to_be_visible()
                    dialog.locator('[data-um="file"]').set_input_files(
                        files=[{"name": "northwind-studio-logo-2026.png", "mimeType": "image/png", "buffer": b"\x89PNG"}]
                    )
                    expect(page).to_have_url(f"{url}#logo-edit")
                    dialog = self.dialog(page, "logo-edit")
                    stage = self.crop_area(dialog)
                    expect(stage).to_be_focused()
                    first = self.view(stage)
                    page.keyboard.press("+")
                    page.keyboard.press("+")
                    page.keyboard.press("ArrowLeft")
                    self.assertNotEqual(self.view(stage), first)
                    self.assert_steady(page)
                    self.save(dialog).click()
                    uploading = self.dialog(page, "logo-uploading")
                    ring = uploading.get_by_role("progressbar", name="Uploading northwind-studio-logo-2026.png")
                    expect(ring).to_be_visible()
                    page.wait_for_function("() => +document.querySelector('.um-ring').getAttribute('aria-valuenow') > 0")
                    self.assertEqual(uploading.locator(".um-percent").inner_text(), f"{ring.get_attribute('aria-valuenow')}%")
                    expect(page).to_have_url(f"{url}#logo-removed", timeout=10000)
                    expect(row.get_by_role("button", name="Edit")).to_be_focused()
                    expect(self.toast(page).get_by_role("status")).to_have_text("Logo updated.")
                    picture = row.get_by_role("img", name="Current logo")
                    expect(picture).to_be_visible()
                    saved = self.view(picture)
                    row.get_by_role("button", name="Edit").click()
                    expect(page).to_have_url(f"{url}#logo-current")
                    current = self.dialog(page, "logo-current")
                    expect(current.locator(".um-name")).to_have_text("northwind-studio-logo-2026.png")
                    self.assertEqual(self.view(current.locator(".um-thumb")), saved)
                    self.assertTrue(current.locator(".um-name").evaluate("name => name.offsetHeight < 2 * parseFloat(getComputedStyle(name).fontSize)"))
                    self.assertTrue(current.get_by_role("button", name="Remove").evaluate("button => button.scrollWidth <= button.clientWidth"))

    def test_replace_image_goes_to_the_pick_step_and_cancel_keeps_the_logo(self):
        for kind, url in FILES.items():
            with self.subTest(file=kind):
                page = self.open(url, "idle")
                row = self.row(page, "idle")
                row.get_by_role("button", name="Edit").click()
                self.dialog(page, "logo-current").locator('[data-um="file"]').set_input_files(
                    files=[{"name": "new-logo.png", "mimeType": "image/png", "buffer": b"\x89PNG"}]
                )
                self.dialog(page, "logo-edit").get_by_role("button", name="Replace image").click()
                expect(page).to_have_url(f"{url}#logo-current")
                dialog = self.dialog(page, "logo-current")
                expect(dialog.get_by_role("heading", name="Edit logo")).to_be_visible()
                expect(dialog.get_by_role("button", name="Drag and drop here or click to upload")).to_be_focused()
                expect(dialog.locator(".um-name")).to_have_text("harbor-logo.png")
                dialog.get_by_role("button", name="Cancel").click()
                expect(page).to_have_url(f"{url}#idle")
                expect(row.get_by_role("button", name="Edit")).to_be_focused()
                expect(row.get_by_role("img", name="Current logo")).to_be_visible()

    def test_cancel_and_escape_stop_the_upload_and_try_again_starts_it(self):
        for kind, url in FILES.items():
            with self.subTest(file=kind):
                page = self.open(url, "logo-edit")
                for stop in ("Cancel", "Escape"):
                    dialog = self.dialog(page, "logo-edit")
                    self.save(dialog).click()
                    expect(page).to_have_url(f"{url}#logo-uploading")
                    uploading = self.dialog(page, "logo-uploading")
                    expect(uploading.get_by_role("progressbar")).to_be_visible()
                    if stop == "Cancel":
                        uploading.get_by_role("button", name="Cancel").click()
                    else:
                        page.keyboard.press("Escape")
                    expect(page).to_have_url(f"{url}#logo-edit")
                    expect(self.crop_area(self.dialog(page, "logo-edit"))).to_be_focused()
                page.wait_for_timeout(700)
                expect(page).to_have_url(f"{url}#logo-edit")
                expect(self.toast(page)).to_be_hidden()
                page.goto(f"{url}#logo-failed")
                failed = self.dialog(page, "logo-failed")
                expect(failed.get_by_role("alert")).to_have_text("Error: The upload failed. Check the connection, then try again.")
                failed.get_by_role("button", name="Try again").click()
                expect(page).to_have_url(f"{url}#logo-uploading")
                expect(self.dialog(page, "logo-uploading").get_by_role("progressbar")).to_be_visible()

    def test_a_state_opened_by_its_address_shows_no_focus_ring(self):
        for kind, url in FILES.items():
            for state in ("logo-upload", "logo-current", "logo-remove", "logo-edit", "logo-uploading", "logo-failed"):
                with self.subTest(file=kind, state=state):
                    page = self.open(url, state)
                    expect(self.dialog(page, state)).to_be_visible()
                    rings = page.evaluate("""() => [...document.querySelectorAll('dialog[open], dialog[open] *')]
                        .filter(part => part.matches(':focus-visible') && getComputedStyle(part).outlineStyle !== 'none')
                        .map(part => part.outerHTML.slice(0, 80))""")
                    self.assertEqual(rings, [])

if __name__ == "__main__":
    unittest.main()
