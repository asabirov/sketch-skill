"""Browser checks of the phone states of the action-row sketch, in the headless Chromium of Playwright.

The row of actions sits under the balance. More opens the sheet of the action menu, and a tap on an action opens the page of its library record.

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
SKETCH = (ROOT / "patterns" / "navigation" / "action-row" / "sketch.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


PHONE_STATES = ("phone-actions", "phone-more-open", "phone-send", "phone-send-amount", "phone-add-money", "phone-request", "phone-request-amount", "phone-transfer", "phone-upload-bill", "phone-statements", "phone-spend-limits", "phone-account-details")
ALL_JOBS = ["Send", "Add money", "Request", "Transfer", "Upload bill", "Statements", "Spend limits", "Account details"]


class ActionRowPhoneBrowserTest(unittest.TestCase):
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

    def open(self, state, width=390, height=844):
        context = self.browser.new_context(
            viewport={"width": width, "height": height}, reduced_motion="reduce", timezone_id="UTC"
        )
        self.addCleanup(context.close)
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        page.goto(f"{SKETCH}#{state}")
        wait_for_geist(page)
        section = page.locator(f'section[data-state="{state}"]')
        expect(section).to_be_visible()
        return page, section

    def test_the_row_has_4_slots_of_the_same_width_in_one_line(self):
        for width in (320, 390, 430):
            with self.subTest(width=width):
                page, section = self.open("phone-actions", width, 844)
                boxes = [slot.bounding_box() for slot in section.locator(".qa_action").all()]
                self.assertEqual(len(boxes), 4)
                self.assertEqual(len({round(box["y"]) for box in boxes}), 1)
                self.assertEqual(len({round(box["width"]) for box in boxes}), 1)
                for box in boxes:
                    self.assertGreaterEqual(box["width"], 44)
                    self.assertGreaterEqual(box["height"], 44)
                self.assertLessEqual(max(box["x"] + box["width"] for box in boxes), width)

    def test_the_row_sits_under_the_balance(self):
        page, section = self.open("phone-actions")
        balance = section.locator(".qa_balance").bounding_box()
        row = section.locator(".qa_actions").bounding_box()
        self.assertLess(balance["y"] + balance["height"], row["y"])
        self.assertLess(row["y"] - (balance["y"] + balance["height"]), 40)

    def test_the_screen_does_not_scroll_sideways(self):
        for state in PHONE_STATES:
            for width in (320, 390, 430, 780):
                with self.subTest(state=state, width=width):
                    page, _ = self.open(state, width, 640)
                    self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), width)

    def test_each_phone_state_fills_its_frame(self):
        for state in ("phone-actions", "phone-more-open", "phone-send", "phone-statements"):
            for width, height in ((320, 568), (390, 844), (430, 932), (780, 844), (775, 1677)):
                with self.subTest(state=state, width=width, height=height):
                    _, section = self.open(state, width, height)
                    box = section.locator(".qa_phone").bounding_box()
                    self.assertEqual((box["x"], box["y"]), (0, 0))
                    self.assertAlmostEqual(box["width"], width, delta=1)
                    self.assertAlmostEqual(box["height"], height, delta=1)

    def test_each_phone_state_fills_a_frame_that_zooms_the_page(self):
        for state in ("phone-actions", "phone-more-open", "phone-send"):
            for zoom in (0.5, 2):
                with self.subTest(state=state, zoom=zoom):
                    page, section = self.open(state, 390, 844)
                    page.evaluate("zoom => { document.documentElement.style.zoom = zoom; }", zoom)
                    box = section.locator(".qa_phone").bounding_box()
                    self.assertEqual((box["x"], box["y"]), (0, 0))
                    self.assertAlmostEqual(box["width"], 390, delta=1)
                    self.assertAlmostEqual(box["height"], 844, delta=1)

    def test_the_phone_and_the_wide_row_use_the_same_names_in_the_same_order(self):
        _, phone = self.open("phone-actions")
        slots = [slot.inner_text().strip() for slot in phone.locator(".qa_action").all()]
        _, wide = self.open("actions", 1280, 800)
        names = [button.inner_text().strip() for button in wide.locator(".qa_row > [data-action]:visible").all()]
        self.assertEqual(slots[:3], names[:3])
        _, sheet = self.open("phone-more-open")
        rows = [row.inner_text().strip() for row in sheet.locator(".am_row").all()]
        self.assertEqual(slots[:3] + rows, ALL_JOBS)
        self.assertEqual(names, ALL_JOBS[:len(names)])

    def test_more_opens_the_sheet_of_the_action_menu_and_escape_closes_it(self):
        page, section = self.open("phone-actions")
        section.get_by_role("button", name="More").click()
        sheet = page.locator('section[data-state="phone-more-open"]')
        expect(sheet).to_be_visible()
        dialog = sheet.get_by_role("dialog", name="More")
        expect(dialog).to_be_visible()
        expect(dialog.get_by_role("button", name="Transfer")).to_be_focused()
        self.assertTrue(sheet.locator(".qa_body").evaluate("node => node.inert"))
        page.keyboard.press("Escape")
        expect(section).to_be_visible()
        expect(section.get_by_role("button", name="More")).to_be_focused()

    def test_the_sheet_holds_the_other_jobs_with_rows_of_44_px(self):
        _, sheet = self.open("phone-more-open")
        rows = sheet.locator(".am_row").all()
        self.assertEqual([row.inner_text().strip() for row in rows], ALL_JOBS[3:])
        for row in rows:
            self.assertGreaterEqual(row.bounding_box()["height"], 44)

    def test_the_sheet_is_as_wide_as_a_phone_on_a_wide_screen(self):
        for width in (390, 780, 1280):
            with self.subTest(width=width):
                _, sheet = self.open("phone-more-open", width, 800)
                box = sheet.locator(".am_sheet").bounding_box()
                self.assertLessEqual(box["width"], 430)
                self.assertAlmostEqual(box["x"] + box["width"] / 2, width / 2, delta=1)

    def test_the_controls_of_the_home_screen_and_the_sheet_have_a_target_of_44_px(self):
        for state in ("phone-actions", "phone-more-open"):
            with self.subTest(state=state):
                page, _ = self.open(state, 320, 640)
                small = page.evaluate("""() => [...document.querySelectorAll('[data-state]:not([hidden]) :is(button, input, select)')]
                    .filter(node => node.checkVisibility() && !node.closest('[inert]'))
                    .map(node => [node.textContent.trim() || node.getAttribute('aria-label'), node.getBoundingClientRect()])
                    .filter(([, box]) => box.width < 43.5 || box.height < 43.5)
                    .map(([name]) => name)""")
                self.assertEqual(small, [])

    def test_browser_back_gives_the_focus_to_the_control_that_opened_the_page(self):
        page, section = self.open("phone-actions")
        section.get_by_role("button", name="Request").click()
        started = page.locator('section[data-state="phone-request"]')
        expect(started.get_by_role("button", name="Back")).to_be_focused()
        page.go_back()
        expect(section.get_by_role("button", name="Request")).to_be_focused()

    def test_browser_back_goes_through_the_sheet_to_more(self):
        page, section = self.open("phone-actions")
        section.get_by_role("button", name="More").click()
        sheet = page.locator('section[data-state="phone-more-open"]')
        sheet.get_by_role("button", name="Statements").click()
        started = page.locator('section[data-state="phone-statements"]')
        expect(started.get_by_role("button", name="Back")).to_be_focused()
        page.go_back()
        expect(sheet.get_by_role("dialog", name="More")).to_be_visible()
        expect(sheet.get_by_role("button", name="Statements")).to_be_focused()
        page.go_back()
        expect(section.get_by_role("button", name="More")).to_be_focused()

    def test_the_back_button_gives_the_focus_to_the_control_that_opened_the_page(self):
        page, section = self.open("phone-actions")
        section.get_by_role("button", name="Add money").click()
        started = page.locator('section[data-state="phone-add-money"]')
        started.get_by_role("button", name="Back").click()
        expect(section.get_by_role("button", name="Add money")).to_be_focused()
        section.get_by_role("button", name="More").click()
        page.locator('section[data-state="phone-more-open"]').get_by_role("button", name="Spend limits").click()
        page.locator('section[data-state="phone-spend-limits"]').get_by_role("button", name="Back").click()
        expect(section.get_by_role("button", name="More")).to_be_focused()

    def test_a_tap_beside_the_sheet_closes_it_and_gives_the_focus_to_more(self):
        page, section = self.open("phone-actions")
        section.get_by_role("button", name="More").click()
        sheet = page.locator('section[data-state="phone-more-open"]')
        expect(sheet.get_by_role("dialog", name="More")).to_be_visible()
        page.mouse.click(20, 20)
        expect(section).to_be_visible()
        expect(section.get_by_role("button", name="More")).to_be_focused()
        page.go_back()
        expect(sheet.get_by_role("dialog", name="More")).to_be_visible()

    def test_send_opens_the_page_of_the_record_picker_and_the_amount_step(self):
        page, section = self.open("phone-actions")
        section.get_by_role("button", name="Send", exact=True).click()
        started = page.locator('section[data-state="phone-send"]')
        expect(started.get_by_role("heading", name="Who do you want to pay?")).to_be_visible()
        expect(started.get_by_role("button", name="Upload a bill")).to_be_visible()
        started.get_by_role("combobox", name="Recipient").click()
        expect(started.get_by_role("option")).to_have_count(6)
        started.get_by_role("combobox", name="Recipient").fill("lena")
        expect(started.get_by_role("option")).to_have_count(3)
        started.get_by_role("option", name="Lena Ortiz").click()
        expect(started.get_by_role("heading", name="Amount", exact=True)).to_be_visible()
        expect(started.get_by_label("Lena Ortiz gets")).to_be_focused()
        expect(started.get_by_text("Lena Ortiz gets")).to_be_visible()
        started.locator("[data-back]").click()
        expect(started.get_by_role("heading", name="Who do you want to pay?")).to_be_visible()
        started.locator("[data-back]").click()
        expect(section.get_by_role("button", name="Send", exact=True)).to_be_focused()

    def test_request_asks_who_pays_and_ends_with_a_button_that_names_its_result(self):
        page, section = self.open("phone-actions")
        section.get_by_role("button", name="Request").click()
        started = page.locator('section[data-state="phone-request"]')
        expect(started.get_by_role("heading", name="Who do you want to request money from?")).to_be_visible()
        expect(started.get_by_role("button", name="Upload a bill")).to_be_hidden()
        started.get_by_role("combobox", name="Recipient").click()
        started.get_by_role("option", name="Harbor Print").click()
        expect(started.get_by_role("button", name="Request", exact=True)).to_be_visible()
        expect(started.get_by_role("button", name="Next", exact=True)).to_have_count(0)

    def test_add_money_shows_the_ways_to_bring_money_in_and_copies_a_number(self):
        page, section = self.open("phone-actions")
        section.get_by_role("button", name="Add money").click()
        started = page.locator('section[data-state="phone-add-money"]')
        expect(started.get_by_role("heading", name="Add funds to your accounts")).to_be_visible()
        expect(started.get_by_role("link", name="Bank transfer")).to_be_visible()
        started.get_by_role("button", name="Copy the routing number").click()
        expect(started.get_by_text("Copied", exact=True)).to_be_visible()

    def test_transfer_shows_the_errors_of_the_form_and_goes_on_when_it_is_full(self):
        page, _ = self.open("phone-transfer")
        started = page.locator('section[data-state="phone-transfer"]')
        started.get_by_role("button", name="Next").click()
        expect(started.get_by_text("Enter an amount in dollars, such as 250.00.")).to_be_visible()
        expect(started.get_by_text("Choose an account.")).to_have_count(2)
        expect(started.get_by_label("Amount")).to_be_focused()
        started.get_by_label("Amount").fill("250.00")
        started.get_by_label("Transfer from").select_option("Main account")
        started.get_by_label("Transfer to").select_option("Savings")
        started.get_by_role("button", name="Next").click()
        expect(page.locator(".sketch-toast:not([hidden])")).to_contain_text("The next step opens")

    def test_upload_bill_needs_a_file_before_it_sends(self):
        page, _ = self.open("phone-upload-bill")
        started = page.locator('section[data-state="phone-upload-bill"]')
        started.get_by_role("button", name="Send the bill").click()
        expect(started.get_by_text("Error: Add the bill.")).to_be_visible()
        with page.expect_file_chooser() as chooser:
            started.get_by_role("button", name="Choose the bill", exact=True).click()
        chooser.value.set_files({"name": "bill.pdf", "mimeType": "application/pdf", "buffer": b"%PDF-1.4 bill"})
        expect(started.get_by_text("bill.pdf").first).to_be_visible()
        expect(started.get_by_text("Error: Add the bill.")).to_have_count(0)
        started.get_by_role("button", name="Send the bill").click()
        expect(started.get_by_text("Error: Wait until 1 file finishes uploading.")).to_be_visible()
        expect(started.get_by_role("button", name="Replace")).to_be_visible(timeout=8000)
        started.get_by_role("button", name="Send the bill").click()
        expect(started.get_by_role("heading", name="Bill sent")).to_be_visible()

    def test_statements_open_as_the_document_library_and_a_group_filters_the_kinds(self):
        page, _ = self.open("phone-statements")
        started = page.locator('section[data-state="phone-statements"]')
        expect(started.get_by_role("heading", name="Documents")).to_be_visible()
        expect(started.get_by_role("combobox", name="Kind of document")).to_have_value("statements")
        started.get_by_text("Tax", exact=True).click()
        expect(started.get_by_role("combobox", name="Kind of document")).to_have_value("tax")

    def test_spend_limits_change_in_the_dialog_of_the_edit_pattern(self):
        page, _ = self.open("phone-spend-limits")
        started = page.locator('section[data-state="phone-spend-limits"]')
        started.get_by_role("button", name="Edit the daily limit").click()
        dialog = started.get_by_role("dialog", name="Daily limit")
        expect(dialog).to_be_visible()
        dialog.get_by_label("Daily limit").fill("")
        dialog.get_by_role("button", name="Save").click()
        expect(dialog.get_by_text("Enter a daily limit.")).to_be_visible()
        dialog.get_by_label("Daily limit").fill("$500.00")
        dialog.get_by_role("button", name="Save").click()
        expect(dialog).to_be_hidden()
        expect(started.locator("[data-value]")).to_have_text("$500.00")
        expect(started.get_by_role("button", name="Edit the daily limit")).to_be_focused()

    def test_account_details_copy_a_number_and_show_the_full_number(self):
        page, _ = self.open("phone-account-details")
        started = page.locator('section[data-state="phone-account-details"]')
        started.get_by_role("button", name="Show the account number").click()
        expect(started.locator("[data-number]")).to_have_text("0001 2345 4821")
        started.get_by_role("button", name="Copy the routing number").click()
        expect(started.get_by_text("Copied", exact=True).first).to_be_visible()

    def test_a_desktop_action_opens_its_own_page_in_the_place_of_the_overview(self):
        for width in (640, 1280, 1920):
            with self.subTest(width=width):
                page, section = self.open("actions", width, 800)
                row = section.get_by_role("toolbar", name="Quick actions")
                section.get_by_role("button", name="Send", exact=True).click()
                expect(section.get_by_role("heading", level=1)).to_have_text("Who do you want to pay?")
                expect(section.get_by_role("combobox", name="Recipient")).to_be_focused()
                expect(row).to_be_hidden()
                self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth - innerWidth"), 0)
                section.get_by_role("button", name="Back", exact=True).click()
                expect(row).to_be_visible()
                expect(section.get_by_role("heading", level=1)).to_have_text("Good morning, Rosa")
                expect(section.get_by_role("button", name="Send", exact=True)).to_be_focused()

    def test_back_goes_one_step_at_a_time_on_the_page_of_an_action(self):
        page, section = self.open("actions", 1280, 800)
        section.get_by_role("button", name="Send", exact=True).click()
        section.get_by_role("combobox", name="Recipient").fill("nor")
        section.get_by_role("option", name="Nordic Paper").click()
        expect(section.get_by_role("heading", level=1)).to_have_text("Amount")
        section.locator("[data-page-back]").click()
        expect(section.get_by_role("heading", level=1)).to_have_text("Who do you want to pay?")
        section.locator("[data-page-back]").click()
        expect(section.get_by_role("button", name="Send", exact=True)).to_be_focused()

    def test_each_job_opens_the_page_of_its_record_on_a_wide_screen(self):
        cases = (("Add money", "Add funds to your accounts"), ("Request", "Who do you want to request money from?"), ("Transfer", "Transfer funds"), ("Upload bill", "Upload a bill"), ("Statements", "Documents"))
        for job, heading in cases:
            with self.subTest(job=job):
                page, section = self.open("actions", 1280, 800)
                section.get_by_role("button", name=job, exact=True).click()
                expect(section.get_by_role("heading", level=1)).to_have_text(heading)
                section.locator("[data-page-back]").click()
                expect(section.get_by_role("button", name=job, exact=True)).to_be_focused()

    def test_the_jobs_that_sit_in_more_open_from_the_menu(self):
        page, section = self.open("actions", 1280, 800)
        section.get_by_role("button", name="More").click()
        section.get_by_role("menuitem", name="Account details").click()
        expect(section.get_by_role("heading", level=1)).to_have_text("Account details")
        section.get_by_role("button", name="Back", exact=True).click()
        expect(section.get_by_role("button", name="More")).to_be_focused()

    def test_customize_opens_the_grid_in_edit_mode_and_done_returns(self):
        page, section = self.open("actions", 1280, 800)
        section.get_by_role("button", name="Customize the page").click()
        expect(section.get_by_role("heading", level=1)).to_have_text("Home")
        self.assertGreaterEqual(section.locator(".cg_card").count(), 3)
        section.get_by_role("button", name="Remove Key number").click()
        expect(section.get_by_role("heading", name="Key number")).to_have_count(0)
        section.get_by_role("button", name="Done").click()
        expect(section.get_by_role("heading", level=1)).to_have_text("Good morning, Rosa")
        expect(section.get_by_role("button", name="Customize the page")).to_be_focused()

    def test_the_row_fits_again_when_the_window_narrows_on_the_page_of_an_action(self):
        page, section = self.open("actions", 1280, 800)
        section.get_by_role("button", name="Upload bill", exact=True).click()
        page.set_viewport_size({"width": 480, "height": 800})
        section.get_by_role("button", name="Back", exact=True).click()
        expect(section.get_by_role("button", name="Upload bill", exact=True)).to_be_hidden()
        expect(section.get_by_role("button", name="More")).to_be_focused()

    def test_back_gives_the_focus_to_more_when_the_action_sits_in_more(self):
        page, section = self.open("narrow", 1280, 800)
        section.get_by_role("button", name="More").click()
        section.get_by_role("menuitem", name="Transfer").click()
        expect(section.get_by_role("heading", level=1)).to_have_text("Transfer funds")
        section.get_by_role("button", name="Back", exact=True).click()
        expect(section.get_by_role("button", name="More")).to_be_focused()

    def test_the_focus_goes_to_the_action_when_the_window_widens_and_more_goes_away(self):
        page, section = self.open("actions", 480, 800)
        section.get_by_role("button", name="More").click()
        section.get_by_role("menuitem", name="Upload bill").click()
        page.set_viewport_size({"width": 1440, "height": 800})
        section.get_by_role("button", name="Back", exact=True).click()
        expect(section.get_by_role("button", name="Upload bill", exact=True)).to_be_focused()

    def test_the_wide_more_menu_lists_the_actions_that_did_not_fit_in_the_same_order(self):
        page, section = self.open("actions", 1280, 800)
        hidden = [button.get_attribute("data-action") for button in section.locator(".qa_row > [data-action]").all() if not button.is_visible()]
        section.get_by_role("button", name="More").click()
        items = [item.inner_text().strip() for item in section.get_by_role("menuitem").all()]
        self.assertEqual(items, hidden)
        self.assertEqual(hidden, ALL_JOBS[-len(hidden):])

    def open_watched(self, state, width=1280, height=800):
        context = self.browser.new_context(viewport={"width": width, "height": height}, reduced_motion="reduce", timezone_id="UTC")
        self.addCleanup(context.close)
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(f"{SKETCH}#{state}")
        wait_for_geist(page)
        return page, page.locator(f'section[data-state="{state}"]'), errors

    def send_from(self, root):
        return root.locator('[data-field="Send from"]')

    def start_send(self, state):
        page, section, errors = self.open_watched(state, 1280 if state == "actions" else 390, 800 if state == "actions" else 844)
        section.get_by_role("button", name="Send", exact=True).click()
        root = page.locator("section[data-state]").filter(visible=True) if state == "actions" else page.locator('section[data-state="phone-send"]')
        if state == "phone-actions":
            expect(root.get_by_role("button", name="Back", exact=True)).to_be_focused()
        return page, section, root, errors

    def test_the_old_listeners_go_away_when_the_body_of_a_job_changes(self):
        for state in ("actions", "phone-actions"):
            with self.subTest(state=state):
                page, _, root, errors = self.start_send(state)
                root.get_by_role("combobox", name="Recipient").fill("lena")
                root.get_by_role("option", name="Lena Ortiz").click()
                expect(root.get_by_label("Lena Ortiz gets")).to_be_visible()
                self.assertEqual(errors, [])
                self.send_from(root).click()
                expect(root.get_by_role("listbox", name="Send from")).to_be_visible()
                page.keyboard.press("Escape")
                expect(root.get_by_role("listbox", name="Send from")).to_be_hidden()
                expect(self.send_from(root)).to_be_focused()
                self.assertEqual(errors, [])

    def test_a_recipient_of_each_job_opens_the_amount_step_and_throws_no_error(self):
        for job in ("Send", "Request"):
            with self.subTest(job=job):
                page, section, errors = self.open_watched("actions")
                section.get_by_role("button", name=job, exact=True).click()
                page.get_by_role("combobox", name="Recipient").click()
                page.get_by_role("option").first.click()
                expect(page.get_by_role("heading", level=1)).to_have_text("Amount")
                self.assertEqual(errors, [])

    def walk_the_send_steps(self, root):
        root.get_by_role("combobox", name="Recipient").fill("nor")
        root.get_by_role("option", name="Nordic Paper").click()
        root.get_by_label("Nordic Paper gets").fill("910.00")
        self.send_from(root).click()
        root.get_by_role("option", name="Savings").click()
        root.get_by_role("button", name="Next", exact=True).click()
        expect(root.get_by_role("heading", level=1)).to_have_text("Purpose")
        root.get_by_role("button", name="Supplier").click()
        root.get_by_role("option", name="Landlord").click()
        root.get_by_role("button", name="Next", exact=True).click()
        expect(root.get_by_role("heading", level=1)).to_have_text("Details")
        root.get_by_label("Memo (optional)").fill("Rent for January")
        expect(root.get_by_text("16/127 characters")).to_be_visible()
        root.get_by_role("button", name="Remove accounts at Northwind Supply").click()
        root.get_by_role("button", name="Next", exact=True).click()
        expect(root.get_by_role("heading", level=1)).to_have_text("Review")

    def test_the_send_steps_run_from_the_recipient_to_the_review_and_the_review_shows_each_choice(self):
        for state in ("actions", "phone-actions"):
            with self.subTest(state=state):
                page, _, root, errors = self.start_send(state)
                self.walk_the_send_steps(root)
                expect(root.get_by_role("status", name="The review loads")).to_be_hidden()
                for fact in ("Nordic Paper", "$910.00", "Savings", "Landlord", "Rent for January"):
                    expect(root.get_by_text(fact).first).to_be_visible()
                root.get_by_role("button", name="Send wire").click()
                expect(page.get_by_text("The wire to Nordic Paper is sent (sample)")).to_be_visible()
                self.assertEqual(errors, [])

    def test_back_and_the_list_of_steps_return_through_the_steps_and_keep_each_value(self):
        page, section, root, _ = self.start_send("actions")
        self.walk_the_send_steps(root)
        root.locator("[data-step-back]").click()
        expect(root.get_by_role("heading", level=1)).to_have_text("Details")
        expect(root.get_by_label("Memo (optional)")).to_have_value("Rent for January")
        root.get_by_role("button", name="Amount", exact=True).click()
        expect(root.get_by_role("heading", level=1)).to_have_text("Amount")
        expect(root.get_by_label("Nordic Paper gets")).to_have_value("910.00")
        expect(self.send_from(root)).to_contain_text("Savings")
        root.locator("[data-page-back]").click()
        expect(root.get_by_role("heading", level=1)).to_have_text("Who do you want to pay?")
        root.locator("[data-page-back]").click()
        expect(section.get_by_role("button", name="Send", exact=True)).to_be_focused()

    def test_the_review_shows_its_loader_before_its_facts(self):
        context = self.browser.new_context(viewport={"width": 1280, "height": 800}, timezone_id="UTC")
        self.addCleanup(context.close)
        page = context.new_page()
        page.goto(f"{SKETCH}#actions")
        page.get_by_role("button", name="Send", exact=True).click()
        root = page.locator("section[data-state]").filter(visible=True)
        self.walk_the_send_steps(root)
        expect(root.get_by_text("With a click on Send wire")).to_be_visible(timeout=3000)

    def open_upload(self, state="upload-bill"):
        page, section, errors = self.open_watched("actions" if state == "upload-bill" else state)
        if state == "upload-bill":
            section.get_by_role("button", name="Upload bill", exact=True).click()
        return page, page.locator("section[data-state]").filter(visible=True), errors

    def test_the_bill_field_takes_only_its_types_and_its_size(self):
        page, root, _ = self.open_upload()
        field = root.locator('input[type="file"]')
        field.set_input_files({"name": "setup.exe", "mimeType": "application/octet-stream", "buffer": b"x"})
        expect(root.get_by_text("Error: setup.exe is not a PDF or a picture.")).to_be_visible()
        expect(root.get_by_role("button", name="Choose the bill", exact=True)).to_be_visible()
        field.set_input_files({"name": "scan.png", "mimeType": "image/png", "buffer": b"x" * (5 * 1024 * 1024 + 1)})
        expect(root.get_by_text("Error: scan.png is larger than 5 MB.")).to_be_visible()

    def test_a_chosen_bill_uploads_with_a_bar_and_a_cancel_button_and_then_offers_replace(self):
        page, root, _ = self.open_upload()
        field = root.locator('input[type="file"]')
        field.set_input_files({"name": "bill.pdf", "mimeType": "application/pdf", "buffer": b"x" * 2048})
        expect(root.get_by_role("progressbar", name="bill.pdf")).to_be_visible()
        expect(root.get_by_role("button", name="Replace")).to_be_visible(timeout=8000)
        field.set_input_files({"name": "bill-2.pdf", "mimeType": "application/pdf", "buffer": b"x" * 2048})
        expect(root.get_by_text("Replaces bill.pdf")).to_be_visible()
        root.get_by_role("button", name="Cancel upload of bill-2.pdf").click()
        expect(root.get_by_role("button", name="Choose the bill", exact=True)).to_be_visible()
        expect(root.locator("[data-zone]")).to_be_focused()

    def test_a_drag_over_the_zone_changes_the_look_and_a_drop_adds_the_bill(self):
        page, root, _ = self.open_upload()
        data = page.evaluate_handle("() => { const data = new DataTransfer(); data.items.add(new File(['x'], 'dropped.pdf', {type: 'application/pdf'})); return data; }")
        zone = root.locator("[data-zone]")
        zone.dispatch_event("dragover", {"dataTransfer": data})
        expect(zone).to_have_attribute("data-dragging", "")
        expect(root.get_by_text("Drop to add the bill")).to_be_visible()
        zone.dispatch_event("drop", {"dataTransfer": data})
        expect(root.get_by_text("dropped.pdf").first).to_be_visible()
        expect(root.locator("[data-dragging]")).to_have_count(0)

    def test_a_failed_upload_keeps_its_row_and_retry_starts_it_again(self):
        page, root, _ = self.open_upload("upload-bill-failed")
        expect(root.get_by_text("Error: Upload failed.")).to_be_visible()
        root.get_by_role("button", name="Send the bill").click()
        expect(root.get_by_text("Error: 1 file did not upload. Retry it or remove it.")).to_be_visible()
        root.get_by_role("button", name="Retry").click()
        expect(root.get_by_role("progressbar", name="bill.pdf")).to_be_visible()

    def open_dashboard(self):
        page, section, errors = self.open_watched("actions")
        section.get_by_role("button", name="Customize the page").click()
        return page, page.locator("section[data-state]").filter(visible=True), errors

    def test_the_dashed_card_control_and_add_card_open_the_library_dialog_and_apply_removes_a_card(self):
        for opener in ("header", "slot"):
            with self.subTest(opener=opener):
                page, root, errors = self.open_dashboard()
                if opener == "header":
                    root.get_by_role("button", name="Add Card", exact=True).first.click()
                else:
                    root.locator(".empty_slot").click()
                dialog = page.get_by_role("dialog", name="Add cards")
                expect(dialog).to_be_visible()
                dialog.get_by_role("button", name="Remove Count").click()
                dialog.get_by_role("button", name="Apply").click()
                expect(dialog).to_be_hidden()
                expect(root.locator('.cg_card[data-key="count"]')).to_have_count(0)
                expect(root.locator(".cg_card")).to_have_count(5)
                self.assertEqual(errors, [])

    def test_cancel_and_escape_close_the_library_dialog_without_a_change(self):
        page, root, _ = self.open_dashboard()
        opener = root.get_by_role("button", name="Add Card", exact=True).first
        opener.click()
        dialog = page.get_by_role("dialog", name="Add cards")
        dialog.get_by_role("button", name="Remove Count").click()
        dialog.get_by_role("button", name="Cancel").click()
        expect(dialog).to_be_hidden()
        expect(root.locator(".cg_card")).to_have_count(6)
        expect(opener).to_be_focused()
        opener.click()
        page.keyboard.press("Escape")
        expect(dialog).to_be_hidden()
        expect(opener).to_be_focused()

    def test_card_settings_open_next_to_the_card_and_apply_resizes_it(self):
        page, root, _ = self.open_dashboard()
        root.get_by_role("button", name="Settings for Actions").click()
        popover = page.get_by_role("dialog", name="Actions settings")
        expect(popover).to_be_visible()
        popover.get_by_text("Medium").click()
        popover.get_by_role("button", name="Apply").click()
        expect(popover).to_be_hidden()
        self.assertEqual(root.locator('[data-key="actions"]').evaluate("node => node.style.gridColumn"), "span 2")

    def test_a_card_moves_with_alt_and_an_arrow_key(self):
        page, root, _ = self.open_dashboard()
        root.locator('.cg_card[data-key="number"]').focus()
        page.keyboard.press("Alt+ArrowDown")
        expect(root.locator(".cg_card").nth(1)).to_have_attribute("data-key", "number")
        expect(root.locator('.cg_card[data-key="number"]')).to_be_focused()

    def test_a_card_moves_when_its_title_is_dragged_over_another_card(self):
        page, root, _ = self.open_dashboard()
        source = root.locator('.cg_card[data-key="actions"] .cg_title').bounding_box()
        target = root.locator('.cg_card[data-key="number"]').bounding_box()
        page.mouse.move(source["x"] + 40, source["y"] + 10)
        page.mouse.down()
        page.mouse.move(target["x"] + target["width"] / 2, target["y"] + target["height"] / 2, steps=15)
        page.mouse.up()
        expect(root.locator(".cg_card").first).to_have_attribute("data-key", "actions")
        expect(root.locator('.cg_card[data-key="actions"]')).to_be_focused()

    def test_done_in_the_dashboard_returns_to_the_overview(self):
        page, section, _ = self.open_dashboard()
        section.get_by_role("button", name="Done").click()
        expect(page.locator('section[data-state="actions"]').get_by_role("heading", level=1)).to_have_text("Good morning, Rosa")
        expect(page.get_by_role("button", name="Customize the page")).to_be_focused()

    def test_the_states_of_the_new_steps_and_dialogs_open_from_their_address(self):
        cases = (("send-purpose", "Purpose"), ("send-details", "Details"), ("send-review", "Review"), ("upload-bill-uploading", "Upload a bill"), ("customize", "Home"))
        for state, heading in cases:
            with self.subTest(state=state):
                page, section, errors = self.open_watched(state)
                expect(section.get_by_role("heading", level=1)).to_have_text(heading)
                self.assertEqual(errors, [])
        page, _, _ = self.open_watched("customize-add")
        expect(page.get_by_role("dialog", name="Add cards")).to_be_visible()
        page, _, _ = self.open_watched("customize-settings")
        expect(page.get_by_role("dialog", name="Key number settings")).to_be_visible()
        page, section, _ = self.open_watched("phone-send-review", 390, 844)
        expect(section.get_by_role("heading", level=1)).to_have_text("Review")


if __name__ == "__main__":
    unittest.main()
