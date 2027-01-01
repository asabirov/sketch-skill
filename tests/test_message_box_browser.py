import pathlib
import tempfile
import unittest

from test_image_upload_modal_browser import CLS_OBSERVER, screens, skip_or_fail

from browser_fonts import GEIST_FONT_FACE, wait_for_geist

try:
    from playwright.sync_api import Error as PlaywrightError
    from playwright.sync_api import expect, sync_playwright
except ImportError:
    sync_playwright = None

ROOT = pathlib.Path(__file__).parents[1]
BOX = (ROOT / "patterns" / "communication" / "message-box" / "sketch.html").as_uri()
MB = 1024 * 1024


class MessageBoxBrowserTest(unittest.TestCase):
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
        page.clock.install()
        self.errors = []
        page.on("pageerror", lambda error: self.errors.append(str(error)))
        page.goto(f"{BOX}#{state}")
        wait_for_geist(page)
        return page

    def check(self, page, send_box=None):
        facts = page.evaluate("""() => ({
            sideways: document.documentElement.scrollWidth > innerWidth,
            cls: window.um_cls,
        })""")
        self.assertFalse(facts["sideways"])
        self.assertLess(facts["cls"], 0.1)
        if send_box:
            now = self.send(page).bounding_box()
            for key in ("x", "y"):
                self.assertLessEqual(abs(now[key] - send_box[key]), 1, key)
        self.assertEqual(self.errors, [])

    def send(self, page):
        return page.locator("section:not([hidden]) .send-button")

    def pick(self, page, files):
        page.locator("section:not([hidden]) .file-input").set_input_files(files=files)

    def test_a_file_shows_its_upload_and_send_waits_for_it(self):
        for label, options in screens(self.playwright.devices):
            with self.subTest(screen=label):
                page = self.open(options, "typed")
                attach = page.get_by_role("button", name="Attach", exact=True)
                expect(attach).to_have_text("")
                attach.click()
                expect(page.get_by_role("menuitem", name="Files")).to_be_focused()
                menu_box = page.get_by_role("menu", name="Attach").bounding_box()
                page.keyboard.press("ArrowDown")
                expect(page.get_by_role("menuitem", name="Images")).to_be_focused()
                self.assertEqual(page.get_by_role("menu", name="Attach").bounding_box(), menu_box)
                self.check(page)
                page.keyboard.press("Escape")
                expect(page.get_by_role("menu")).to_have_count(0)
                expect(page.get_by_role("button", name="Attach", exact=True)).to_be_focused()
                self.check(page)

                self.pick(page, [{"name": "invoice.pdf", "mimeType": "application/pdf", "buffer": b"0" * 10}])
                page.wait_for_url("**#uploading")
                bar = page.get_by_role("progressbar", name="Upload of invoice.pdf")
                expect(bar).to_have_attribute("aria-valuenow", "0")
                send = self.send(page)
                expect(send).to_be_disabled()
                expect(page.locator("section:not([hidden]) .upload-note")).to_have_text("Waiting for 1 upload")
                expect(send).to_have_accessible_description("Waiting for 1 upload")
                expect(page.get_by_role("button", name="Cancel the upload of invoice.pdf")).to_be_visible()
                page.get_by_role("textbox", name="Reply").press("Control+Enter")
                expect(page).to_have_url(f"{BOX}#uploading")
                send_box = send.bounding_box()
                self.check(page)

                page.clock.run_for(700)
                expect(bar).to_have_attribute("aria-valuenow", "20")
                expect(page.locator("section:not([hidden]) .attachment-percent")).to_have_text("20%")
                self.check(page, send_box)
                page.get_by_role("button", name="Attach", exact=True).focus()
                page.clock.run_for(2800)
                page.wait_for_url("**#file-attached")
                expect(page.get_by_role("button", name="Attach", exact=True)).to_be_focused()
                expect(page.get_by_role("progressbar")).to_have_count(0)
                expect(self.send(page)).to_be_enabled()
                expect(page.get_by_role("button", name="Remove invoice.pdf")).to_be_visible()
                self.check(page, send_box)

                self.send(page).click()
                page.wait_for_url("**#sending")
                page.clock.run_for(1500)
                page.wait_for_url("**#sent")
                self.check(page)

    def test_retry_uploads_only_its_own_file(self):
        for label, options in screens(self.playwright.devices):
            with self.subTest(screen=label):
                page = self.open(options, "upload-failed")
                failed = page.locator("section:not([hidden]) .attachment-failed")
                expect(failed).to_have_count(1)
                expect(failed).to_contain_text("delivery-schedule.xlsx")
                expect(failed.locator(".sketch-error")).to_have_text("Error: Connection lost.")
                expect(self.send(page)).to_have_accessible_description("Failed files are not sent")
                self.assertLessEqual(failed.bounding_box()["height"], 64)
                self.check(page)

                page.get_by_role("button", name="Retry delivery-schedule.xlsx").click()
                page.wait_for_url("**#uploading")
                expect(page.get_by_role("button", name="Cancel the upload of delivery-schedule.xlsx")).to_be_focused()
                expect(page.get_by_role("progressbar")).to_have_count(1)
                expect(page.get_by_role("button", name="Remove room-layout.png")).to_be_visible()
                expect(page.get_by_role("button", name="Remove project-notes.pdf")).to_be_visible()
                expect(self.send(page)).to_be_disabled()
                send_box = self.send(page).bounding_box()
                self.check(page)

                page.clock.run_for(3500)
                page.wait_for_url("**#mixed-attached")
                expect(page.get_by_role("button", name="Remove delivery-schedule.xlsx")).to_be_focused()
                expect(self.send(page)).to_be_enabled()
                self.check(page, send_box)

    def test_a_refused_file_gives_its_reason_and_has_no_retry(self):
        with tempfile.TemporaryDirectory() as folder:
            folder = pathlib.Path(folder)
            drawing = folder / "floor-plan.dwg"
            drawing.write_bytes(b"0" * 10)
            oversized = folder / "site-walkthrough.mov"
            with oversized.open("wb") as file:
                file.truncate(25 * MB + 1)
            for label, options in screens(self.playwright.devices):
                with self.subTest(screen=label):
                    page = self.open(options, "typed")
                    self.pick(page, [drawing, oversized])
                    page.wait_for_url("**#file-refused")
                    errors = page.locator("section:not([hidden]) .attachment-failed .sketch-error")
                    expect(errors).to_have_text(["Error: DWG files are not accepted.", "Error: Larger than 25 MB."])
                    expect(page.get_by_role("button", name="Retry", exact=False)).to_have_count(0)
                    expect(self.send(page)).to_be_enabled()
                    self.check(page)

                    page.get_by_role("button", name="Remove floor-plan.dwg").click()
                    expect(page.get_by_role("textbox", name="Reply")).to_be_focused()
                    expect(errors).to_have_text(["Error: Larger than 25 MB."])
                    self.check(page)

    def test_each_upload_state_opens_by_its_address(self):
        for state, bars, rows in (("uploading", ["70", "40"], 0), ("upload-failed", [], 1), ("file-refused", [], 2)):
            with self.subTest(state=state):
                page = self.open({"viewport": {"width": 390, "height": 844}}, state)
                values = page.get_by_role("progressbar").evaluate_all("bars => bars.map(bar => bar.getAttribute('aria-valuenow'))")
                self.assertEqual(values, bars)
                expect(page.locator("section:not([hidden]) .attachment-failed")).to_have_count(rows)
                tiles = page.locator("section:not([hidden]) .attachment:not(.attachment-failed)").evaluate_all(
                    "tiles => tiles.map(tile => [tile.offsetWidth, tile.offsetHeight])")
                for width, height in tiles:
                    self.assertIn(width, (56, 88))
                    self.assertEqual(height, 56)
                self.check(page)

    def test_the_note_keeps_the_kit_row_gap_before_send(self):
        for width, height in ((360, 800), (1280, 800)):
            for state in ("uploading", "file-refused"):
                with self.subTest(width=width, state=state):
                    page = self.open({"viewport": {"width": width, "height": height}}, state)
                    note = page.locator("section:not([hidden]) .upload-note").bounding_box()
                    send = self.send(page).bounding_box()
                    self.assertAlmostEqual(note["y"] + note["height"] / 2, send["y"] + send["height"] / 2, delta=1)
                    self.assertAlmostEqual(send["x"] - (note["x"] + note["width"]), 8, delta=0.5)
                    self.check(page)


if __name__ == "__main__":
    unittest.main()
