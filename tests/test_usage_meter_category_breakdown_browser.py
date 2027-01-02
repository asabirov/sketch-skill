import base64
import math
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
from design_evidence import assert_design, capture_hover_pressed

ROOT = pathlib.Path(__file__).parents[1]
SKETCH_PATH = ROOT / "patterns" / "analytics" / "usage-meter" / "sketch-category-breakdown.html"
SKETCH = SKETCH_PATH.as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"
SIZES = {390: 844, 820: 1180, 1280: 800}
STATES = re.findall(r'data-state="([^"]+)"', SKETCH_PATH.read_text(encoding="utf-8"))
EXPECTED_STATES = [
    "category-breakdown",
    "category-breakdown-near-limit",
    "category-breakdown-over-limit",
    "category-breakdown-selected",
    "category-breakdown-larger-limit",
    "category-breakdown-empty",
    "category-breakdown-error",
    "category-breakdown-loading",
    "category-breakdown-long-values",
    "category-breakdown-narrow",
    "category-breakdown-focus",
]

INK_CENTERS = """async ({b64, top, regions}) => {
    const img = new Image();
    img.src = 'data:image/png;base64,' + b64;
    await img.decode();
    const canvas = document.createElement('canvas');
    canvas.width = img.width; canvas.height = img.height;
    const ctx = canvas.getContext('2d');
    ctx.drawImage(img, 0, 0);
    const data = ctx.getImageData(0, 0, img.width, img.height).data;
    const center = (x0, x1) => {
        const rows = [];
        const first = Math.max(0, Math.floor(x0));
        const last = Math.min(img.width, Math.ceil(x1));
        for (let y = 0; y < img.height; y++) {
            for (let x = first; x < last; x++) {
                const i = (y * img.width + x) * 4;
                const lum = 0.2126 * data[i] + 0.7152 * data[i + 1] + 0.0722 * data[i + 2];
                if (lum < 170) { rows.push(y); break; }
            }
        }
        return rows.length ? top + (rows[0] + rows[rows.length - 1]) / 2 : null;
    };
    const out = {};
    for (const [name, range] of Object.entries(regions)) out[name] = center(range[0], range[1]);
    return out;
}"""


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

    def plan_shape(self, section):
        return section.evaluate("""section => {
            const select = section.querySelector('[data-plan]');
            const s = getComputedStyle(select);
            return {
                background: s.backgroundColor,
                border: s.borderTopWidth,
                radius: s.borderRadius,
                height: Math.round(select.getBoundingClientRect().height),
            };
        }""")

    def visible_outline_count(self, section):
        return section.evaluate("""section => [...section.querySelectorAll('*')].filter(el => {
            const s = getComputedStyle(el);
            return s.outlineStyle !== 'none' && parseFloat(s.outlineWidth) > 0;
        }).length""")

    def ink_centers(self, page, select_box, label_box):
        left = math.floor(min(select_box["x"], label_box["x"]))
        top = math.floor(min(select_box["y"], label_box["y"]))
        right = math.ceil(max(select_box["x"] + select_box["width"], label_box["x"] + label_box["width"]))
        bottom = math.ceil(max(select_box["y"] + select_box["height"], label_box["y"] + label_box["height"]))
        png = page.screenshot(clip={"x": left, "y": top, "width": right - left, "height": bottom - top})
        regions = {
            "value": [select_box["x"] - left, select_box["x"] + select_box["width"] - 30 - left],
            "arrow": [select_box["x"] + select_box["width"] - 30 - left, select_box["x"] + select_box["width"] - left],
            "label": [label_box["x"] - left, label_box["x"] + label_box["width"] - left],
        }
        centers = page.evaluate(INK_CENTERS, {"b64": base64.b64encode(png).decode(), "top": top, "regions": regions})
        for edge, center in centers.items():
            self.assertIsNotNone(center, edge)
        return centers

    def disabled_select_contrast(self, section):
        return section.evaluate(r"""section => {
            const el = section.querySelector('[data-plan]');
            const s = getComputedStyle(el);
            const parse = value => {
                let m = value.match(/^rgba?\(([^)]+)\)$/);
                if (m) {
                    const p = m[1].split(/[ ,\/]+/).filter(Boolean);
                    return [...p.slice(0, 3).map(Number), p.length > 3 ? Number(p[3]) : 1];
                }
                m = value.match(/^color\(srgb\s+([^)]+)\)$/);
                if (!m) throw new Error('color ' + value);
                const p = m[1].split(/[ \/]+/).filter(Boolean);
                return [...p.slice(0, 3).map(v => Number(v) * 255), p.length > 3 ? Number(p[3]) : 1];
            };
            const blend = (fg, bg) => {
                const a = fg[3] + bg[3] * (1 - fg[3]);
                if (!a) return [0, 0, 0, 0];
                return [
                    (fg[0] * fg[3] + bg[0] * bg[3] * (1 - fg[3])) / a,
                    (fg[1] * fg[3] + bg[1] * bg[3] * (1 - fg[3])) / a,
                    (fg[2] * fg[3] + bg[2] * bg[3] * (1 - fg[3])) / a,
                    a,
                ];
            };
            const lum = c => {
                const f = v => { v /= 255; return v <= 0.04045 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
                return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]);
            };
            const ratio = (a, b) => {
                const l1 = lum(a), l2 = lum(b);
                return (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
            };
            let parent = parse(getComputedStyle(document.body).backgroundColor);
            for (let a = el.parentElement; a && a !== document.body; a = a.parentElement) {
                const c = parse(getComputedStyle(a).backgroundColor);
                if (c[3] > 0) parent = blend(c, parent);
            }
            const opacity = parseFloat(s.opacity);
            const background = blend(parse(s.backgroundColor), parent);
            const text = blend(parse(s.color), background);
            const shownBg = blend([...background.slice(0, 3), opacity], parent);
            const shownText = blend([...text.slice(0, 3), opacity], parent);
            return {opacity, ratio: ratio(shownText, shownBg), color: s.color, background: s.backgroundColor};
        }""")

    def assert_disabled_plan_contrast(self, section):
        found = self.disabled_select_contrast(section)
        self.assertGreaterEqual(found["ratio"], 4.5, found)
        self.assertEqual(found["opacity"], 1)

    def test_the_file_holds_all_eleven_states_of_the_issue(self):
        self.assertEqual(STATES, EXPECTED_STATES)

    def test_category_breakdown_at_rest_has_the_split_key_and_aligned_controls(self):
        for width, height in SIZES.items():
            with self.subTest(width=width):
                page, section = self.open("category-breakdown", width)
                expect(section.get_by_role("heading", name="Storage")).to_be_visible()
                expect(section.locator("[data-pill]")).to_have_count(0)
                expect(section.locator("[data-num]")).to_have_text("12.4")
                expect(section.locator("[data-unit]")).to_have_text("GB used")
                for category, name, amount in (("d", "Documents", "4.2"), ("p", "Photos", "5.1"), ("b", "Backups", "3.1")):
                    cell = section.locator(f'[data-cat="{category}"]')
                    expect(cell).to_contain_text(name)
                    expect(cell).to_contain_text(amount)
                    expect(cell).to_have_attribute("aria-pressed", "false")
                expect(section.locator("[data-free]")).to_contain_text("Free")
                expect(section.locator("[data-free]")).to_contain_text("2.6")
                expect(section.locator(".um_key > li")).to_have_count(4)
                expect(section.get_by_text("Plan", exact=True)).to_be_visible()
                plan = section.get_by_role("combobox", name="Plan")
                expect(plan).to_be_visible()
                expect(plan).to_have_value("15")
                expect(section.get_by_role("radiogroup")).to_have_count(0)
                expect(section.get_by_role("button", name="Reset")).to_have_count(0)
                expect(section.locator("[data-reset]")).to_have_count(0)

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
                        switchRight: box(section.querySelector('[data-plan]')).right,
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
                for selector in ("[data-add]", "[data-plan]"):
                    self.assertEqual(self.outline(section.locator(selector).first)[0], "none", selector)
                select_style = plan.evaluate("el => { const s = getComputedStyle(el); return {border: parseFloat(s.borderTopWidth), background: s.backgroundColor, page: getComputedStyle(document.body).backgroundColor}; }")
                self.assertEqual(select_style["border"], 0)
                self.assertNotEqual(select_style["background"], "rgba(0, 0, 0, 0)")
                self.assertNotEqual(select_style["background"], select_style["page"])
                self.assertEqual(self.visible_outline_count(section), 0)
                label = section.locator(".um_plan > span")
                select_box, label_box = plan.bounding_box(), label.bounding_box()
                self.assertAlmostEqual(select_box["height"], 44, delta=1)
                box_center = select_box["y"] + select_box["height"] / 2
                for edge, center in self.ink_centers(page, select_box, label_box).items():
                    self.assertAlmostEqual(center, box_center, delta=1.5, msg=edge)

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
                    const pressed = section.querySelector('[data-cat="p"]');
                    const line = getComputedStyle(pressed, '::after');
                    return {
                        parts, chosen, other, line: line.content,
                        background: getComputedStyle(pressed).backgroundColor,
                        page: getComputedStyle(document.body).backgroundColor,
                        underline: getComputedStyle(pressed.querySelector('.um_label')).textDecorationLine,
                    };
                }""")
                self.assertEqual(dimmed["parts"], [0.25, 1, 0.25])
                self.assertNotEqual(dimmed["chosen"], dimmed["other"])
                self.assertEqual(dimmed["line"], "none")
                self.assertEqual(dimmed["underline"], "none")
                self.assertNotEqual(dimmed["background"], dimmed["page"])
                self.assertNotEqual(dimmed["background"], "rgba(0, 0, 0, 0)")

                photos.click()
                expect(photos).to_have_attribute("aria-pressed", "false")
                expect(section.locator("[data-num]")).to_have_text("12.4")
                expect(section.locator("[data-unit]")).to_have_text("GB used")
                self.assertEqual(section.locator(".um_seg").evaluate_all("parts => parts.map(part => parseFloat(getComputedStyle(part).opacity))"), [1, 1, 1])
                page.mouse.move(0, 0)
                self.assertEqual(photos.evaluate("el => getComputedStyle(el).backgroundColor"), "rgba(0, 0, 0, 0)")

                section.get_by_role("button", name="Add files").click()
                expect(section.locator("[data-num]")).to_have_text("14.8")
                expect(section.locator("[data-pill]")).to_have_text("Almost full")
                section.get_by_role("button", name="Add files").click()
                expect(section.locator("[data-num]")).to_have_text("16.4")
                expect(section.locator("[data-unit]")).to_have_text("GB used")
                expect(section.locator("[data-pill]")).to_have_count(0)
                expect(section.get_by_role("button", name="Reset")).to_have_count(0)

    def test_last_add_files_step_has_the_note_and_no_reset(self):
        page, section = self.open("category-breakdown")
        add = section.get_by_role("button", name="Add files")
        for _ in range(4):
            add.click()
        expect(section.locator("[data-note]")).to_have_text("All sample files added")
        expect(add).to_be_disabled()
        expect(section.locator("[data-num]")).to_have_text("19.6")
        expect(section.locator("[data-unit]")).to_have_text("GB used")
        expect(section.locator("[data-pill]")).to_have_count(0)
        expect(section.get_by_role("button", name="Reset")).to_have_count(0)

    def test_near_limit_badge_and_over_limit_header_without_a_badge(self):
        for width in SIZES:
            with self.subTest(width=width):
                page, section = self.open("category-breakdown-near-limit", width)
                expect(section.locator("[data-num]")).to_have_text("14.8")
                pill = section.locator("[data-pill]")
                expect(pill).to_have_text("Almost full")
                expect(pill.locator("[data-icon], svg")).to_have_count(0)
                expect(section.get_by_role("button", name="Add files").locator("[data-icon], svg")).to_have_count(0)
                expect(section.locator("[data-free]")).to_contain_text("0.2")
                frame = pill.evaluate("""el => {
                    const s = getComputedStyle(el);
                    return {border: parseFloat(s.borderTopWidth), gap: s.gap, bg: s.backgroundColor, page: getComputedStyle(document.body).backgroundColor};
                }""")
                self.assertEqual(frame["border"], 0)
                self.assertEqual(frame["gap"], "6px")
                self.assertNotEqual(frame["bg"], frame["page"])
                self.assertNotEqual(frame["bg"], "rgba(0, 0, 0, 0)")
                section.get_by_role("button", name="Add files").click()
                expect(section.locator("[data-num]")).to_have_text("16.4")
                expect(section.locator("[data-unit]")).to_have_text("GB used")
                expect(section.locator("[data-pill]")).to_have_count(0)
                expect(section.locator(".um_limit")).to_be_visible()

                page, section = self.open("category-breakdown-over-limit", width)
                expect(section.locator("[data-num]")).to_have_text("16.4")
                expect(section.locator("[data-unit]")).to_have_text("GB used")
                expect(section.locator("[data-pill]")).to_have_count(0)
                expect(section.locator("[data-free]")).to_contain_text("Over by")
                expect(section.locator("[data-free]")).not_to_contain_text("Over limit")
                expect(section.locator("[data-free]")).to_contain_text("1.4")
                expect(section.locator("[data-free] [data-icon], [data-free] svg")).to_have_count(0)
                scaled = section.evaluate("""section => {
                    const bar = section.querySelector('[data-bar]').getBoundingClientRect();
                    const limit = section.querySelector('.um_limit').getBoundingClientRect();
                    return {
                        used: [...section.querySelectorAll('.um_seg')].reduce((sum, seg) => sum + seg.getBoundingClientRect().width, 0),
                        bar: bar.width,
                        limit: limit.left + limit.width / 2 - bar.left,
                    };
                }""")
                self.assertAlmostEqual(scaled["used"], scaled["bar"], delta=2)
                self.assertAlmostEqual(scaled["limit"], scaled["bar"] * 15 / 16.4, delta=2)

                plan = section.get_by_role("combobox", name="Plan")
                expect(plan).to_have_value("15")
                plan.select_option("50")
                expect(plan).to_have_value("50")
                expect(section.locator("[data-pill]")).to_have_count(0)
                expect(section.locator("[data-num]")).to_have_text("16.4")
                expect(section.locator("[data-unit]")).to_have_text("GB used")
                expect(section.locator("[data-free]")).to_contain_text("33.6")
                expect(section.locator(".um_limit")).to_be_hidden()
                larger = section.locator(".um_seg").evaluate_all("parts => parts.reduce((sum, part) => sum + part.getBoundingClientRect().width, 0)")
                bar_width = section.locator("[data-bar]").evaluate("bar => bar.getBoundingClientRect().width")
                self.assertAlmostEqual(larger, bar_width * 16.4 / 50, delta=2)
                plan.select_option("15")
                expect(plan).to_have_value("15")
                expect(section.locator("[data-unit]")).to_have_text("GB used")
                expect(section.locator("[data-pill]")).to_have_count(0)

                page, section = self.open("category-breakdown-larger-limit", width)
                expect(section.get_by_role("combobox", name="Plan")).to_have_value("50")
                expect(section.locator("[data-num]")).to_have_text("16.4")
                expect(section.locator("[data-pill]")).to_have_count(0)
                expect(section.locator("[data-unit]")).to_have_text("GB used")
                expect(section.locator("[data-free]")).to_contain_text("33.6")
                expect(section.locator(".um_limit")).to_be_hidden()

    def test_selected_state_uses_a_pale_ground_with_no_underline(self):
        for width in SIZES:
            with self.subTest(width=width):
                page, section = self.open("category-breakdown-selected", width)
                photos = section.locator('[data-cat="p"]')
                expect(photos).to_have_attribute("aria-pressed", "true")
                expect(section.locator("[data-num]")).to_have_text("7.5")
                expect(section.locator("[data-unit]")).to_have_text("GB in Photos, 50% of plan")
                expect(section.locator("[data-free]")).to_contain_text("Over by")
                changed = section.evaluate("""section => {
                    const photos = section.querySelector('[data-cat="p"]');
                    const other = section.querySelector('[data-cat="d"]');
                    const line = getComputedStyle(photos, '::after');
                    return {
                        parts: [...section.querySelectorAll('.um_seg')].map(seg => parseFloat(getComputedStyle(seg).opacity)),
                        marks: [...section.querySelectorAll('.um_swatch')].map(mark => parseFloat(getComputedStyle(mark).opacity)),
                        chosen: getComputedStyle(photos.querySelector('.um_label')).color,
                        other: getComputedStyle(other.querySelector('.um_label')).color,
                        line: line.content,
                        background: getComputedStyle(photos).backgroundColor,
                        page: getComputedStyle(document.body).backgroundColor,
                        underline: getComputedStyle(photos.querySelector('.um_label')).textDecorationLine,
                    };
                }""")
                self.assertEqual(changed["parts"], [0.25, 1, 0.25])
                self.assertEqual(changed["marks"][0], 0.45)
                self.assertEqual(changed["marks"][2], 0.45)
                self.assertNotEqual(changed["chosen"], changed["other"])
                self.assertEqual(changed["line"], "none")
                self.assertEqual(changed["underline"], "none")
                self.assertNotEqual(changed["background"], changed["page"])
                self.assertNotEqual(changed["background"], "rgba(0, 0, 0, 0)")

                photos.click()
                expect(photos).to_have_attribute("aria-pressed", "false")
                expect(section.locator("[data-num]")).to_have_text("16.4")
                expect(section.locator("[data-unit]")).to_have_text("GB used")
                expect(section.locator("[data-pill]")).to_have_count(0)
                self.assertEqual(section.locator(".um_seg").evaluate_all("parts => parts.map(part => parseFloat(getComputedStyle(part).opacity))"), [1, 1, 1])

    def test_empty_state_has_no_key_and_shows_body_text_above_the_action_row(self):
        for width in SIZES:
            with self.subTest(width=width):
                page, section = self.open("category-breakdown-empty", width)
                expect(section.locator("[data-num]")).to_have_text("0.0")
                expect(section.locator("[data-unit]")).to_have_text("GB used")
                expect(section.locator("[data-pill]")).to_have_count(0)
                expect(section.locator(".um_key")).to_have_count(0)
                expect(section.locator("[data-cat]")).to_have_count(0)
                expect(section.locator("[data-free]")).to_have_count(0)
                message = section.locator(".um_body")
                expect(message).to_have_text("No files yet")
                expect(section.locator("[data-note]")).to_have_text("")
                message_box = message.bounding_box()
                foot = section.locator(".um_foot").bounding_box()
                self.assertLessEqual(message_box["y"] + message_box["height"], foot["y"] + 1)
                self.assertAlmostEqual(message_box["x"], section.get_by_role("heading", name="Storage").bounding_box()["x"], delta=1)
                style = message.evaluate("el => { const s = getComputedStyle(el); return {size: s.fontSize, color: s.color, ink: getComputedStyle(el.closest('.um_card').querySelector('h1')).color}; }")
                self.assertEqual(style["size"], "14px")
                self.assertEqual(style["color"], style["ink"])
                empty_parts = section.locator(".um_seg").evaluate_all("parts => parts.map(part => { const s = getComputedStyle(part); return [part.getBoundingClientRect().width, parseFloat(s.borderRightWidth)]; })")
                self.assertEqual(empty_parts, [[0, 0], [0, 0], [0, 0]])

                section.get_by_role("button", name="Add files").click()
                expect(section.locator("[data-num]")).to_have_text("12.4")
                expect(section.locator("[data-pill]")).to_have_count(0)
                expect(section.locator("[data-note]")).to_have_text("")
                expect(section.locator(".um_body")).to_have_count(0)
                expect(section.locator(".um_key > li")).to_have_count(4)
                expect(section.locator('[data-cat="d"]')).to_be_enabled()

    def test_error_state_has_one_line_disabled_controls_and_no_badge(self):
        for width, key in ((390, "Space"), (820, "Enter"), (1280, "Enter")):
            with self.subTest(width=width, key=key):
                page, section = self.open("category-breakdown-error", width)
                expect(section.locator("[data-pill]")).to_have_count(0)
                alert = section.get_by_role("alert")
                expect(alert).to_contain_text("Could not load")
                expect(alert.locator("b")).to_have_text("Could not load")
                expect(alert.locator("p")).to_have_count(0)
                retry = alert.get_by_role("button", name="Try again")
                self.assertIn("soft", retry.get_attribute("class"))
                adding = section.get_by_role("button", name="Add files")
                expect(adding).to_be_disabled()
                plan = section.get_by_role("combobox", name="Plan")
                expect(plan).to_be_disabled()
                expect(plan).to_have_value("15")
                self.assert_disabled_plan_contrast(section)
                _, rest_section = self.open("category-breakdown", width)
                self.assertEqual(self.plan_shape(section), self.plan_shape(rest_section))
                expect(section.get_by_role("button", name="Reset")).to_have_count(0)
                centred = alert.evaluate("""alert => {
                    const box = el => el.getBoundingClientRect();
                    const panel = box(alert), title = box(alert.querySelector('b')), button = box(alert.querySelector('button'));
                    return {
                        panelLeft: panel.left, panelRight: panel.right, panelHeight: panel.height,
                        titleCenter: title.left + title.width / 2,
                        buttonCenter: button.left + button.width / 2,
                        contentCenter: (title.top + button.bottom) / 2,
                        panelCenter: panel.top + panel.height / 2,
                    };
                }""")
                self.assertGreaterEqual(centred["panelHeight"], 210)
                for edge_key in ("titleCenter", "buttonCenter"):
                    self.assertAlmostEqual(centred[edge_key], (centred["panelLeft"] + centred["panelRight"]) / 2, delta=1)
                self.assertAlmostEqual(centred["contentCenter"], centred["panelCenter"], delta=1)
                retry.focus()
                expect(retry).to_be_focused()
                page.keyboard.press(key)
                loading = section.get_by_role("status", name="Loading storage")
                expect(loading).to_be_focused()
                expect(loading.locator(".sketch-skeleton")).to_have_count(3)
                expect(loading).to_have_class(re.compile(r"\bsketch-pulse\b"))
                expect(section.locator("[data-pill]")).to_have_count(0)
                expect(section.get_by_role("button", name="Add files")).to_be_disabled()
                expect(section.get_by_role("combobox", name="Plan")).to_be_disabled()
                expect(section.get_by_role("alert")).to_have_count(0)
                expect(section.get_by_role("button", name="Add files")).to_be_focused(timeout=5000)
                expect(loading).to_have_count(0)
                expect(section.locator("[data-num]")).to_have_text("12.4")
                expect(section.locator("[data-unit]")).to_have_text("GB used")
                expect(section.locator("[data-pill]")).to_have_count(0)

    def test_loading_state_shows_skeleton_shape_with_disabled_controls(self):
        for width in SIZES:
            with self.subTest(width=width):
                page, section = self.open("category-breakdown-loading", width)
                loading = section.get_by_role("status", name="Loading storage")
                expect(loading).to_be_visible()
                expect(loading.locator(".sketch-skeleton")).to_have_count(3)
                expect(loading).to_have_class(re.compile(r"\bsketch-pulse\b"))
                expect(section.locator("[data-pill]")).to_have_count(0)
                expect(section.get_by_role("button", name="Add files")).to_be_disabled()
                plan = section.get_by_role("combobox", name="Plan")
                expect(plan).to_be_disabled()
                expect(plan).to_have_value("15")
                self.assert_disabled_plan_contrast(section)
                _, rest_section = self.open("category-breakdown", width)
                self.assertEqual(self.plan_shape(section), self.plan_shape(rest_section))
                self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), width)

    def test_long_values_state_wraps_names_and_does_not_scroll_sideways(self):
        for width in SIZES:
            with self.subTest(width=width):
                page, section = self.open("category-breakdown-long-values", width)
                expect(section.locator("[data-num]")).to_have_text("1,024.5")
                expect(section.locator("[data-unit]")).to_have_text("GB used")
                expect(section.locator("[data-pill]")).to_have_count(0)
                expect(section.locator(".um_seg")).to_have_count(5)
                expect(section.locator(".um_key > li")).to_have_count(6)
                expect(section.locator('[data-cat="d"]')).to_contain_text("Documents and archives")
                fits = section.locator(".um_label").evaluate_all("""labels => labels.every(label => {
                    const box = label.getBoundingClientRect();
                    const cell = label.closest('.um_item').getBoundingClientRect();
                    return box.left >= cell.left - 1 && box.right <= cell.right + 1;
                })""")
                self.assertTrue(fits)
                parts = section.evaluate("""section => {
                    const bar = section.querySelector('.um_bar').getBoundingClientRect();
                    return [...section.querySelectorAll('.um_seg')].map(seg => {
                        const box = seg.getBoundingClientRect(), style = getComputedStyle(seg);
                        const inside = box.left >= bar.left - 0.5 && box.right <= bar.right + 0.5;
                        const visible = Math.max(0, Math.min(box.right, bar.right) - Math.max(box.left, bar.left)) - parseFloat(style.borderRightWidth);
                        return {key: seg.dataset.seg, width: box.width, visible, inside};
                    });
                }""")
                self.assertTrue(all(part["inside"] for part in parts), parts)
                scans = next(part for part in parts if part["key"] == "s")
                self.assertGreaterEqual(scans["width"], 3)
                self.assertGreaterEqual(scans["visible"], 0.9)
                self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), width)

    def test_pages_do_not_scroll_sideways_at_320_px(self):
        for state in EXPECTED_STATES:
            with self.subTest(state=state):
                page, _ = self.open(state, 320, 800)
                self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), 320)

    def test_narrow_state_uses_two_key_columns_and_puts_the_plan_select_on_the_right_edge(self):
        for width in SIZES:
            with self.subTest(width=width):
                page, section = self.open("category-breakdown-narrow", width)
                found = section.evaluate("""section => {
                    const card = section.querySelector('.um_card');
                    const key = section.querySelector('.um_key');
                    const switchBox = section.querySelector('[data-plan]');
                    const add = section.querySelector('[data-add]');
                    const plan = section.querySelector('.um_plan');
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
                        planVisible: plan.getBoundingClientRect().width > 0,
                        pageWidth: document.documentElement.scrollWidth,
                    };
                }""")
                self.assertLessEqual(found["cardWidth"], 391)
                self.assertEqual((found["columns"], found["rows"], found["cells"]), (2, 2, 4))
                self.assertAlmostEqual(found["switchRight"], found["cardRight"], delta=1)
                self.assertAlmostEqual(found["switchCenter"], found["addCenter"], delta=1)
                self.assertTrue(found["planVisible"])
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
                expect(section.locator("[data-unit]")).to_have_text("GB used")

                page.keyboard.press("Tab")
                expect(backups).to_be_focused()
                page.keyboard.press("Tab")
                expect(section.get_by_role("button", name="Add files")).to_be_focused()
                page.keyboard.press("Tab")
                plan = section.get_by_role("combobox", name="Plan")
                expect(plan).to_be_focused()
                expect(plan).to_have_value("15")
                self.assertNotEqual(self.outline(plan)[0], "none")
                plan.select_option("50")
                expect(plan).to_be_focused()
                expect(plan).to_have_value("50")
                expect(section.locator("[data-pill]")).to_have_count(0)
                expect(section.locator("[data-unit]")).to_have_text("GB used")
                plan.select_option("15")
                expect(plan).to_be_focused()
                expect(plan).to_have_value("15")
                expect(section.locator("[data-pill]")).to_have_count(0)
                expect(section.locator("[data-unit]")).to_have_text("GB used")

    def test_design_evidence_at_three_sizes(self):
        for width, height in SIZES.items():
            for state in EXPECTED_STATES:
                with self.subTest(width=width, state=state):
                    page, section = self.open(state, width, height)
                    graphics = [{"name": "category part", "selector": ".um_seg.on" if state == "category-breakdown-selected" else ".um_seg", "prop": "background"}]
                    assert_design(
                        self, page, "usage-meter-category-breakdown", state, width, height,
                        graphics=graphics,
                    )
                    if os.environ.get("EVIDENCE_DIR") and state == "category-breakdown":
                        page.reload()
                        wait_for_geist(page)
                        expect(section).to_be_visible()
                        capture_hover_pressed(page, section.get_by_role("button", name="Add files"), "usage-meter-category-breakdown", "add-files", width, height)
                        page.reload()
                        wait_for_geist(page)
                        expect(section).to_be_visible()
                        capture_hover_pressed(page, section.locator('[data-cat="p"]'), "usage-meter-category-breakdown", "category", width, height)
                        page.reload()
                        wait_for_geist(page)
                        expect(section).to_be_visible()
                        capture_hover_pressed(page, section.get_by_role("combobox", name="Plan"), "usage-meter-category-breakdown", "plan", width, height)
                    if os.environ.get("EVIDENCE_DIR") and state == "category-breakdown-error":
                        capture_hover_pressed(page, section.get_by_role("button", name="Try again"), "usage-meter-category-breakdown", "try-again", width, height)


if __name__ == "__main__":
    unittest.main()
