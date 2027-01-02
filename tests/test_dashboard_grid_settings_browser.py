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
SKETCH = (ROOT / "patterns" / "analytics" / "dashboard-grid" / "sketch.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"
SIZES = ((390, 844), (820, 1180), (1280, 800))
LABELS = ("Size", "Period", "Region", "Compare with previous period")
BOXES = """popover => {
    const rect = el => { const r = el.getBoundingClientRect(); return {left: r.left, right: r.right, top: r.top, bottom: r.bottom, width: r.width, height: r.height}; };
    const form = popover.querySelector('.cg_form');
    return {
        popover: rect(popover),
        title: rect(popover.querySelector('h2')),
        groups: [...form.children].map(rect),
        buttons: rect(popover.querySelector('.sketch-row')),
        first_button: rect(popover.querySelector('[data-apply]')),
        labels: [...popover.querySelectorAll('.cg_label, .cg_check_label')].map(el => {
            const s = getComputedStyle(el);
            return [el.textContent.trim(), s.fontSize, s.fontWeight, s.color, s.lineHeight, s.textTransform, s.letterSpacing];
        }),
        selects: [...popover.querySelectorAll('select')].map(rect),
        option: popover.querySelector('input[data-compare]') && rect(popover.querySelector('input[data-compare]')),
    };
}"""
PAINT = """el => { const s = getComputedStyle(el); return {border: ['Top', 'Right', 'Bottom', 'Left'].map(side => parseFloat(s['border' + side + 'Width'])), outline: s.outlineStyle, background: s.backgroundColor}; }"""


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class DashboardGridSettingsBrowserTest(unittest.TestCase):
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

    def open(self, state, width, height, name):
        context = self.browser.new_context(viewport={"width": width, "height": height}, timezone_id="UTC")
        self.addCleanup(context.close)
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        page.set_default_timeout(5000)
        page.goto(f"{SKETCH}#{state}")
        wait_for_geist(page)
        expect(page.locator(f'section[data-state="{state}"]')).to_be_visible()
        dialog = page.get_by_role("dialog", name=name)
        expect(dialog).to_be_visible()
        return page, dialog

    def test_the_settings_dialog_has_one_label_style_one_left_edge_and_one_spacing_step(self):
        for width, height in SIZES:
            with self.subTest(width=width):
                page, dialog = self.open("card-settings", width, height, "Key number settings")
                box = dialog.evaluate(BOXES)
                self.assertEqual([label[0] for label in box["labels"]], list(LABELS))
                fields, option = box["labels"][:3], box["labels"][3]
                self.assertEqual(len({tuple(label[1:]) for label in fields}), 1, fields)
                self.assertEqual(option[1], fields[0][1])
                self.assertEqual(option[2], "400")
                self.assertEqual(fields[0][2], "600")
                self.assertEqual(option[3:], fields[0][3:])
                self.assertEqual(len(box["groups"]), 4)
                left = box["groups"][0]["left"]
                edges = [box["title"]["left"], box["buttons"]["left"], *[group["left"] for group in box["groups"]],
                         *[select["left"] for select in box["selects"]], box["option"]["left"]]
                for edge in edges:
                    self.assertAlmostEqual(edge, left, delta=1)
                gaps = [round(b["top"] - a["bottom"], 1) for a, b in zip(box["groups"], box["groups"][1:] + [box["buttons"]])]
                self.assertEqual(len(set(gaps)), 1, gaps)
                self.assertEqual(round(box["groups"][0]["top"] - box["title"]["bottom"], 1), gaps[0])
                self.assertEqual(gaps[0], 16)
                inner = box["popover"]["width"] - 2 * 16
                widths = {round(select["width"]) for select in box["selects"]}
                self.assertEqual(len(widths), 1)
                self.assertAlmostEqual(widths.pop(), inner if width == 390 else inner / 2, delta=2)
                self.assertLessEqual(box["popover"]["right"], width)
                self.assertGreaterEqual(box["popover"]["left"], 0)
                self.assertEqual(page.evaluate("document.documentElement.scrollWidth"), width)

    def test_the_controls_have_no_outline_at_rest_and_a_pale_fill(self):
        page, dialog = self.open("card-settings", 1280, 800, "Key number settings")
        page.evaluate("document.activeElement && document.activeElement.blur()")
        controls = [dialog.locator("select").nth(0), dialog.locator("select").nth(1), dialog.locator("select").nth(2)]
        for control in controls:
            paint = control.evaluate(PAINT)
            self.assertEqual(paint["border"], [0, 0, 0, 0])
            self.assertEqual(paint["outline"], "none")
            self.assertNotEqual(paint["background"], "rgba(0, 0, 0, 0)")
        checkbox = dialog.get_by_role("checkbox", name="Compare with previous period")
        self.assertEqual(checkbox.evaluate(PAINT)["outline"], "none")
        expect(dialog.locator(".cg_span, .sketch-choice-card, .sketch-field, .quiet")).to_have_count(0)
        expect(dialog.locator("fieldset, legend")).to_have_count(0)

    def test_the_checkbox_names_what_it_does_and_the_size_is_a_named_select(self):
        page, dialog = self.open("card-settings", 390, 844, "Key number settings")
        option = dialog.get_by_role("checkbox", name="Compare with previous period")
        expect(option).to_be_checked()
        expect(dialog.get_by_role("switch")).to_have_count(0)
        expect(dialog.get_by_role("checkbox", name="Previous period", exact=True)).to_have_count(0)
        size = dialog.get_by_role("combobox", name="Size")
        expect(size).to_have_value("2")
        expect(size.locator("option")).to_have_text(["Small", "Medium", "Large"])
        expect(dialog.get_by_role("radiogroup")).to_have_count(0)
        expect(dialog.locator(".cg_size, .cg_sizes, .cg_switch")).to_have_count(0)
        self.assertEqual(option.locator("xpath=..").evaluate("el => getComputedStyle(el.querySelector('.cg_check_label')).fontWeight"), "400")
        self.assertGreaterEqual(option.locator("xpath=..").bounding_box()["height"], 44)
        for select in dialog.get_by_role("combobox").all():
            self.assertGreaterEqual(select.bounding_box()["height"], 44)

    def test_a_card_without_filters_has_the_same_dialog_with_only_the_size(self):
        page, section = self.open_grid()
        page.get_by_role("button", name="Settings for Progress").click()
        dialog = page.get_by_role("dialog", name="Progress settings")
        expect(dialog).to_be_visible()
        box = dialog.evaluate(BOXES)
        self.assertEqual([label[0] for label in box["labels"]], ["Size"])
        self.assertAlmostEqual(box["groups"][0]["left"], box["title"]["left"], delta=1)
        self.assertEqual(round(box["buttons"]["top"] - box["groups"][0]["bottom"], 1), 16)

    def open_grid(self):
        context = self.browser.new_context(viewport={"width": 1280, "height": 800}, timezone_id="UTC")
        self.addCleanup(context.close)
        page = context.new_page()
        page.set_default_timeout(5000)
        page.goto(f"{SKETCH}#auto-edit")
        section = page.locator('section[data-state="auto-edit"]')
        expect(section).to_be_visible()
        return page, section

    def test_the_add_dialog_has_one_left_edge_and_one_spacing_step(self):
        for width, height in SIZES:
            with self.subTest(width=width):
                page, dialog = self.open("add-dialog", width, height, "Add cards")
                box = dialog.evaluate("""dialog => {
                    const rect = el => { const r = el.getBoundingClientRect(); return {left: r.left, right: r.right, top: r.top, bottom: r.bottom}; };
                    const first = dialog.querySelector('[data-group="0"]');
                    return {
                        dialog: rect(dialog), title: rect(dialog.querySelector('h2')), heading: rect(first.querySelector('h3')),
                        card: rect(first.querySelector('.preview_card')), buttons: rect(dialog.querySelector('.library_footer')),
                        head_gap: first.querySelector('.preview_card').getBoundingClientRect().top - first.querySelector('h3').getBoundingClientRect().bottom,
                        columns: getComputedStyle(first.querySelector('.preview_grid')).columnGap,
                        rows: getComputedStyle(first.querySelector('.preview_grid')).rowGap,
                        group_gap: dialog.querySelector('[data-group="1"]').getBoundingClientRect().top - first.getBoundingClientRect().bottom,
                        headings: [...dialog.querySelectorAll('[data-group] > h3')].map(h => { const s = getComputedStyle(h); return [s.fontSize, s.fontWeight, s.color]; }),
                    };
                }""")
                for edge in (box["heading"]["left"], box["card"]["left"], box["buttons"]["left"]):
                    self.assertAlmostEqual(edge, box["title"]["left"], delta=1)
                self.assertEqual(round(box["head_gap"]), 16)
                self.assertEqual(box["columns"], "16px")
                self.assertEqual(box["rows"], "16px")
                self.assertEqual(round(box["group_gap"]), 32)
                self.assertEqual(len({tuple(h) for h in box["headings"]}), 1)


if __name__ == "__main__":
    unittest.main()
