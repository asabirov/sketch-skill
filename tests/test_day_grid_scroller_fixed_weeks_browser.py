import base64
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
from design_evidence import SIZES, assert_design, capture_hover_pressed, capture_state_picture, record_measurement

ROOT = pathlib.Path(__file__).parents[1]
SKETCH = (ROOT / "patterns" / "analytics" / "day-grid-scroller" / "sketch-fixed-weeks.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"
STATES = ("fixed-weeks", "fixed-weeks-empty", "fixed-weeks-narrow", "fixed-weeks-loading",
          "fixed-weeks-error", "fixed-weeks-tooltip", "fixed-weeks-focus")
WIDTHS = ((320, 800), (390, 844), (820, 1180), (1280, 800), (1600, 1000))
GONE_TEXT = ("Last 12 weeks", "Daily spending", "$4,390", "3.6%", "Less", "More")
ROW_LUMA = """async b64 => {
    const img = new Image();
    img.src = 'data:image/png;base64,' + b64;
    await img.decode();
    const canvas = document.createElement('canvas');
    canvas.width = img.width; canvas.height = img.height;
    const ctx = canvas.getContext('2d');
    ctx.drawImage(img, 0, 0);
    const row = ctx.getImageData(0, 0, img.width, 1).data;
    return Array.from({length: img.width}, (_, x) => Math.round(0.2126 * row[x * 4] + 0.7152 * row[x * 4 + 1] + 0.0722 * row[x * 4 + 2]));
}"""


def grid_name(weeks):
    return f"Daily spending by weekday over {weeks} weeks. The arrow keys move from day to day."


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class DayGridScrollerFixedWeeksBrowserTest(unittest.TestCase):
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

    def open(self, state, width=390, height=844, **options):
        options.setdefault("viewport", {"width": width, "height": height})
        context = self.browser.new_context(**options, timezone_id="UTC")
        self.addCleanup(context.close)
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        page.set_default_timeout(5000)
        page.goto(f"{SKETCH}#{state}")
        wait_for_geist(page)
        section = page.locator(f'section[data-state="{state}"]')
        expect(section).to_be_visible()
        return page, section

    def outline(self, locator):
        return locator.evaluate("el => { const s = getComputedStyle(el); return [s.outlineStyle, parseFloat(s.outlineWidth)]; }")

    def assert_no_sideways(self, page, width):
        self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), width)

    def weeks(self, section):
        return section.locator(".fw_grid").evaluate("el => Number(el.style.getPropertyValue('--weeks'))")

    def ring_sequence(self, page, cell):
        box = cell.bounding_box()
        png = page.screenshot(clip={"x": box["x"] - 8, "y": box["y"] + box["height"] / 2, "width": box["width"] / 2 + 8, "height": 1})
        luma = page.evaluate(ROW_LUMA, base64.b64encode(png).decode())
        sequence = []
        for value in reversed(luma):
            kind = "D" if value < 100 else "L" if value > 170 else "M"
            if kind != "M" and (not sequence or sequence[-1] != kind):
                sequence.append(kind)
        return "".join(sequence)

    def assert_ring(self, page, section, cell):
        on = section.locator(".fw_cell.on")
        expect(on).to_have_count(1)
        expect(on).to_have_attribute("aria-label", cell.get_attribute("aria-label"))
        style = on.evaluate("el => { const s = getComputedStyle(el); return [s.outlineStyle, s.boxShadow, getComputedStyle(el.parentElement).columnGap]; }")
        self.assertEqual(style[0], "none")
        self.assertEqual(style[1], "rgb(251, 251, 248) 0px 0px 0px 2px, rgb(27, 27, 25) 0px 0px 0px 4px")
        self.assertGreaterEqual(float(style[2].replace("px", "")), 4)
        sequence = self.ring_sequence(page, on)
        level = on.get_attribute("class")
        self.assertIn("LD" if "l3" not in level else "DLD", sequence, f"{cell.get_attribute('aria-label')} {level}: {sequence}")

    def test_the_block_is_only_the_grid_with_a_name(self):
        for state in STATES:
            with self.subTest(state=state):
                page, section = self.open(state, 1280, 800)
                text = section.inner_text()
                for gone in GONE_TEXT:
                    self.assertNotIn(gone, text)
                for selector in (".fw_head", ".fw_foot", ".fw_key", ".fw_step", ".fw_period", "[data-total]", "[data-change]", "h1"):
                    expect(section.locator(selector)).to_have_count(0)
                    if state in ("fixed-weeks", "fixed-weeks-tooltip", "fixed-weeks-focus", "fixed-weeks-narrow"):
                        expect(section.get_by_role("group", name=grid_name(self.weeks(section)))).to_be_visible()
        page, section = self.open("fixed-weeks", 1280, 800)
        screen, grid = section.locator(".fw_screen").bounding_box(), section.locator(".fw_grid").bounding_box()
        self.assertAlmostEqual(grid["x"], screen["x"] + 16, delta=1)
        self.assertAlmostEqual(grid["width"], screen["width"] - 32, delta=1)
        self.assertAlmostEqual(grid["y"], screen["y"] + 24, delta=1)

    def test_a_day_gets_a_ring_under_the_pointer_on_a_tap_and_on_the_keyboard_focus(self):
        for width, height in ((390, 844), (1280, 800)):
            with self.subTest(width=width):
                page, section = self.open("fixed-weeks", width, height)
                tip = section.locator(".fw_tip")
                darkest = section.locator(".fw_cell.l3").nth(section.locator(".fw_cell.l3").count() // 2)
                lightest = section.locator(".fw_cell.l0").nth(section.locator(".fw_cell.l0").count() // 2)
                expect(section.locator(".fw_cell.on")).to_have_count(0)
                for cell in (lightest, darkest):
                    cell.hover()
                    self.assert_ring(page, section, cell)
                    expect(tip).to_have_text(cell.get_attribute("aria-label"))
                page.mouse.move(0, 0)
                expect(section.locator(".fw_cell.on")).to_have_count(0)
                expect(tip).to_be_hidden()
                page.mouse.click(1, 1)
                page.keyboard.press("Tab")
                page.keyboard.press("ArrowLeft")
                self.assert_ring(page, section, section.locator(".fw_cell.on"))
                page.keyboard.press("Escape")
                expect(section.locator(".fw_cell.on")).to_have_count(0)

    def test_a_tap_keeps_the_ring_and_the_hint_until_a_tap_outside_the_grid(self):
        page, section = self.open("fixed-weeks", 390, 844, has_touch=True, is_mobile=True)
        cells = section.locator(".fw_cell")
        day, other = cells.nth(40), cells.nth(5)
        tip = section.locator(".fw_tip")
        before = page.evaluate("() => [location.href, scrollY]")
        day.tap()
        expect(tip).to_have_text(day.get_attribute("aria-label"))
        expect(section.locator(".fw_cell.on")).to_have_attribute("aria-label", day.get_attribute("aria-label"))
        other.tap()
        expect(tip).to_have_text(other.get_attribute("aria-label"))
        expect(section.locator(".fw_cell.on")).to_have_count(1)
        expect(section.locator(".fw_cell.on")).to_have_attribute("aria-label", other.get_attribute("aria-label"))
        page.touchscreen.tap(195, 500)
        expect(tip).to_be_hidden()
        expect(section.locator(".fw_cell.on")).to_have_count(0)
        day.tap()
        expect(tip).to_be_visible()
        self.assertEqual(self.outline(section.get_by_role("group", name=grid_name(12)))[0], "none")
        self.assertEqual(page.evaluate("() => [location.href, scrollY]"), before)

    def test_the_keyboard_moves_the_ring_and_the_grid_outline_returns_on_escape(self):
        page, section = self.open("fixed-weeks", 1280, 800)
        grid = section.locator(".fw_grid")
        page.mouse.click(1, 1)
        page.keyboard.press("Tab")
        expect(grid).to_be_focused()
        self.assertNotEqual(self.outline(grid)[0], "none")
        expect(section.locator(".fw_cell.on")).to_have_count(0)
        page.keyboard.press("ArrowLeft")
        focused_day = section.locator(".fw_cell.on")
        expect(focused_day).to_have_attribute("aria-label", re.compile(r"^Sun 6 Dec: \$"))
        self.assertEqual(self.outline(grid)[1], 0)
        expect(section.locator(".fw_tip")).to_have_text(focused_day.get_attribute("aria-label"))
        expect(section.get_by_role("status")).to_have_text(focused_day.get_attribute("aria-label"))
        page.keyboard.press("ArrowUp")
        expect(section.locator(".fw_cell.on")).to_have_attribute("aria-label", re.compile(r"^Sat 5 Dec: \$"))
        page.keyboard.press("Escape")
        expect(section.locator(".fw_tip")).to_be_hidden()
        expect(section.locator(".fw_cell.on")).to_have_count(0)
        expect(grid).to_be_focused()
        self.assertNotEqual(self.outline(grid)[0], "none")

    def test_the_grid_fills_the_width_with_near_square_days_and_more_weeks_on_a_wide_screen(self):
        counts = {}
        for width, height in WIDTHS:
            with self.subTest(width=width):
                page, section = self.open("fixed-weeks", width, height)
                self.assert_no_sideways(page, width)
                screen, grid = section.locator(".fw_screen").bounding_box(), section.locator(".fw_grid").bounding_box()
                self.assertAlmostEqual(grid["width"], screen["width"] - 32, delta=1)
                cells = section.locator(".fw_cell").evaluate_all("cells => cells.map(c => { const r = c.getBoundingClientRect(); return [r.width, r.height]; })")
                counts[width] = self.weeks(section)
                self.assertEqual(len(cells), 7 * counts[width])
                for cell_width, cell_height in cells[:1]:
                    self.assertAlmostEqual(cell_width, cell_height, delta=1)
                if width <= 390:
                    self.assertEqual(counts[width], 12)
                else:
                    self.assertGreaterEqual(cells[0][0], 20)
                    self.assertLessEqual(cells[0][0], 30)
                record_measurement("day-grid-fixed-weeks", width, height, "fixed-weeks", "weeks", counts[width])
        self.assertEqual(counts[320], 12)
        self.assertEqual(counts[390], 12)
        self.assertLess(counts[390], counts[820])
        self.assertLess(counts[820], counts[1280])
        self.assertGreaterEqual(counts[1280], 40)
        self.assertEqual(counts[1600], 52)

    def test_a_resize_changes_the_number_of_weeks(self):
        page, section = self.open("fixed-weeks", 390, 844)
        self.assertEqual(self.weeks(section), 12)
        page.set_viewport_size({"width": 1280, "height": 800})
        page.wait_for_function("() => document.querySelectorAll('section[data-state=\"fixed-weeks\"] .fw_cell').length >= 7 * 40")
        self.assertGreaterEqual(self.weeks(section), 40)
        self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), 1280)

    def test_a_resize_that_removes_the_tapped_day_clears_its_ring_and_hint(self):
        page, section = self.open("fixed-weeks", 1280, 800, has_touch=True, is_mobile=True)
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        day = section.locator('.fw_cell[data-d="0"][data-age="20"]')
        day.tap()
        expect(section.locator(".fw_cell.on")).to_have_attribute("aria-label", day.get_attribute("aria-label"))
        expect(section.locator(".fw_tip")).to_be_visible()
        page.set_viewport_size({"width": 390, "height": 844})
        page.wait_for_function("() => { const s = document.querySelector('section[data-state=\"fixed-weeks\"]'); return s && s.querySelectorAll('.fw_cell').length === 7 * 12; }")
        self.assertEqual(self.weeks(section), 12)
        expect(section.locator(".fw_cell.on")).to_have_count(0)
        expect(section.locator(".fw_tip")).to_be_hidden()
        self.assertEqual(errors, [])
        self.assert_no_sideways(page, 390)

    def test_a_resize_keeps_keyboard_focus_the_ring_and_the_hint_on_the_same_day(self):
        page, section = self.open("fixed-weeks", 390, 844)
        grid = section.locator(".fw_grid")
        page.mouse.click(1, 1)
        page.keyboard.press("Tab")
        expect(grid).to_be_focused()
        page.keyboard.press("ArrowLeft")
        ring = section.locator(".fw_cell.on")
        label = ring.get_attribute("aria-label")
        expect(ring).to_have_count(1)
        tip = section.locator(".fw_tip")
        expect(tip).to_have_text(label)
        page.set_viewport_size({"width": 1280, "height": 800})
        page.wait_for_function("() => document.querySelectorAll('section[data-state=\"fixed-weeks\"] .fw_cell').length >= 7 * 40")
        grid = section.locator(".fw_grid")
        expect(grid).to_be_focused()
        expect(section.locator(".fw_cell.on")).to_have_count(1)
        expect(section.locator(".fw_cell.on")).to_have_attribute("aria-label", label)
        expect(tip).to_be_visible()
        expect(tip).to_have_text(label)
        page.keyboard.press("ArrowUp")
        expect(section.locator(".fw_cell.on")).to_have_attribute("aria-label", re.compile(r"^Sat 5 Dec: \$"))
        expect(section.locator(".fw_tip")).to_be_visible()

    def test_weekdays_follow_monday_to_sunday_and_all_axis_text_is_at_least_12_px(self):
        days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        for width, height in WIDTHS:
            for state in STATES:
                with self.subTest(width=width, state=state):
                    _, section = self.open(state, width, height)
                    expect(section.locator(".fw_day")).to_have_text(days)
                    sizes = section.locator(".fw_day, .fw_date").evaluate_all(
                        "els => els.map(el => parseFloat(getComputedStyle(el).fontSize))"
                    )
                    self.assertGreaterEqual(len(sizes), 7)
                    self.assertTrue(all(size >= 12 for size in sizes), sizes)

    def test_the_axis_has_even_date_labels_that_never_overlap(self):
        for width, height in WIDTHS:
            with self.subTest(width=width):
                page, section = self.open("fixed-weeks", width, height)
                weeks = self.weeks(section)
                labels = section.locator(".fw_date").evaluate_all("""els => els.map(el => {
                    const r = el.getBoundingClientRect(); return [el.textContent.trim(), r.left, r.right, r.top];
                })""")
                grid = section.locator(".fw_grid").bounding_box()
                self.assertEqual(len(labels), -(-weeks // 4))
                self.assertGreaterEqual(len(labels), 3)
                self.assertEqual(labels[-1][0], "30 Nov")
                ordered = sorted(labels, key=lambda label: label[1])
                for first, second in zip(ordered, ordered[1:]):
                    self.assertLessEqual(first[2] + 4, second[1], f"{first[0]} touches {second[0]}")
                for _, left, right, _ in labels:
                    self.assertGreaterEqual(left, grid["x"] - 1)
                    self.assertLessEqual(right, grid["x"] + grid["width"] + 1)
                columns = section.locator(".fw_date").evaluate_all("els => els.map(el => Number(el.style.gridColumnStart))")
                steps = {b - a for a, b in zip(sorted(columns), sorted(columns)[1:])}
                self.assertEqual(steps, {4})

    def test_fixed_weeks_narrow_keeps_a_390_px_column_at_a_wide_viewport(self):
        page, section = self.open("fixed-weeks-narrow", 1280, 800)
        screen = section.locator(".fw_screen")
        expect(screen).to_have_class(re.compile(r"\bnarrow\b"))
        self.assertAlmostEqual(screen.bounding_box()["width"], 390, delta=1)
        self.assertEqual(self.weeks(section), 12)
        self.assert_no_sideways(page, 1280)

    def test_empty_loading_and_error_keep_the_grid_and_centre_their_message(self):
        for width, height in WIDTHS:
            with self.subTest(width=width):
                _, base = self.open("fixed-weeks", width, height)
                grid = base.locator(".fw_grid").bounding_box()
                for state, name in (("fixed-weeks-empty", "No spending yet"), ("fixed-weeks-loading", "Loading spending"),
                                    ("fixed-weeks-error", "Could not load")):
                    page, section = self.open(state, width, height)
                    self.assert_no_sideways(page, width)
                    ghost = section.locator(".fw_grid").bounding_box()
                    for key in ("x", "y", "width", "height"):
                        self.assertAlmostEqual(ghost[key], grid[key], delta=1.5, msg=f"{state} {key}")
                    expect(section.locator(".fw_cell")).to_have_count(7 * self.weeks(base))
                    expect(section.locator("[role=img]")).to_have_count(0)
                    expect(section.locator(".fw_none")).to_have_count(0)
                    if state == "fixed-weeks-loading":
                        expect(section.get_by_role("status", name=name)).to_be_visible()
                        expect(section.locator(".fw_over")).to_have_count(0)
                        continue
                    plate = section.locator(".fw_over").bounding_box()
                    self.assertAlmostEqual(plate["x"] + plate["width"] / 2, ghost["x"] + ghost["width"] / 2, delta=1.5)
                    self.assertAlmostEqual(plate["y"] + plate["height"] / 2, ghost["y"] + ghost["height"] / 2, delta=1.5)
                    self.assertGreaterEqual(plate["x"], ghost["x"])
                    self.assertLessEqual(plate["x"] + plate["width"], ghost["x"] + ghost["width"])
                    self.assertLessEqual(plate["height"], ghost["height"])
                    text = section.get_by_text(name, exact=True).bounding_box()
                    button = section.get_by_role("button").bounding_box()
                    self.assertAlmostEqual(text["x"] + text["width"] / 2, button["x"] + button["width"] / 2, delta=1.5)
                    self.assertGreater(button["y"], text["y"] + text["height"])
                    if state == "fixed-weeks-error":
                        expect(section.get_by_role("alert")).to_contain_text(name)
                        self.assertIn("soft", section.get_by_role("button", name="Try again").get_attribute("class"))
                    else:
                        expect(section.get_by_role("button", name="Add transaction")).to_be_visible()
        for state, button in (("fixed-weeks-error", "Try again"), ("fixed-weeks-empty", "Add transaction")):
            page, section = self.open(state)
            section.get_by_role("button", name=button).click()
            expect(section.get_by_role("status", name="Loading spending")).to_be_focused()
            expect(section.get_by_role("group", name=grid_name(12))).to_be_focused(timeout=4000)

    def test_fixed_weeks_tooltip_and_focus_states(self):
        page, section = self.open("fixed-weeks-tooltip")
        tip = section.locator(".fw_tip")
        expect(tip).to_have_text(re.compile(r"^Sun 6 Dec: \$"))
        expect(section.locator(".fw_cell.on")).to_have_attribute("aria-label", re.compile(r"^Sun 6 Dec: \$"))
        box, tip_box = section.locator("[data-box]").bounding_box(), tip.bounding_box()
        self.assertGreaterEqual(tip_box["x"], box["x"] - 1)
        self.assertLessEqual(tip_box["x"] + tip_box["width"], box["x"] + box["width"] + 1)
        page, section = self.open("fixed-weeks-focus")
        expect(section.get_by_role("group", name=grid_name(12))).to_be_focused()
        day = section.locator(".fw_cell.on")
        expect(day).to_have_attribute("aria-label", re.compile(r"^Sun 6 Dec: \$"))
        self.assertNotEqual(day.evaluate("el => getComputedStyle(el).boxShadow"), "none")
        expect(section.locator(".fw_tip")).to_be_visible()

    def test_design_evidence_at_three_sizes(self):
        for width, height in SIZES:
            for state in STATES:
                with self.subTest(width=width, state=state):
                    page, section = self.open(state, width, height)
                    assert_design(
                        self, page, "day-grid-fixed-weeks", state, width, height,
                        graphics=[{"name": "day cell", "selector": ".fw_cell[role=img]", "prop": "background"}],
                    )
                    if os.environ.get("EVIDENCE_DIR") and state == "fixed-weeks":
                        full_ink = section.locator(".fw_cell.l3").nth(section.locator(".fw_cell.l3").count() // 2)
                        full_ink.scroll_into_view_if_needed()
                        full_ink.hover()
                        expect(full_ink).to_have_class(re.compile(r"\bon\b"))
                        capture_state_picture(page, "day-grid-fixed-weeks", "pointer-full-ink", width, height)
                        page.mouse.move(0, 0)
                        capture_hover_pressed(page, section.locator(".fw_cell").nth(40), "day-grid-fixed-weeks", "cell", width, height)
                        if width == 390:
                            tap_page, tap_section = self.open("fixed-weeks", width, height, has_touch=True, is_mobile=True)
                            tap_day = tap_section.locator(".fw_cell.l3").nth(tap_section.locator(".fw_cell.l3").count() // 2)
                            tap_day.tap()
                            expect(tap_section.locator(".fw_cell.on")).to_have_count(1)
                            capture_state_picture(tap_page, "day-grid-fixed-weeks", "tap-full-ink", width, height)
                    if os.environ.get("EVIDENCE_DIR") and state == "fixed-weeks-empty":
                        capture_hover_pressed(page, section.get_by_role("button", name="Add transaction"), "day-grid-fixed-weeks", "add-transaction", width, height)
                    if os.environ.get("EVIDENCE_DIR") and state == "fixed-weeks-error":
                        capture_hover_pressed(page, section.get_by_role("button", name="Try again"), "day-grid-fixed-weeks", "try-again", width, height)


if __name__ == "__main__":
    unittest.main()
