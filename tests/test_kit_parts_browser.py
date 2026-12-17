import os
import pathlib
import unittest

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None

ROOT = pathlib.Path(__file__).parents[1]
TABLE_VIEWPORTS = ((390, 844), (844, 390))


class KitMotionTest(unittest.TestCase):
    def test_table_cells_share_the_first_text_baseline(self):
        if sync_playwright is None:
            if os.environ.get("REQUIRE_BROWSER_TESTS") == "1":
                self.fail("Playwright is required")
            self.skipTest("Playwright is not installed")
        pages = (
            ("templates/data/list-table/sketch.html", "Sales database", None),
            ("patterns/settings/members-list/sketch.html", "Open Sam Reyes", "sam@example.com"),
            ("patterns/data/record-table/sketch.html", "Main account", "Checking ••4821"),
        )
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch()
            try:
                for width, height in TABLE_VIEWPORTS:
                    page = browser.new_page(
                        viewport={"width": width, "height": height},
                        reduced_motion="reduce", timezone_id="UTC",
                    )
                    for path, link, second_line in pages:
                        with self.subTest(width=width, page=path):
                            page.goto((ROOT / path).as_uri())
                            page.evaluate("document.fonts.ready")
                            self.assertGreaterEqual(page.get_by_role("link", name=link, exact=True).bounding_box()["height"], 44)
                            if second_line:
                                self.assertTrue(page.get_by_role("table").get_by_text(second_line, exact=True).is_visible())
                            rows = page.get_by_role("table").get_by_role("row").filter(
                                has=page.locator("td")
                            ).evaluate_all('''rows => rows.map(row => [...row.cells].map(cell => {
                                const box = cell.getBoundingClientRect();
                                const walker = document.createTreeWalker(cell, NodeFilter.SHOW_TEXT);
                                let node;
                                while ((node = walker.nextNode())) {
                                    if (!node.textContent.trim() || node.parentElement.closest(
                                        '[aria-hidden="true"], .sketch-avatar, .sketch-placeholder'
                                    )) continue;
                                    const range = document.createRange();
                                    range.selectNodeContents(node);
                                    const text = range.getClientRects()[0];
                                    if (text?.width && text.height) return {
                                        top: box.top, bottom: box.bottom, line: text.top,
                                        text: node.textContent.trim(),
                                    };
                                }
                            }).filter(Boolean))''')
                            self.assertTrue(rows)
                            for row in rows:
                                for index, cell in enumerate(row):
                                    for other in row[index + 1:]:
                                        if min(cell["bottom"], other["bottom"]) > max(cell["top"], other["top"]):
                                            self.assertLessEqual(abs(cell["line"] - other["line"]), 2, row)
                            self.assertFalse(page.evaluate("document.documentElement.scrollWidth > innerWidth"))
                    for path in (
                        "patterns/analytics/usage-overview/sketch.html",
                        "patterns/data/document-library/sketch.html",
                        "patterns/data/record-table/sketch-recipients.html",
                        "patterns/data/record-table/sketch.html",
                        "patterns/data/table-cell-edit/sketch.html",
                        "patterns/settings/sign-in-methods/sketch.html",
                    ):
                        with self.subTest(width=width, controls=path):
                            page.goto((ROOT / path).as_uri())
                            page.evaluate("document.fonts.ready")
                            offsets = page.get_by_role("table").locator("td").locator("button, a").evaluate_all('''controls => controls.flatMap(control => {
                                const box = control.getBoundingClientRect();
                                if (!box.width || !box.height) return [];
                                const measurements = [];
                                if (Math.abs(box.height - 44) < 0.1) {
                                    const walker = document.createTreeWalker(control, NodeFilter.SHOW_TEXT);
                                    const rects = [];
                                    let node;
                                    while ((node = walker.nextNode())) {
                                        if (!node.textContent.trim() || node.parentElement.closest(
                                            'svg, [aria-hidden="true"], .sketch-tooltip, .sketch-disc'
                                        )) continue;
                                        const range = document.createRange();
                                        range.selectNodeContents(node);
                                        rects.push(...[...range.getClientRects()].filter(r => r.width && r.height));
                                    }
                                    if (rects.length) measurements.push({
                                        name: control.textContent.trim(), kind: 'label',
                                        offset: (Math.min(...rects.map(r => r.top)) + Math.max(...rects.map(r => r.bottom)) - box.top - box.bottom) / 2,
                                    });
                                }
                                return measurements.concat([...control.querySelectorAll('svg, img')].flatMap(icon => {
                                    const rect = icon.getBoundingClientRect();
                                    return rect.width && rect.height ? [{
                                        name: control.getAttribute('aria-label') || control.textContent.trim(),
                                        offset: (rect.top + rect.bottom - box.top - box.bottom) / 2,
                                    }] : [];
                                }));
                            })''')
                            self.assertTrue(offsets)
                            for icon in offsets:
                                self.assertLessEqual(abs(icon["offset"]), 1, icon)
                            if path.endswith("usage-overview/sketch.html") and width == 390:
                                row = page.get_by_role("row").filter(has=page.get_by_role(
                                    "button", name="Cash back deposited", exact=True,
                                )).first
                                self.assertLessEqual(row.bounding_box()["height"], 108)
                            if path.endswith("sign-in-methods/sketch.html") and width == 390:
                                row = page.get_by_role("row").filter(has=page.get_by_role(
                                    "button", name="About the code app", exact=True,
                                ))
                                self.assertLessEqual(row.bounding_box()["height"], 135)
                            if path.endswith("document-library/sketch.html") and width == 390:
                                row = page.get_by_role("row").filter(has=page.get_by_role(
                                    "button", name="Actions for May 2026, Main account ··42", exact=True,
                                ))
                                self.assertLessEqual(row.bounding_box()["height"], 80)
                            if path.endswith("sketch-recipients.html") and width >= 720:
                                row = page.get_by_role("row").filter(has=page.get_by_role(
                                    "link", name="Lena Ortiz", exact=True,
                                ))
                                self.assertLessEqual(row.bounding_box()["height"], 69)
                            if path.endswith("table-cell-edit/sketch.html") and width >= 720:
                                rows = page.get_by_role("table").get_by_role("row").filter(has=page.locator("td"))
                                for row_height in rows.evaluate_all("rows => rows.map(row => row.getBoundingClientRect().height)"):
                                    self.assertLessEqual(row_height, 65.25)
                    page.close()
            finally:
                browser.close()

    def test_media_and_choice_motion_obey_preference(self):
        if sync_playwright is None:
            if os.environ.get("REQUIRE_BROWSER_TESTS") == "1":
                self.fail("Playwright is required")
            self.skipTest("Playwright is not installed")
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch()
            try:
                for width, height in ((390, 844), (844, 390)):
                    for motion in ("reduce", "no-preference"):
                        with self.subTest(width=width, motion=motion):
                            page = browser.new_page(
                                viewport={"width": width, "height": height},
                                reduced_motion=motion, timezone_id="UTC",
                            )
                            page.goto((ROOT / "patterns/data/new-item/sketch.html").as_uri())
                            state = page.evaluate('''() => {
                                const media = document.createElement('div');
                                media.className = 'sketch-media';
                                media.dataset.playing = '';
                                media.style.setProperty('--run-time', '10s');
                                document.body.append(media);
                                const card = document.createElement('div');
                                card.className = 'sketch-choice-card';
                                card.innerHTML = '<label><input type="radio"><small>Choice</small></label>';
                                document.body.append(card);
                                return [getComputedStyle(media, '::after').animationName,
                                    getComputedStyle(card).transitionDuration,
                                    getComputedStyle(card.querySelector('small')).transitionDuration];
                            }''')
                            expected = ["none", "0s", "0s"] if motion == "reduce" else ["run_line", "0.1s, 0.1s", "0.1s"]
                            self.assertEqual(state, expected)
                            page.close()
            finally:
                browser.close()

    def test_record_variants_keep_their_original_styles(self):
        if sync_playwright is None:
            if os.environ.get("REQUIRE_BROWSER_TESTS") == "1":
                self.fail("Playwright is required")
            self.skipTest("Playwright is not installed")
        cases = (
            ("data/list-with-pane", ".cp_actions .sketch-button.quiet", "paddingLeft", "8px"),
            ("communication/assistant", ".assistant_field > .sketch-input", "paddingLeft", "12px"),
            ("docs/api-code-examples", ".sketch-dot", "backgroundColor", "rgb(27, 27, 25)"),
            ("docs/api-endpoint-reference", ".sketch-dot", "backgroundColor", "rgb(27, 27, 25)"),
            ("navigation/action-menu", '[data-sketch-toast="Freeze (sample)"]', "backgroundColor", "rgb(27, 27, 25)"),
            ("onboarding/team-setup-steps", ".sketch-input-group", "color", "color(srgb 0.105882 0.105882 0.0980392 / 0.68)"),
        )
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch()
            try:
                for width, height in ((390, 844), (844, 390)):
                    for record, selector, property_, expected in cases:
                        with self.subTest(width=width, record=record):
                            page = browser.new_page(
                                viewport={"width": width, "height": height},
                                reduced_motion="reduce", timezone_id="UTC",
                            )
                            filename = "sketch-in-pane.html" if record == "navigation/action-menu" else "sketch.html"
                            page.goto((ROOT / "patterns" / record / filename).as_uri())
                            value = page.locator(selector).first.evaluate("(e, property) => getComputedStyle(e)[property]", property_)
                            self.assertEqual(value, expected)
                            page.close()
            finally:
                browser.close()
