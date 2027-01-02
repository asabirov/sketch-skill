"""Browser checks of the fix round for PR 318 on the action-row sketch, in the headless Chromium of Playwright.

They cover the inlined page with its dashboard dialog and popover open from the address, the values of each Send step after each Back path,
the receipt list and the attachment field of the Details step, the review loader, and the touch target of the statement rows.

Install: pip install -r requirements-dev.txt && python3 -m playwright install chromium
Without Playwright or its browser, these tests skip. With REQUIRE_BROWSER_TESTS=1, they fail instead.
"""
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest

try:
    from playwright.sync_api import Error as PlaywrightError
    from playwright.sync_api import expect, sync_playwright
except ImportError:
    sync_playwright = None

from browser_fonts import GEIST_FONT_FACE, wait_for_geist

ROOT = pathlib.Path(__file__).parents[1]
SKETCH_FILE = pathlib.Path(os.environ.get("ACTION_ROW_SKETCH", ROOT / "patterns" / "navigation" / "action-row" / "sketch.html"))
SKETCH = SKETCH_FILE.as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class ActionRowFixBrowserTest(unittest.TestCase):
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
        cls.folder = tempfile.TemporaryDirectory()
        cls.inlined = pathlib.Path(cls.folder.name, "action-row.html")
        cls.inlined.write_text(subprocess.run([sys.executable, str(ROOT / "assets" / "sketch_inline.py"), str(SKETCH_FILE)], check=True, capture_output=True, text=True).stdout)

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.playwright.stop()
        cls.folder.cleanup()

    def open(self, state, width=1280, height=800, inlined=False, scheme="light"):
        context = self.browser.new_context(viewport={"width": width, "height": height}, reduced_motion="reduce", timezone_id="UTC", color_scheme=scheme)
        self.addCleanup(context.close)
        if not inlined:
            context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(f"{self.inlined.as_uri() if inlined else SKETCH}#{state}")
        if not inlined:
            wait_for_geist(page)
        return page, page.locator(f'section[data-state="{state}"]'), errors

    def settle_the_other_states(self, page):
        others = "document.querySelectorAll('[data-state]').forEach(section => { if (section.dataset.state !== location.hash.slice(1)) section.hidden = %s; })"
        page.evaluate(others % "false")
        page.wait_for_timeout(300)
        page.evaluate(others % "true")
        page.wait_for_timeout(500)

    def test_the_inlined_dashboard_dialog_and_popover_stay_open_when_the_kit_draws_again(self):
        for width, height in ((844, 390), (1280, 800)):
            for scheme in ("light", "dark"):
                with self.subTest(size=f"{width}x{height}", scheme=scheme):
                    page, _, _ = self.open("customize-add", width, height, inlined=True, scheme=scheme)
                    expect(page.get_by_role("dialog", name="Add cards")).to_be_visible()
                    self.settle_the_other_states(page)
                    expect(page.get_by_role("dialog", name="Add cards")).to_be_visible()
                    page, _, _ = self.open("customize-settings", width, height, inlined=True, scheme=scheme)
                    expect(page.get_by_role("dialog", name="Key number settings")).to_be_visible()
                    self.settle_the_other_states(page)
                    expect(page.get_by_role("dialog", name="Key number settings")).to_be_visible()

    def test_the_dialog_stays_closed_after_a_person_closes_it(self):
        page, _, _ = self.open("customize-add", 1280, 800, inlined=True)
        expect(page.get_by_role("dialog", name="Add cards")).to_be_visible()
        page.keyboard.press("Escape")
        expect(page.get_by_role("dialog", name="Add cards")).to_be_hidden()
        self.settle_the_other_states(page)
        expect(page.get_by_role("dialog", name="Add cards")).to_be_hidden()


    def start_send(self, state):
        phone = state == "phone-actions"
        page, section, errors = self.open(state, 390 if phone else 1280, 844 if phone else 800)
        section.get_by_role("button", name="Send", exact=True).click()
        root = page.locator('section[data-state="phone-send"]') if phone else page.locator("section[data-state]").filter(visible=True)
        if phone:
            expect(root.get_by_role("button", name="Back", exact=True)).to_be_focused()
        return page, root, errors

    def back_in_header(self, root):
        root.locator("[data-back], [data-page-back]").first.click()

    def fill_the_steps(self, page, root):
        root.get_by_role("combobox", name="Recipient").fill("nor")
        root.get_by_role("option", name="Nordic Paper").click()
        root.get_by_label("Nordic Paper gets").fill("910.00")
        root.locator('[data-field="Send from"]').click()
        root.get_by_role("option", name="Savings").click()
        root.locator('[data-field="Send on"]').click()
        root.get_by_role("button", name="3 December", exact=True).click()
        page.keyboard.press("Escape")
        root.get_by_role("button", name="Next", exact=True).click()
        root.get_by_role("button", name="Supplier").click()
        root.get_by_role("option", name="Landlord").click()
        root.get_by_label("Description of the goods or services").fill("Rent for January")
        root.get_by_label("Add more information about this payment").check()
        root.get_by_role("button", name="Next", exact=True).click()
        expect(root.get_by_role("heading", level=1)).to_have_text("Details")
        root.get_by_label("Memo (optional)").fill("Memo for the landlord")
        root.get_by_text("Bill details", exact=False).first.click()
        root.get_by_label("Invoice number").fill("INV-7")
        root.get_by_label("Due date").fill("9 January")
        root.get_by_label("Internal note (optional)").fill("Paid by Rosa")
        root.get_by_label("Include attachments").check()
        root.get_by_role("button", name="Choose who gets the receipt").click()
        root.get_by_label("billing at Northwind Supply").check()
        page.keyboard.press("Escape")
        root.locator('input[type="file"]').set_input_files({"name": "lease.pdf", "mimeType": "application/pdf", "buffer": b"x" * 2048})
        expect(root.get_by_role("button", name="Replace")).to_be_visible(timeout=8000)

    def check_the_details(self, root):
        expect(root.get_by_label("Memo (optional)")).to_have_value("Memo for the landlord")
        expect(root.get_by_label("Invoice number")).to_have_value("INV-7")
        expect(root.get_by_label("Due date")).to_have_value("9 January")
        expect(root.get_by_label("Internal note (optional)")).to_have_value("Paid by Rosa")
        expect(root.get_by_label("Include attachments")).to_be_checked()
        expect(root.get_by_role("button", name="Remove accounts at Northwind Supply")).to_be_visible()
        expect(root.get_by_role("button", name="Remove billing at Northwind Supply")).to_be_visible()
        expect(root.get_by_text("lease.pdf").first).to_be_visible()

    def test_each_step_keeps_each_value_after_the_header_back_and_after_the_step_back(self):
        for state in ("actions", "phone-actions"):
            for way in ("header", "step"):
                with self.subTest(state=state, way=way):
                    page, root, errors = self.start_send(state)
                    self.fill_the_steps(page, root)
                    go_back = (lambda: self.back_in_header(root)) if way == "header" else (lambda: root.locator("[data-step-back]").click())
                    go_back()
                    expect(root.get_by_role("heading", level=1)).to_have_text("Purpose")
                    expect(root.get_by_label("Description of the goods or services")).to_have_value("Rent for January")
                    expect(root.get_by_label("Add more information about this payment")).to_be_checked()
                    expect(root.get_by_role("button", name="Landlord")).to_be_visible()
                    root.get_by_role("button", name="Next", exact=True).click()
                    self.check_the_details(root)
                    go_back()
                    go_back()
                    expect(root.get_by_role("heading", level=1)).to_have_text("Amount")
                    expect(root.get_by_label("Nordic Paper gets")).to_have_value("910.00")
                    expect(root.locator('[data-field="Send from"]')).to_contain_text("Savings")
                    expect(root.locator('[data-field="Send on"]')).to_contain_text("3 December 2026")
                    root.get_by_role("button", name="Next", exact=True).click()
                    root.get_by_role("button", name="Next", exact=True).click()
                    self.check_the_details(root)
                    root.get_by_role("button", name="Next", exact=True).click()
                    for fact in ("Memo for the landlord", "accounts at Northwind Supply, billing at Northwind Supply", "lease.pdf", "Landlord", "Savings", "3 December 2026"):
                        expect(root.get_by_text(fact).first).to_be_visible()
                    self.assertEqual(errors, [])

    def test_the_review_shows_a_removed_value_as_removed(self):
        for state in ("actions", "phone-actions"):
            with self.subTest(state=state):
                page, root, errors = self.start_send(state)
                self.fill_the_steps(page, root)
                root.get_by_label("Memo (optional)").fill("")
                root.get_by_role("button", name="Remove accounts at Northwind Supply").click()
                root.get_by_role("button", name="Remove billing at Northwind Supply").click()
                expect(root.get_by_text("No one")).to_be_visible()
                root.get_by_role("button", name="Remove lease.pdf").click()
                self.back_in_header(root)
                root.get_by_role("button", name="Next", exact=True).click()
                expect(root.get_by_label("Memo (optional)")).to_have_value("")
                expect(root.get_by_text("No one")).to_be_visible()
                root.get_by_role("button", name="Next", exact=True).click()
                expect(root.get_by_role("heading", level=1)).to_have_text("Review")
                facts = root.locator(".sp_facts")
                expect(facts.filter(has_text="Memo for the recipient")).to_contain_text("None")
                expect(facts.filter(has_text="Receipt to")).to_contain_text("No one")
                expect(facts.filter(has_text="Attachment")).to_contain_text("None")
                self.assertEqual(errors, [])


    def open_details(self, state):
        page, root, errors = self.start_send(state)
        root.get_by_role("combobox", name="Recipient").fill("nor")
        root.get_by_role("option", name="Nordic Paper").click()
        for _ in range(2):
            root.get_by_role("button", name="Next", exact=True).click()
        expect(root.get_by_role("heading", level=1)).to_have_text("Details")
        return page, root, errors

    def test_choose_who_gets_the_receipt_opens_a_list_of_addresses_and_shows_no_toast(self):
        for state in ("actions", "phone-actions"):
            with self.subTest(state=state):
                page, root, errors = self.open_details(state)
                opener = root.get_by_role("button", name="Choose who gets the receipt")
                opener.click()
                list_ = page.get_by_role("dialog", name="Who gets the receipt")
                expect(list_).to_be_visible()
                expect(list_.get_by_role("checkbox")).to_have_count(3)
                expect(list_.get_by_label("accounts at Northwind Supply")).to_be_checked()
                list_.get_by_label("finance at [Company]").check()
                expect(list_).to_be_visible()
                expect(root.get_by_role("button", name="Remove finance at [Company]")).to_be_visible()
                list_.get_by_label("accounts at Northwind Supply").uncheck()
                expect(root.get_by_role("button", name="Remove accounts at Northwind Supply")).to_have_count(0)
                page.keyboard.press("Escape")
                expect(list_).to_be_hidden()
                expect(opener).to_be_focused()
                root.get_by_role("button", name="Remove finance at [Company]").click()
                expect(root.get_by_text("No one")).to_be_visible()
                expect(page.locator(".sketch-toast:visible")).to_have_count(0)
                self.assertEqual(errors, [])

    def test_the_attachment_control_takes_a_file_by_choice_and_by_drop_and_shows_no_toast(self):
        for state in ("actions", "phone-actions"):
            with self.subTest(state=state):
                page, root, errors = self.open_details(state)
                attach = root.locator("[data-attach]")
                zone = attach.locator("[data-zone]")
                expect(attach.get_by_text("Attachments (optional)")).to_be_visible()
                zone.click()
                expect(page.locator(".sketch-toast:visible")).to_have_count(0)
                field = attach.locator('input[type="file"]')
                field.set_input_files({"name": "setup.exe", "mimeType": "application/octet-stream", "buffer": b"x"})
                expect(attach.get_by_text("Error: setup.exe is not a PDF or a picture.")).to_be_visible()
                data = page.evaluate_handle("() => { const data = new DataTransfer(); data.items.add(new File(['x'], 'dropped.pdf', {type: 'application/pdf'})); return data; }")
                zone.dispatch_event("dragover", {"dataTransfer": data})
                expect(zone).to_have_attribute("data-dragging", "")
                zone.dispatch_event("drop", {"dataTransfer": data})
                expect(attach.get_by_role("progressbar", name="dropped.pdf")).to_be_visible()
                expect(attach.get_by_role("button", name="Replace")).to_be_visible(timeout=8000)
                attach.get_by_role("button", name="Remove dropped.pdf").click()
                expect(attach.get_by_role("button", name="Choose a file", exact=True)).to_be_visible()
                expect(attach.get_by_text("dropped.pdf removed.")).to_have_count(1)
                self.assertEqual(errors, [])

    def test_the_review_shows_its_loader_while_the_facts_are_hidden_and_the_facts_replace_it(self):
        context = self.browser.new_context(viewport={"width": 1280, "height": 800}, timezone_id="UTC", reduced_motion="reduce")
        self.addCleanup(context.close)
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        page.clock.install()
        page.goto(f"{SKETCH}#actions")
        root = page.locator('section[data-state="actions"]')
        root.get_by_role("button", name="Send", exact=True).click()
        root.get_by_role("combobox", name="Recipient").fill("nor")
        root.get_by_role("option", name="Nordic Paper").click()
        for _ in range(3):
            root.get_by_role("button", name="Next", exact=True).click()
        expect(root.get_by_role("heading", level=1)).to_have_text("Review")
        loader = root.get_by_role("status", name="The review loads")
        facts = root.locator("[data-loaded]")
        expect(loader).to_be_visible()
        expect(facts).to_be_hidden()
        page.clock.run_for(700)
        expect(loader).to_be_hidden()
        expect(facts).to_be_visible()

    def test_each_statement_row_checkbox_has_a_target_of_44_px_at_390(self):
        page, section, _ = self.open("phone-statements", 390, 844)
        boxes = section.locator("[data-row], [data-all]")
        self.assertGreaterEqual(boxes.count(), 9)
        for at in range(boxes.count()):
            box = boxes.nth(at)
            if not box.is_visible():
                continue
            target = box.locator("xpath=ancestor::label[1]").bounding_box()
            self.assertGreaterEqual(target["width"], 44, at)
            self.assertGreaterEqual(target["height"], 44, at)
        first = section.locator("[data-row]").first
        target = first.locator("xpath=ancestor::label[1]").bounding_box()
        page.mouse.click(target["x"] + 2, target["y"] + 2)
        expect(first).to_be_checked()
        expect(section.locator("[data-count]").first).to_have_text("1 selected")


    def test_the_toast_of_an_applied_selection_goes_when_the_settings_of_a_card_open(self):
        page, section, errors = self.open("actions", 1280, 800)
        section.get_by_role("button", name="Customize the page").click()
        root = page.locator("section[data-state]").filter(visible=True)
        root.get_by_role("button", name="Add Card", exact=True).first.click()
        dialog = page.get_by_role("dialog", name="Add cards")
        dialog.get_by_role("button", name="Remove Count").click()
        dialog.get_by_role("button", name="Apply").click()
        expect(page.get_by_text("Card selection applied.")).to_be_visible()
        root.get_by_role("button", name="Settings for Actions").click()
        popover = page.get_by_role("dialog", name="Actions settings")
        expect(popover).to_be_visible()
        toast = root.locator(".cg_toast:not(.cg_sr)")
        if toast.is_visible():
            tip = toast.bounding_box()
            for name in ("Apply", "Cancel"):
                button = popover.get_by_role("button", name=name).bounding_box()
                self.assertFalse(min(tip["x"] + tip["width"], button["x"] + button["width"]) > max(tip["x"], button["x"]) and min(tip["y"] + tip["height"], button["y"] + button["height"]) > max(tip["y"], button["y"]), f"the toast covers {name}")
        self.assertEqual(errors, [])


    def open_upload(self):
        page, section, errors = self.open("actions", 1280, 800)
        section.get_by_role("button", name="Upload bill", exact=True).click()
        return page, page.locator("section[data-state]").filter(visible=True), errors

    def test_send_the_bill_during_an_upload_keeps_the_focus_on_its_button(self):
        page, root, errors = self.open_upload()
        root.locator('input[type="file"]').set_input_files({"name": "bill.pdf", "mimeType": "application/pdf", "buffer": b"x" * 2048})
        expect(root.get_by_role("progressbar", name="bill.pdf")).to_be_visible()
        root.get_by_role("button", name="Send the bill").click()
        expect(root.get_by_text("Error: Wait until 1 file finishes uploading.")).to_be_visible()
        expect(root.get_by_role("button", name="Send the bill")).to_be_focused()
        self.assertEqual(errors, [])

    def test_a_removed_bill_shows_its_message_once(self):
        page, root, errors = self.open_upload()
        root.locator('input[type="file"]').set_input_files({"name": "bill.pdf", "mimeType": "application/pdf", "buffer": b"x" * 2048})
        root.get_by_role("button", name="Cancel upload of bill.pdf").click()
        expect(root.get_by_text("bill.pdf removed.")).to_have_count(1)
        self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
