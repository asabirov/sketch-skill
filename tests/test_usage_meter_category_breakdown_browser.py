import os
import pathlib
import re
import unittest

try:
    from playwright.sync_api import Error as PlaywrightError
    from playwright.sync_api import expect, sync_playwright
except ImportError:
    sync_playwright = None

from browser_fonts import GEIST_FONT_FACE, wait_for_geist

ROOT = pathlib.Path(__file__).parents[1]
SKETCH_PATH = ROOT / "patterns" / "analytics" / "usage-meter" / "sketch-category-breakdown.html"
SKETCH = SKETCH_PATH.as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"
SIZES = {390: 844, 1280: 800}
STATES = re.findall(r'data-state="([^"]+)"', SKETCH_PATH.read_text(encoding="utf-8"))
EXPECTED_STATES = [
    "category-breakdown",
    "category-breakdown-near-limit",
    "category-breakdown-over-limit",
    "category-breakdown-selected",
    "category-breakdown-larger-limit",
    "category-breakdown-empty",
    "category-breakdown-error",
    "category-breakdown-narrow",
    "category-breakdown-focus",
]


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class UsageMeterCategoryBreakdownBrowserTest(unittest.TestCase):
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

    def open(self, state, width=1280, height=800, **options):
        options.setdefault("viewport", {"width": width, "height": height})
        context = self.browser.new_context(**options, timezone_id="UTC", reduced_motion="reduce")
        self.addCleanup(context.close)
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        page.goto(f"{SKETCH}#{state}")
        wait_for_geist(page)
        section = page.locator(f'section[data-state="{state}"]')
        expect(section).to_be_visible()
        return page, section

    def outline(self, locator):
        return locator.evaluate("el => { const s = getComputedStyle(el); return [s.outlineStyle, parseFloat(s.outlineWidth)]; }")

    def visible_outline_count(self, section):
        return section.evaluate("""section => [...section.querySelectorAll('*')].filter(el => {
            const s = getComputedStyle(el);
            return s.outlineStyle !== 'none' && parseFloat(s.outlineWidth) > 0;
        }).length""")

    def test_the_file_holds_all_nine_states_of_the_issue(self):
        self.assertEqual(STATES, EXPECTED_STATES)

    def test_category_breakdown_at_rest_has_the_split_key_and_aligned_controls(self):
        for width in SIZES:
            with self.subTest(width=width):
                page, section = self.open("category-breakdown", width)
                expect(section.get_by_role("heading", name="Storage")).to_be_visible()
                expect(section.locator("[data-pill]")).to_have_text("2.6 GB free")
                expect(section.locator("[data-num]")).to_have_text("12.4")
                expect(section.locator("[data-unit]")).to_have_text("GB of 15 GB used")
                for category, name, amount in (("d", "Documents", "4.2"), ("p", "Photos", "5.1"), ("b", "Backups", "3.1")):
                    cell = section.locator(f'[data-cat="{category}"]')
                    expect(cell).to_contain_text(name)
                    expect(cell).to_contain_text(amount)
                    expect(cell).to_have_attribute("aria-pressed", "false")
                expect(section.locator("[data-free]")).to_contain_text("Free")
                expect(section.locator("[data-free]")).to_contain_text("2.6")
                expect(section.locator(".um_key > li")).to_have_count(4)

                found = section.evaluate("""section => {
                    const box = part => part.getBoundingClientRect();
                    const card = section.querySelector('.um_card');
                    const cardStyle = getComputedStyle(card);
                    const bar = section.querySelector('[data-bar]');
                    return {
                        title: box(section.querySelector('h1')).left,
                        bar: box(bar).left,
                        barWidth: box(bar).width,
                        label: box(section.querySelector('[data-cat="d"] .um_label')).left,
                        add: box(section.querySelector('[data-add]')).left,
                        segments: [...section.querySelectorAll('.um_seg')].map(seg => {
                            const s = getComputedStyle(seg);
                            return {width: box(seg).width, border: parseFloat(s.borderRightWidth)};
                        }),
                        switchRight: box(section.querySelector('.sketch-segmented')).right,
                        cardRight: box(card).right - parseFloat(cardStyle.paddingRight),
                        pageWidth: document.documentElement.scrollWidth,
                    };
                }""")
                for edge in ("title", "bar", "label", "add"):
                    self.assertAlmostEqual(found[edge], found["title"], delta=1, msg=edge)
                self.assertAlmostEqual(found["switchRight"], found["cardRight"], delta=1)
                self.assertEqual(len(found["segments"]), 3)
                for segment in found["segments"]:
                    self.assertGreater(segment["width"], 0)
                    self.assertAlmostEqual(segment["border"], 2, delta=0.5)
                used_width = sum(segment["width"] for segment in found["segments"])
                self.assertAlmostEqual(used_width, found["barWidth"] * 12.4 / 15, delta=2)
                self.assertLessEqual(found["pageWidth"], width)
                for selector in ("[data-add]", "[data-reset]", ".sketch-segmented label"):
                    self.assertEqual(self.outline(section.locator(selector).first)[0], "none", selector)
                self.assertEqual(self.visible_outline_count(section), 0)

    def test_a_category_press_shows_its_amount_and_a_second_press_returns(self):
        for width in SIZES:
            with self.subTest(width=width):
                page, section = self.open("category-breakdown", width)
                photos = section.locator('[data-cat="p"]')
                photos.click()
                expect(photos).to_have_attribute("aria-pressed", "true")
                expect(section.locator("[data-num]")).to_have_text("5.1")
                expect(section.locator("[data-unit]")).to_have_text("GB in Photos, 34% of plan")
                dimmed = section.evaluate("""section => {
                    const parts = [...section.querySelectorAll('.um_seg')].map(seg => parseFloat(getComputedStyle(seg).opacity));
                    const chosen = getComputedStyle(section.querySelector('[data-cat="p"] .um_label')).color;
                    const other = getComputedStyle(section.querySelector('[data-cat="d"] .um_label')).color;
                    const line = getComputedStyle(section.querySelector('[data-cat="p"]'), '::after');
                    return {parts, chosen, other, line: [line.content, parseFloat(line.height)]};
                }""")
                self.assertEqual(dimmed["parts"], [0.25, 1, 0.25])
                self.assertNotEqual(dimmed["chosen"], dimmed["other"])
                self.assertNotEqual(dimmed["line"][0], "none")
                self.assertAlmostEqual(dimmed["line"][1], 2, delta=0.5)

                photos.click()
                expect(photos).to_have_attribute("aria-pressed", "false")
                expect(section.locator("[data-num]")).to_have_text("12.4")
                expect(section.locator("[data-unit]")).to_have_text("GB of 15 GB used")
                self.assertEqual(section.locator(".um_seg").evaluate_all("parts => parts.map(part => parseFloat(getComputedStyle(part).opacity))"), [1, 1, 1])
                self.assertEqual(section.locator('[data-cat="p"]').evaluate("el => getComputedStyle(el, '::after').content"), "none")

                section.get_by_role("button", name="Add files").click()
                expect(section.locator("[data-num]")).to_have_text("14.8")
                expect(section.locator("[data-pill]")).to_have_text("Almost full")
                section.get_by_role("button", name="Reset").click()
                expect(section.locator("[data-num]")).to_have_text("12.4")
                expect(section.locator("[data-pill]")).to_have_text("2.6 GB free")

    def test_near_and_over_limit_states_scale_the_bar_and_move_the_switch_to_50_gb(self):
        for width in SIZES:
            with self.subTest(width=width):
                page, section = self.open("category-breakdown-near-limit", width)
                expect(section.locator("[data-num]")).to_have_text("14.8")
                pill = section.locator("[data-pill]")
                expect(pill).to_have_text("Almost full")
                expect(pill.locator("[data-icon='warning'], svg")).to_have_count(1)
                expect(section.locator("[data-free]")).to_contain_text("0.2")
                frame = pill.evaluate("el => { const s = getComputedStyle(el); return [s.borderStyle, parseFloat(s.borderWidth), s.gap]; }")
                self.assertEqual(frame[0], "solid")
                self.assertGreater(frame[1], 0)
                self.assertEqual(frame[2], "6px")
                section.get_by_role("button", name="Add files").click()
                expect(section.locator("[data-num]")).to_have_text("16.4")
                expect(pill).to_have_text("1.4 GB over")
                expect(section.locator(".um_limit")).to_be_visible()

                page, section = self.open("category-breakdown-over-limit", width)
                pill = section.locator("[data-pill]")
                expect(section.locator("[data-num]")).to_have_text("16.4")
                expect(pill).to_have_text("1.4 GB over")
                expect(section.locator("[data-free]")).to_contain_text("Over limit")
                expect(section.locator("[data-free]")).to_contain_text("1.4")
                scaled = section.evaluate("""section => {
                    const bar = section.querySelector('[data-bar]').getBoundingClientRect();
                    const limit = section.querySelector('.um_limit').getBoundingClientRect();
                    return {
                        used: [...section.querySelectorAll('.um_seg')].reduce((sum, seg) => sum + seg.getBoundingClientRect().width, 0),
                        bar: bar.width,
                        limit: limit.left + limit.width / 2 - bar.left,
                        pill: getComputedStyle(section.querySelector('[data-pill]')).backgroundColor,
                        page: getComputedStyle(document.body).backgroundColor,
                    };
                }""")
                self.assertAlmostEqual(scaled["used"], scaled["bar"], delta=2)
                self.assertAlmostEqual(scaled["limit"], scaled["bar"] * 15 / 16.4, delta=2)
                self.assertNotEqual(scaled["pill"], scaled["page"])

                section.locator('.sketch-segmented label:has(input[value="50"])').click()
                expect(section.get_by_role("radio", name="50 GB")).to_be_checked()
                expect(pill).to_have_text("33.6 GB free")
                expect(section.locator("[data-num]")).to_have_text("16.4")
                expect(section.locator("[data-unit]")).to_have_text("GB of 50 GB used")
                expect(section.locator("[data-free]")).to_contain_text("33.6")
                expect(section.locator(".um_limit")).to_be_hidden()
                larger = section.locator(".um_seg").evaluate_all("parts => parts.reduce((sum, part) => sum + part.getBoundingClientRect().width, 0)")
                bar_width = section.locator("[data-bar]").evaluate("bar => bar.getBoundingClientRect().width")
                self.assertAlmostEqual(larger, bar_width * 16.4 / 50, delta=2)
                section.locator('.sketch-segmented label:has(input[value="15"])').click()
                expect(section.get_by_role("radio", name="15 GB")).to_be_checked()
                expect(pill).to_have_text("1.4 GB over")

                page, section = self.open("category-breakdown-larger-limit", width)
                expect(section.get_by_role("radio", name="50 GB")).to_be_checked()
                expect(section.locator("[data-num]")).to_have_text("16.4")
                expect(section.locator("[data-pill]")).to_have_text("33.6 GB free")
                expect(section.locator("[data-unit]")).to_have_text("GB of 50 GB used")
                expect(section.locator("[data-free]")).to_contain_text("33.6")
                expect(section.locator(".um_limit")).to_be_hidden()

    def test_selected_state_dims_the_other_categories_and_a_second_press_returns(self):
        for width in SIZES:
            with self.subTest(width=width):
                page, section = self.open("category-breakdown-selected", width)
                photos = section.locator('[data-cat="p"]')
                expect(photos).to_have_attribute("aria-pressed", "true")
                expect(section.locator("[data-num]")).to_have_text("7.5")
                expect(section.locator("[data-unit]")).to_have_text("GB in Photos, 50% of plan")
                expect(section.locator("[data-free]")).to_contain_text("Over limit")
                changed = section.evaluate("""section => {
                    const photos = section.querySelector('[data-cat="p"]');
                    const other = section.querySelector('[data-cat="d"]');
                    const line = getComputedStyle(photos, '::after');
                    return {
                        parts: [...section.querySelectorAll('.um_seg')].map(seg => parseFloat(getComputedStyle(seg).opacity)),
                        marks: [...section.querySelectorAll('.um_swatch')].map(mark => parseFloat(getComputedStyle(mark).opacity)),
                        chosen: getComputedStyle(photos.querySelector('.um_label')).color,
                        other: getComputedStyle(other.querySelector('.um_label')).color,
                        line: [line.content, line.backgroundColor, line.height],
                    };
                }""")
                self.assertEqual(changed["parts"], [0.25, 1, 0.25])
                self.assertEqual(changed["marks"][0], 0.45)
                self.assertEqual(changed["marks"][2], 0.45)
                self.assertNotEqual(changed["chosen"], changed["other"])
                self.assertNotEqual(changed["line"][0], "none")
                self.assertEqual(changed["line"][2], "2px")

                photos.click()
                expect(photos).to_have_attribute("aria-pressed", "false")
                expect(section.locator("[data-num]")).to_have_text("16.4")
                expect(section.locator("[data-unit]")).to_have_text("GB of 15 GB used")
                self.assertEqual(section.locator(".um_seg").evaluate_all("parts => parts.map(part => parseFloat(getComputedStyle(part).opacity))"), [1, 1, 1])

    def test_empty_state_draws_no_parts_and_add_files_fills_the_split(self):
        for width in SIZES:
            with self.subTest(width=width):
                page, section = self.open("category-breakdown-empty", width)
                expect(section.locator("[data-num]")).to_have_text("0.0")
                expect(section.locator("[data-unit]")).to_have_text("GB of 15 GB used")
                expect(section.locator("[data-pill]")).to_have_text("15.0 GB free")
                expect(section.locator("[data-free]")).to_contain_text("15.0")
                expect(section.locator("[data-note]")).to_have_text("No files yet. Add files to see the split.")
                for category in ("d", "p", "b"):
                    cell = section.locator(f'[data-cat="{category}"]')
                    expect(cell).to_be_disabled()
                    expect(cell).to_contain_text("0.0")
                empty_parts = section.locator(".um_seg").evaluate_all("parts => parts.map(part => { const s = getComputedStyle(part); return [part.getBoundingClientRect().width, parseFloat(s.borderRightWidth)]; })")
                self.assertEqual(empty_parts, [[0, 0], [0, 0], [0, 0]])

                section.get_by_role("button", name="Add files").click()
                expect(section.locator("[data-num]")).to_have_text("12.4")
                expect(section.locator("[data-pill]")).to_have_text("2.6 GB free")
                expect(section.locator("[data-note]")).to_have_text("")
                expect(section.locator('[data-cat="d"]')).to_be_enabled()

    def test_error_state_disables_add_and_reset_and_try_again_loads_with_focus(self):
        for width, key in ((390, "Space"), (1280, "Enter")):
            with self.subTest(width=width, key=key):
                page, section = self.open("category-breakdown-error", width)
                expect(section.locator(".um_pill")).to_have_text("Not loaded")
                expect(section.locator(".um_pill [data-icon='warning'], .um_pill svg")).to_have_count(1)
                alert = section.get_by_role("alert")
                expect(alert).to_contain_text("Storage could not load")
                expect(alert).to_contain_text("Your limit stays at 15 GB. Nothing was changed.")
                add = section.get_by_role("button", name="Add files")
                reset = section.get_by_role("button", name="Reset")
                expect(add).to_be_disabled()
                expect(reset).to_be_disabled()
                expect(section.get_by_role("radio", name="50 GB")).to_be_enabled()
                retry = alert.get_by_role("button", name="Try again")
                retry.focus()
                expect(retry).to_be_focused()
                page.keyboard.press(key)
                loading = section.get_by_role("status", name="Loading storage")
                expect(loading).to_be_focused()
                expect(loading.locator(".sketch-skeleton")).to_have_count(3)
                expect(loading).to_have_class(re.compile(r"\bsketch-pulse\b"))
                expect(section.get_by_role("alert")).to_have_count(0)
                add = section.get_by_role("button", name="Add files")
                expect(add).to_be_focused(timeout=5000)
                expect(loading).to_have_count(0)
                expect(section.locator("[data-num]")).to_have_text("12.4")
                expect(section.locator("[data-unit]")).to_have_text("GB of 15 GB used")
                expect(section.locator("[data-pill]")).to_have_text("2.6 GB free")

    def test_limit_chosen_while_retry_loads_stays_selected_after_load(self):
        for width in SIZES:
            with self.subTest(width=width):
                page, section = self.open("category-breakdown-error", width)
                section.get_by_role("button", name="Try again").click()
                loading = section.get_by_role("status", name="Loading storage")
                expect(loading).to_be_focused()
                fifty = section.get_by_role("radio", name="50 GB")
                expect(fifty).to_be_enabled()
                section.locator('.sketch-segmented label:has(input[value="50"])').click()
                expect(fifty).to_be_checked()
                add = section.get_by_role("button", name="Add files")
                expect(add).to_be_focused(timeout=5000)
                expect(fifty).to_be_checked()
                expect(section.locator("[data-unit]")).to_have_text("GB of 50 GB used")
                expect(section.locator("[data-pill]")).to_have_text("37.6 GB free")

    def test_narrow_state_uses_two_key_columns_and_puts_the_switch_on_the_right_edge(self):
        for width in SIZES:
            with self.subTest(width=width):
                page, section = self.open("category-breakdown-narrow", width)
                found = section.evaluate("""section => {
                    const card = section.querySelector('.um_card');
                    const key = section.querySelector('.um_key');
                    const switchBox = section.querySelector('.sketch-segmented');
                    const add = section.querySelector('[data-add]');
                    const reset = section.querySelector('[data-reset]');
                    const cardRect = card.getBoundingClientRect();
                    const padding = parseFloat(getComputedStyle(card).paddingRight);
                    return {
                        cardWidth: cardRect.width,
                        columns: getComputedStyle(key).gridTemplateColumns.split(' ').filter(Boolean).length,
                        rows: getComputedStyle(key).gridTemplateRows.split(' ').filter(Boolean).length,
                        cells: key.children.length,
                        switchRight: switchBox.getBoundingClientRect().right,
                        cardRight: cardRect.right - padding,
                        switchCenter: switchBox.getBoundingClientRect().top + switchBox.getBoundingClientRect().height / 2,
                        addCenter: add.getBoundingClientRect().top + add.getBoundingClientRect().height / 2,
                        resetCenter: reset.getBoundingClientRect().top + reset.getBoundingClientRect().height / 2,
                        pageWidth: document.documentElement.scrollWidth,
                    };
                }""")
                self.assertLessEqual(found["cardWidth"], 391)
                self.assertEqual((found["columns"], found["rows"], found["cells"]), (2, 2, 4))
                self.assertAlmostEqual(found["switchRight"], found["cardRight"], delta=1)
                self.assertAlmostEqual(found["switchCenter"], found["addCenter"], delta=1)
                self.assertAlmostEqual(found["switchCenter"], found["resetCenter"], delta=1)
                self.assertLessEqual(found["pageWidth"], width)

    def test_focus_state_shows_one_outline_and_tab_order_works_the_controls(self):
        for width in SIZES:
            with self.subTest(width=width):
                page, section = self.open("category-breakdown-focus", width)
                docs, photos, backups = (section.locator(f'[data-cat="{key}"]') for key in ("d", "p", "b"))
                expect(docs).to_be_focused()
                self.assertNotEqual(self.outline(docs)[0], "none")
                self.assertGreater(self.outline(docs)[1], 0)
                self.assertEqual(self.visible_outline_count(section), 1)
                expect(photos).to_have_attribute("aria-pressed", "false")

                page.keyboard.press("Tab")
                expect(photos).to_be_focused()
                self.assertEqual(self.outline(docs)[0], "none")
                self.assertNotEqual(self.outline(photos)[0], "none")
                self.assertEqual(self.visible_outline_count(section), 1)

                page.keyboard.press("Space")
                expect(photos).to_have_attribute("aria-pressed", "true")
                expect(section.locator("[data-num]")).to_have_text("5.1")
                expect(section.locator("[data-unit]")).to_have_text("GB in Photos, 34% of plan")
                page.keyboard.press("Enter")
                expect(photos).to_have_attribute("aria-pressed", "false")
                expect(section.locator("[data-num]")).to_have_text("12.4")
                expect(section.locator("[data-unit]")).to_have_text("GB of 15 GB used")

                page.keyboard.press("Tab")
                expect(backups).to_be_focused()
                page.keyboard.press("Tab")
                expect(section.get_by_role("button", name="Add files")).to_be_focused()
                page.keyboard.press("Tab")
                expect(section.get_by_role("button", name="Reset")).to_be_focused()
                page.keyboard.press("Tab")
                first_limit = section.get_by_role("radio", name="15 GB")
                second_limit = section.get_by_role("radio", name="50 GB")
                expect(first_limit).to_be_focused()
                expect(first_limit).to_be_checked()
                self.assertNotEqual(self.outline(section.locator(".sketch-segmented label").first)[0], "none")
                page.keyboard.press("ArrowRight")
                expect(second_limit).to_be_focused()
                expect(second_limit).to_be_checked()
                expect(section.locator("[data-pill]")).to_have_text("37.6 GB free")
                expect(section.locator("[data-unit]")).to_have_text("GB of 50 GB used")
                page.keyboard.press("ArrowLeft")
                expect(first_limit).to_be_focused()
                expect(first_limit).to_be_checked()
                expect(section.locator("[data-pill]")).to_have_text("2.6 GB free")
                expect(section.locator("[data-unit]")).to_have_text("GB of 15 GB used")


if __name__ == "__main__":
    unittest.main()
