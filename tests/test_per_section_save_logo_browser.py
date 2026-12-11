"""Browser checks of the Logo row of the per-section save settings, in the headless Chromium of Playwright.

The logo is the control, as the avatar of profile/avatar-upload. A click opens the pick step of
data/image-upload-modal, and the x removes the logo with "Removed" and "Undo".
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
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        self.addCleanup(lambda: self.assertEqual(errors, []))
        page.goto(f"{url}#{state}")
        return page

    def row(self, page, state):
        return page.locator(f'section[data-state="{state}"] [data-row="logo"]')

    def assert_steady(self, page):
        self.assertEqual(page.evaluate("document.documentElement.scrollWidth - innerWidth"), 0)
        self.assertLess(page.evaluate("window.__shift"), 0.1)

    def test_the_logo_opens_the_pick_step_and_escape_closes_it(self):
        for name, options in self.targets():
            for kind, url in FILES.items():
                with self.subTest(target=name, file=kind):
                    page = self.open(url, "idle", options)
                    logo = self.row(page, "idle").get_by_role("button", name="Change logo")
                    expect(self.row(page, "idle").get_by_role("button", name="Upload")).to_have_count(0)
                    logo.click()
                    expect(page).to_have_url(f"{url}#logo-upload")
                    dialog = page.locator('section[data-state="logo-upload"] dialog')
                    expect(dialog.get_by_role("heading", name="Change logo")).to_be_visible()
                    expect(dialog.get_by_role("button", name="Choose file")).to_be_focused()
                    box = dialog.bounding_box()
                    page.keyboard.press("Tab")
                    self.assertTrue(dialog.evaluate("node => node.contains(document.activeElement)"))
                    after = dialog.bounding_box()
                    self.assertLessEqual(max(abs(box[k] - after[k]) for k in box), 1)
                    self.assert_steady(page)
                    page.keyboard.press("Escape")
                    expect(page).to_have_url(f"{url}#idle")
                    expect(logo).to_be_focused()
                    self.assert_steady(page)

    def test_the_x_removes_the_logo_and_undo_puts_it_back(self):
        for name, options in self.targets():
            for kind, url in FILES.items():
                with self.subTest(target=name, file=kind):
                    page = self.open(url, "idle", options)
                    row = self.row(page, "idle")
                    row.get_by_role("button", name="Remove logo").click()
                    expect(row.get_by_role("button", name="Upload logo")).to_be_focused()
                    expect(row.get_by_role("button", name="Remove logo")).to_be_hidden()
                    expect(row.get_by_role("status")).to_have_text("RemovedUndo")
                    row.get_by_role("button", name="Undo").click()
                    expect(row.get_by_role("button", name="Change logo")).to_be_focused()
                    expect(row.get_by_role("button", name="Remove logo")).to_be_visible()
                    expect(row.get_by_role("status")).to_have_text("Saved")
                    self.assert_steady(page)

    def test_an_empty_row_opens_upload_and_cancel_goes_back(self):
        for kind, url in FILES.items():
            with self.subTest(file=kind):
                page = self.open(url, "no-logo")
                row = self.row(page, "no-logo")
                expect(row.get_by_role("button", name="Remove logo")).to_be_hidden()
                row.get_by_role("button", name="Upload logo").press("Enter")
                dialog = page.locator('section[data-state="logo-upload"] dialog')
                expect(dialog.get_by_role("heading", name="Upload logo")).to_be_visible()
                dialog.get_by_role("button", name="Cancel").click()
                expect(page).to_have_url(f"{url}#no-logo")
                expect(row.get_by_role("button", name="Upload logo")).to_be_focused()

    def test_a_chosen_file_sets_the_logo_and_saves_the_row(self):
        for kind, url in FILES.items():
            with self.subTest(file=kind):
                page = self.open(url, "logo-removed")
                row = self.row(page, "logo-removed")
                expect(row.get_by_role("status")).to_have_text("RemovedUndo")
                row.get_by_role("button", name="Upload logo").click()
                page.locator('section[data-state="logo-upload"] [data-logo-file]').set_input_files(
                    files=[{"name": "harbor-logo.png", "mimeType": "image/png", "buffer": b"\x89PNG"}]
                )
                expect(page).to_have_url(f"{url}#logo-removed")
                expect(row.get_by_role("button", name="Change logo")).to_be_focused()
                expect(row.get_by_role("status")).to_have_text("Saved")


if __name__ == "__main__":
    unittest.main()
