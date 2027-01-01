import os
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parent))

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None

from browser_fonts import GEIST_FONT_FACE, wait_for_geist
from test_image_upload_modal_browser import CLS_OBSERVER, screens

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
                    page.add_init_script(GEIST_FONT_FACE)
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
                            page.add_init_script(GEIST_FONT_FACE)
                            page.goto((ROOT / "patterns/data/new-item/sketch.html").as_uri())
                            wait_for_geist(page)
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
                            expected = ["none", "0s", "0s"] if motion == "reduce" else ["sketch-run-line", "0.1s, 0.1s", "0.1s"]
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
            ("navigation/action-menu", ".pn_actions .sketch-button.quiet", "paddingLeft", "8px"),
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
                            page.add_init_script(GEIST_FONT_FACE)
                            filename = "sketch-in-pane.html" if record == "navigation/action-menu" else "sketch.html"
                            page.goto((ROOT / "patterns" / record / filename).as_uri())
                            wait_for_geist(page)
                            value = page.locator(selector).first.evaluate("(e, property) => getComputedStyle(e)[property]", property_)
                            self.assertEqual(value, expected)
                            page.close()
            finally:
                browser.close()


class KitMotionFixTest(unittest.TestCase):
    """The motion fixes M1 to M4: one switch thumb, one clean reduced motion, one
    finished press and one closed box that stays invisible until it is hidden."""

    def _open(self, motion):
        if sync_playwright is None:
            if os.environ.get("REQUIRE_BROWSER_TESTS") == "1":
                self.fail("Playwright is required")
            self.skipTest("Playwright is not installed")
        playwright = sync_playwright().start()
        browser = playwright.chromium.launch()
        page = browser.new_page(
            viewport={"width": 390, "height": 844},
            reduced_motion=motion, timezone_id="UTC",
        )
        page.add_init_script(GEIST_FONT_FACE)
        page.goto((ROOT / "patterns/data/new-item/sketch.html").as_uri())
        wait_for_geist(page)
        return playwright, browser, page

    def test_switch_thumb_moves_only_with_motion(self):
        for motion in ("reduce", "no-preference"):
            with self.subTest(motion=motion):
                playwright, browser, page = self._open(motion)
                try:
                    duration = page.evaluate('''() => {
                        const label = document.createElement('label');
                        label.className = 'sketch-switch';
                        label.innerHTML = '<input type="checkbox">';
                        document.body.append(label);
                        return getComputedStyle(label.querySelector('input'), '::before').transitionDuration;
                    }''')
                    self.assertEqual(duration, "0s" if motion == "reduce" else "0.1s")
                finally:
                    page.close(); browser.close(); playwright.stop()

    def test_an_exit_then_open_clears_the_stale_style(self):
        for motion in ("reduce", "no-preference"):
            for name in ("dismiss", "move-out"):
                with self.subTest(motion=motion, name=name):
                    playwright, browser, page = self._open(motion)
                    try:
                        state = page.evaluate('''async (name) => {
                            const div = document.createElement('div');
                            div.textContent = 'sample';
                            document.body.append(div);
                            div.style.opacity = '0.5';
                            div.style.translate = '10px 20px';
                            div.style.transform = 'translateY(5px)';
                            await sketch.motion(div, name);
                            await sketch.motion(div, 'open');
                            return [div.style.opacity, div.style.translate, div.style.transform,
                                getComputedStyle(div).opacity];
                        }''', name)
                        self.assertEqual(state[:3], ["", "", ""])
                        self.assertEqual(state[3], "1")
                    finally:
                        page.close(); browser.close(); playwright.stop()

    def test_a_finished_press_leaves_no_animation(self):
        for motion in ("reduce", "no-preference"):
            with self.subTest(motion=motion):
                playwright, browser, page = self._open(motion)
                try:
                    state = page.evaluate('''async () => {
                        const div = document.createElement('div');
                        document.body.append(div);
                        await sketch.motion(div, 'push');
                        const running = div.getAnimations().length;
                        div.style.transform = 'translateY(5px)';
                        const transform = getComputedStyle(div).transform;
                        return [running, transform];
                    }''')
                    self.assertEqual(state[0], 0)
                    self.assertNotEqual(state[1], "matrix(1, 0, 0, 1, 0, 0)")
                finally:
                    page.close(); browser.close(); playwright.stop()

    def test_a_closed_box_stays_invisible_until_hidden(self):
        for motion in ("reduce", "no-preference"):
            with self.subTest(motion=motion):
                playwright, browser, page = self._open(motion)
                try:
                    state = page.evaluate('''async () => {
                        const div = document.createElement('div');
                        div.textContent = 'sample';
                        document.body.append(div);
                        await sketch.motion(div, 'close');
                        const box = div.getBoundingClientRect();
                        const invisible = [getComputedStyle(div).opacity, box.width > 0 || box.height > 0];
                        div.hidden = true;
                        const gone = div.getBoundingClientRect();
                        return [invisible, div.checkVisibility(), gone.width === 0 && gone.height === 0];
                    }''')
                    self.assertEqual(state[0], ["0", True])
                    self.assertFalse(state[1])
                    self.assertTrue(state[2])
                finally:
                    page.close(); browser.close(); playwright.stop()


class KitErrorAndPictureTest(unittest.TestCase):
    def test_picture_choice_label_fills_card_and_previews_match(self):
        if sync_playwright is None:
            if os.environ.get("REQUIRE_BROWSER_TESTS") == "1":
                self.fail("Playwright is required")
            self.skipTest("Playwright is not installed")
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch()
            try:
                for width, height in ((390, 844), (1440, 900)):
                    for path in (
                        "templates/settings/theme-picker/sketch.html",
                        "templates/settings/icon-grid/sketch.html",
                    ):
                        with self.subTest(width=width, page=path):
                            page = browser.new_page(
                                viewport={"width": width, "height": height},
                                reduced_motion="reduce", timezone_id="UTC",
                            )
                            page.add_init_script(GEIST_FONT_FACE)
                            page.goto((ROOT / path).as_uri())
                            wait_for_geist(page)
                            cards = page.evaluate('''() => [...document.querySelectorAll('.sketch-choice-card.picture')].map(card => {
                                const label = card.querySelector('label');
                                const preview = label.firstElementChild;
                                return {
                                    gap: card.getBoundingClientRect().width - label.getBoundingClientRect().width,
                                    preview: preview.getBoundingClientRect().width,
                                };
                            })''')
                            self.assertTrue(cards)
                            for item in cards:
                                self.assertLessEqual(item["gap"], 25, item)
                            widths = {round(item["preview"], 1) for item in cards}
                            self.assertEqual(len(widths), 1, widths)
                            page.close()
            finally:
                browser.close()

    def test_error_treatment_is_one_look(self):
        if sync_playwright is None:
            if os.environ.get("REQUIRE_BROWSER_TESTS") == "1":
                self.fail("Playwright is required")
            self.skipTest("Playwright is not installed")
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch()
            try:
                page = browser.new_page(
                    viewport={"width": 390, "height": 844},
                    reduced_motion="reduce", timezone_id="UTC",
                )
                page.add_init_script(GEIST_FONT_FACE)
                page.goto((ROOT / "patterns/data/new-item/sketch.html").as_uri())
                wait_for_geist(page)
                result = page.evaluate('''() => {
                    const field = document.createElement('input');
                    field.className = 'sketch-input';
                    field.setAttribute('aria-invalid', 'true');
                    const code = document.createElement('input');
                    code.className = 'sketch-input code';
                    code.setAttribute('aria-invalid', 'true');
                    const group = document.createElement('span');
                    group.className = 'sketch-input-group';
                    group.innerHTML = '<input aria-invalid="true">';
                    document.body.append(field, code, group);
                    return [field, code, group].map(element => ({
                        border: getComputedStyle(element).borderTopWidth,
                        shadow: getComputedStyle(element).boxShadow,
                    }));
                }''')
                for style in result:
                    self.assertNotEqual(style["border"], "1.7px")
                    self.assertEqual(style["shadow"], "none")
                borders = {style["border"] for style in result}
                self.assertEqual(len(borders), 1, result)
                page.close()
            finally:
                browser.close()


class KitPressedAndGuardTest(unittest.TestCase):
    def test_pressed_soft_controls_fill(self):
        if sync_playwright is None:
            if os.environ.get("REQUIRE_BROWSER_TESTS") == "1":
                self.fail("Playwright is required")
            self.skipTest("Playwright is not installed")
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch()
            try:
                page = browser.new_page(viewport={"width": 390, "height": 844}, reduced_motion="reduce", timezone_id="UTC")
                page.add_init_script(GEIST_FONT_FACE)
                page.goto((ROOT / "templates/settings/toggles/sketch.html").as_uri())
                wait_for_geist(page)
                result = page.evaluate('''() => {
                    const resolve = name => {
                        const probe = document.createElement('div');
                        probe.style.backgroundColor = name;
                        document.body.append(probe);
                        const value = getComputedStyle(probe).backgroundColor;
                        probe.remove();
                        return value;
                    };
                    const chip = document.createElement('button');
                    chip.type = 'button';
                    chip.className = 'sketch-chip soft';
                    chip.setAttribute('aria-pressed', 'false');
                    const icon = document.createElement('button');
                    icon.type = 'button';
                    icon.className = 'sketch-icon-button soft';
                    icon.setAttribute('aria-pressed', 'false');
                    icon.setAttribute('aria-label', 'Pick');
                    icon.innerHTML = '<i data-icon="check"></i>';
                    document.body.append(chip, icon);
                    window.sketch.init();
                    const before = { chip: getComputedStyle(chip).backgroundColor, icon: getComputedStyle(icon).backgroundColor };
                    chip.setAttribute('aria-pressed', 'true');
                    icon.setAttribute('aria-pressed', 'true');
                    return {
                        before,
                        chip: getComputedStyle(chip).backgroundColor,
                        chipColor: getComputedStyle(chip).color,
                        icon: getComputedStyle(icon).backgroundColor,
                        ink: resolve('var(--sketch-ink)'),
                        page: resolve('var(--sketch-page)'),
                        pressed: resolve('var(--sketch-fill-pressed)'),
                    };
                }''')
                self.assertEqual(result["chip"], result["ink"])
                self.assertEqual(result["chipColor"], result["page"])
                self.assertEqual(result["icon"], result["pressed"])
                self.assertNotEqual(result["before"]["chip"], result["chip"])
                self.assertNotEqual(result["before"]["icon"], result["icon"])
                page.close()
            finally:
                browser.close()

    def test_missing_glyph_warns_and_is_left_alone(self):
        if sync_playwright is None:
            if os.environ.get("REQUIRE_BROWSER_TESTS") == "1":
                self.fail("Playwright is required")
            self.skipTest("Playwright is not installed")
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch()
            try:
                page = browser.new_page(viewport={"width": 390, "height": 844}, reduced_motion="reduce", timezone_id="UTC")
                page.add_init_script(GEIST_FONT_FACE)
                warnings = []
                def collect(message):
                    if message.type == "warning":
                        warnings.append(message.text)
                page.on("console", collect)
                page.goto((ROOT / "templates/settings/toggles/sketch.html").as_uri())
                wait_for_geist(page)
                kept = page.evaluate('''() => {
                    const slot = document.createElement('i');
                    slot.dataset.glyph = 'no-such-glyph';
                    document.body.append(slot);
                    window.sketch.init();
                    return document.body.contains(slot) && slot.matches('i');
                }''')
                self.assertTrue(kept)
                self.assertTrue(any('no glyph named "no-such-glyph"' in warning for warning in warnings))
                page.close()
            finally:
                browser.close()

    def test_outline_observer_skips_a_frame_without_an_outline(self):
        if sync_playwright is None:
            if os.environ.get("REQUIRE_BROWSER_TESTS") == "1":
                self.fail("Playwright is required")
            self.skipTest("Playwright is not installed")
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch()
            try:
                page = browser.new_page(viewport={"width": 390, "height": 844}, reduced_motion="reduce", timezone_id="UTC")
                page.add_init_script(GEIST_FONT_FACE)
                errors = []
                page.on("pageerror", lambda error: errors.append(str(error)))
                page.goto((ROOT / "templates/settings/toggles/sketch.html").as_uri())
                wait_for_geist(page)
                removed = page.evaluate('''() => {
                    const frame = document.createElement('div');
                    frame.className = 'sketch-frame';
                    frame.style.width = '100px';
                    frame.style.height = '60px';
                    document.body.append(frame);
                    window.sketch.init();
                    frame.querySelector('.sketch-outline').remove();
                    frame.style.width = '160px';
                    frame.style.height = '90px';
                    return frame.querySelector('.sketch-outline') === null;
                }''')
                page.wait_for_timeout(200)
                self.assertTrue(removed)
                self.assertEqual(errors, [])
                page.close()
            finally:
                browser.close()


class KitMenuHiddenRowTest(unittest.TestCase):
    def test_arrow_down_opens_a_menu_and_keys_move_only_between_shown_rows(self):
        if sync_playwright is None:
            if os.environ.get("REQUIRE_BROWSER_TESTS") == "1":
                self.fail("Playwright is required")
            self.skipTest("Playwright is not installed")
        url = (ROOT / "patterns/navigation/action-menu/sketch-in-action-row.html").as_uri() + "#in-action-row-closed"
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch()
            try:
                for name, screen in screens(playwright.devices):
                    with self.subTest(screen=name):
                        context = browser.new_context(**screen, reduced_motion="reduce", timezone_id="UTC")
                        page = context.new_page()
                        page.add_init_script(GEIST_FONT_FACE)
                        page.add_init_script(CLS_OBSERVER)
                        page.goto(url)
                        wait_for_geist(page)
                        page.wait_for_function('''() => [...document.querySelectorAll('[data-state="in-action-row-closed"] .ar_row > [data-action]')]
                            .every(action => document.querySelector(`[data-state="in-action-row-closed"] .sketch-menu-item[data-action="${action.dataset.action}"]`).hidden !== action.hidden)''')
                        page.evaluate("window.um_cls = 0")
                        more = page.get_by_role("button", name="More")
                        menu = page.locator('[data-state="in-action-row-closed"] .sketch-menu')
                        more.focus()
                        page.keyboard.press("ArrowDown")
                        place = menu.bounding_box()
                        shown_rows = menu.evaluate("m => [...m.querySelectorAll('.sketch-menu-item')].filter(row => !row.hidden).map(row => row.textContent.trim())")
                        expected = [shown_rows[0], shown_rows[1 % len(shown_rows)], shown_rows[-1], shown_rows[0], shown_rows[0]]
                        for key, row in zip((None, "ArrowDown", "End", "ArrowDown", "Home"), expected):
                            if key:
                                page.keyboard.press(key)
                            focus = page.evaluate('''() => { const row = document.activeElement;
                                return {in_menu: !!row.closest('.sketch-menu:not([hidden])'), shown: row.getClientRects().length > 0, name: row.textContent.trim()}; }''')
                            self.assertEqual(focus, {"in_menu": True, "shown": True, "name": row}, key)
                            now = menu.bounding_box()
                            self.assertLessEqual(max(abs(now[k] - place[k]) for k in ("x", "y")), 1, key)
                            self.assertLess(page.evaluate("window.um_cls"), 0.1, key)
                            self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"), key)
                        page.keyboard.press("Escape")
                        self.assertTrue(menu.evaluate("m => m.hidden"))
                        self.assertEqual(page.evaluate("document.activeElement.textContent.trim()"), "More")
                        context.close()
            finally:
                browser.close()


class DayStripTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sync_playwright is None:
            if os.environ.get("REQUIRE_BROWSER_TESTS") == "1":
                raise RuntimeError("Playwright is required")
            raise unittest.SkipTest("Playwright is not installed")
        cls.playwright = sync_playwright().start()
        cls.browser = cls.playwright.chromium.launch(ignore_default_args=["--hide-scrollbars"])
        import functools
        import http.server
        import threading
        handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT))
        cls.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.address = f"http://127.0.0.1:{cls.server.server_port}/patterns/"

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.playwright.stop()
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join()

    def configurations(self):
        sizes = [(390, 844), (844, 390)]
        if os.environ.get("UI_FULL") == "1":
            sizes += [(820, 1180), (1180, 820), (1280, 800), (1920, 1080),
                      (360, 800), (466, 678), (984, 1016), (1536, 864),
                      (2560, 1440), (1440, 900), (890, 626)]
        contexts = [(str(size), {"viewport": dict(zip(("width", "height"), size))}) for size in sizes]
        contexts += [(f"touch phone {size}", {"viewport": dict(zip(("width", "height"), size)), "is_mobile": True, "has_touch": True}) for size in sizes[:2]]
        if os.environ.get("UI_FULL") == "1":
            for name in ("Galaxy Z Fold 7", "Galaxy Z Fold 7 Cover", "Galaxy Z Flip 7", "Galaxy Z Flip 7 Cover"):
                contexts.append((name, {key: value for key, value in self.playwright.devices[name].items() if key != "default_browser_type"}))
            for width, height in ((466, 678), (890, 626)):
                contexts.append((f"iPhone Duo {width}", {"viewport": {"width": width, "height": height}, "device_scale_factor": 3, "is_mobile": True, "has_touch": True}))
        return contexts

    def load_font_late(self, act=None):
        """Open the day strip on 1 January, run act before the font loads, and return the scroll positions."""
        context = self.browser.new_context(viewport={"width": 390, "height": 844}, timezone_id="UTC")
        self.addCleanup(context.close)
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        page.clock.set_fixed_time("2027-01-01T12:00:00Z")
        held = []
        page.route("**/*.woff2", lambda route: held.append(route))
        page.goto(self.address + "data/date-range-picker/sketch-day-strip.html", wait_until="commit")
        page.wait_for_function("() => document.querySelector('section:not([hidden]) .sketch-day-strip')?.dataset.positioned")
        # Why: a tap on a library page shows another section, and this strip stays in place after a tap.
        page.evaluate("""() => {
            const root = document.createElement('div');
            root.id = 'late-font';
            root.style.width = '350px';
            document.body.prepend(root);
            const days = Array.from({ length: 93 }, (_, at) => ({ date: new Date(Date.UTC(2026, 9, 1 + at)).toISOString().slice(0, 10), count: 1 }));
            sketch.dayStrip(root, { days });
        }""")
        page.wait_for_function("() => document.querySelector('#late-font [data-positioned], #late-font[data-positioned]')")
        scroll = page.locator('#late-font .sketch-day-strip-scroll')
        width = scroll.evaluate("e => e.scrollWidth")
        if act:
            act(page, scroll)
        before = scroll.evaluate("e => e.scrollLeft")
        for route in held:
            route.continue_()
        page.unroute("**/*.woff2")
        wait_for_geist(page)
        self.assertNotEqual(scroll.evaluate("e => e.scrollWidth"), width)
        return before, scroll.evaluate("e => e.scrollLeft"), scroll.evaluate("e => e.scrollWidth - e.clientWidth")

    def test_strip_stays_at_its_end_when_the_font_loads_late(self):
        _, after, end = self.load_font_late()
        self.assertLessEqual(end - after, 1)

    def test_late_font_does_not_move_a_strip_with_a_selected_day(self):
        def select(page, scroll):
            days = scroll.locator('.sketch-day-strip-day')
            day = days.nth(days.count() - 3)
            left = scroll.evaluate("e => e.scrollLeft")
            day.click()
            self.assertEqual(scroll.evaluate("e => e.scrollLeft"), left)
            self.assertEqual(day.get_attribute("aria-pressed"), "true")
        before, after, end = self.load_font_late(select)
        self.assertEqual(after, before)
        self.assertGreater(end - after, 1)

    def test_late_font_does_not_move_a_strip_that_a_person_scrolled_away_and_back(self):
        def scroll_away_and_back(page, scroll):
            scroll.evaluate("""async e => {
                const end = e.scrollLeft;
                for (const left of [end - 88, end]) {
                    const scrolled = new Promise(done => e.addEventListener('scroll', done, { once: true }));
                    e.scrollLeft = left;
                    await scrolled;
                }
            }""")
        before, after, end = self.load_font_late(scroll_away_and_back)
        self.assertEqual(after, before)
        self.assertGreater(end - after, 1)

    def test_strip_selection_and_recovery(self):
        from playwright.sync_api import expect
        records = (("settings/audit-log/sketch.html", "log"), ("data/date-range-picker/sketch-day-strip.html", "day-strip-open"))
        for name, options in self.configurations():
            for record, initial in records:
                with self.subTest(device=name, record=record):
                    context = self.browser.new_context(**options, timezone_id="UTC", reduced_motion="reduce")
                    if os.environ.get("WEB_VITALS_SCRIPT"):
                        context.add_init_script(path=os.environ["WEB_VITALS_SCRIPT"])
                        context.add_init_script("window.strip_vitals_cls = 0; addEventListener('DOMContentLoaded', () => webVitals.onCLS(metric => { window.strip_vitals_cls = metric.value; }, { reportAllChanges: true }));")
                    context.add_init_script("window.strip_cls = 0; new PerformanceObserver(list => list.getEntries().forEach(e => { if (!e.hadRecentInput) window.strip_cls += e.value; })).observe({ type: 'layout-shift', buffered: true });")
                    context.add_init_script(GEIST_FONT_FACE)
                    page = context.new_page()
                    page.goto((self.address + record) + "#" + initial)
                    wait_for_geist(page)
                    scroll = page.locator('section:not([hidden]) .sketch-day-strip-scroll')
                    expect(scroll).to_be_visible()
                    page.wait_for_function("() => document.querySelector('section:not([hidden]) .sketch-day-strip').dataset.positioned")
                    self.assertLessEqual(scroll.evaluate("e => e.scrollWidth - e.clientWidth - e.scrollLeft"), 1)
                    days = page.locator('section:not([hidden]) .sketch-day-strip-day')
                    self.assertGreater(days.count(), 20)
                    self.assertTrue(days.evaluate_all("es => es.every(e => e.getBoundingClientRect().width >= 44 && e.lastElementChild.textContent && getComputedStyle(e.lastElementChild).visibility === 'visible')"))
                    self.assertEqual(scroll.evaluate("e => getComputedStyle(e).overflowX"), "scroll")
                    self.assertGreater(scroll.evaluate('e => e.offsetHeight - e.clientHeight'), 0)
                    self.assertEqual(page.locator('select').count(), 0)
                    chip = page.locator('section:not([hidden]) .sketch-day-strip-controls')
                    original = chip.bounding_box()
                    original['y'] += page.evaluate('scrollY')
                    self.assertTrue(chip.locator('button').evaluate("e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e, '::after'); return r.height - parseFloat(s.top) - parseFloat(s.bottom) >= 44; }"))
                    def check():
                        self.assertTrue(page.evaluate("() => document.documentElement.scrollWidth <= innerWidth"))
                        self.assertTrue(page.evaluate("() => !document.activeElement.closest('section[hidden]')"))
                        self.assertLess(page.evaluate('Math.max(window.strip_cls, window.strip_vitals_cls || 0)'), 0.1)
                        box = chip.bounding_box()
                        self.assertLessEqual(abs(box['x'] - original['x']), 1)
                        self.assertLessEqual(abs(box['y'] + page.evaluate('scrollY') - original['y']), 1)
                    if options.get('has_touch'):
                        days.last.tap()
                    else:
                        days.last.click()
                    check()
                    expect(page.get_by_role('heading', name='No actions', exact=False)).to_be_visible() if record.startswith('settings') else expect(page.locator('section:not([hidden]) [data-result]')).to_contain_text('No actions')
                    expect(page.locator('section:not([hidden]) .sketch-day-strip-day[aria-pressed="true"]')).to_have_count(1)
                    expect(days.last.locator('.sketch-dot.hollow')).to_be_visible()
                    page.keyboard.press('Home')
                    check()
                    page.keyboard.press('Enter')
                    check()
                    page.keyboard.press('Shift+ArrowRight')
                    check()
                    page.keyboard.press('Escape')
                    check()
                    expect(chip).to_contain_text(days.first.get_attribute('data-day')[:4])
                    expect(page.locator('section:not([hidden]) .sketch-day-strip-day[aria-pressed="true"]')).to_have_count(2)
                    page.get_by_role('button', name='Show all days.', exact=False).click()
                    check()
                    expect(page.locator('section:not([hidden]) .sketch-day-strip-day[aria-pressed="true"]')).to_have_count(0)
                    days.first.focus()
                    page.keyboard.press('End')
                    check()
                    last = days.last.bounding_box()
                    earlier = days.nth(days.count() - 3).bounding_box()
                    page.mouse.move(last['x'] + last['width'] / 2, last['y'] + 30)
                    check()
                    page.mouse.down()
                    check()
                    page.mouse.move(earlier['x'] + earlier['width'] / 2, earlier['y'] + 30, steps=3)
                    check()
                    page.mouse.up()
                    check()
                    expect(page.locator('section:not([hidden]) .sketch-day-strip-day[aria-pressed="true"]')).to_have_count(3)
                    if record.startswith('settings'):
                        page.goto((self.address + record) + '#empty-day')
                        wait_for_geist(page)
                        expect(page.get_by_role('heading', name='No actions on', exact=False)).to_be_visible()
                        recovery = page.locator('section:not([hidden]) [data-go]').first
                        recovered_day = recovery.inner_text().strip()
                        recovery.click()
                        check()
                        expect(page.locator('section:not([hidden]) [data-day-head]')).to_have_text(recovered_day)
                        page.goto((self.address + record) + '#empty')
                        wait_for_geist(page)
                        page.get_by_role('button', name='Clear filters').click()
                        check()
                        expect(page.locator('section[data-state="log"]')).to_be_visible()
                        page.get_by_role('radio', name='Personal', exact=True).locator('..').click()
                        check()
                        expect(page.locator('section[data-state="personal"]')).to_be_visible()
                        expect(page.locator('section:not([hidden]) .log_rows li:not([hidden])').first).to_contain_text('You')
                        page.get_by_role('radio', name='Whole company', exact=True).locator('..').click()
                        check()
                        expect(page.locator('section[data-state="log"]')).to_be_visible()
                    context.close()

    def test_strip_open_states_and_touch_gestures(self):
        from datetime import datetime, timezone
        from playwright.sync_api import expect
        records = {
            "settings/audit-log/sketch.html": ("log", "personal", "day-chosen", "empty-day", "range-chosen", "empty"),
            "data/date-range-picker/sketch-day-strip.html": ("day-strip-open", "day-strip-day-set", "day-strip-empty-day", "day-strip-range-set"),
        }
        for name, options in self.configurations():
            for record, states in records.items():
                context = self.browser.new_context(**(options | {"has_touch": True}), timezone_id="UTC", reduced_motion="reduce")
                if os.environ.get("WEB_VITALS_SCRIPT"):
                    context.add_init_script(path=os.environ["WEB_VITALS_SCRIPT"])
                    context.add_init_script("window.strip_vitals_cls = 0; addEventListener('DOMContentLoaded', () => webVitals.onCLS(metric => { window.strip_vitals_cls = metric.value; }, { reportAllChanges: true }));")
                context.add_init_script("window.strip_cls = 0; new PerformanceObserver(list => list.getEntries().forEach(e => { if (!e.hadRecentInput) window.strip_cls += e.value; })).observe({ type: 'layout-shift', buffered: true });")
                context.add_init_script(GEIST_FONT_FACE)
                page = context.new_page()
                page.clock.install(time=datetime(2026, 12, 17, 12, tzinfo=timezone.utc))
                for state in states:
                    page.goto(self.address + record + "?state=" + state + "#" + state)
                    wait_for_geist(page)
                    scroll = page.locator('section:not([hidden]) .sketch-day-strip-scroll')
                    page.wait_for_function("() => document.querySelector('section:not([hidden]) .sketch-day-strip').dataset.positioned")
                    with self.subTest(device=name, state=state, check="initial view"):
                        self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
                        selected = scroll.locator('[aria-pressed="true"]')
                        self.assertTrue(selected.evaluate_all("es => es.every(e => { const r = e.getBoundingClientRect(), s = e.closest('.sketch-day-strip-scroll').getBoundingClientRect(); return r.left >= s.left - 1 && r.right <= s.right + 1; })"))
                        icon = page.locator('section:not([hidden]) .sketch-day-strip-controls .sketch-icon')
                        if selected.count():
                            expect(icon).to_be_visible()
                        else:
                            expect(icon).to_be_hidden()
                    with self.subTest(device=name, state=state, check="month"):
                        self.assertTrue(scroll.locator('.sketch-day-strip-months span').evaluate_all("es => es.some(e => { const r = e.getBoundingClientRect(), s = e.closest('.sketch-day-strip-scroll').getBoundingClientRect(); return r.left >= s.left && r.right <= s.right && r.width + 1 >= e.scrollWidth; })"))
                    if record.startswith('settings'):
                        with self.subTest(device=name, state=state, check="filters"):
                            row = page.locator('section:not([hidden]) .log_filters')
                            self.assertEqual(row.evaluate("e => e.offsetHeight - e.clientHeight"), 0)
                            self.assertEqual(row.evaluate("e => e.offsetWidth - e.clientWidth"), 0)
                        if state in ('log', 'personal'):
                            with self.subTest(device=name, state=state, check="recent bars"):
                                self.assertTrue(scroll.locator('.sketch-day-strip-bar').evaluate_all("es => es.some(e => { const r = e.getBoundingClientRect(), s = e.closest('.sketch-day-strip-scroll').getBoundingClientRect(); return r.left >= s.left && r.right <= s.right; })"))
                with self.subTest(device=name, record=record, check="month boundary"):
                    page.clock.set_fixed_time(datetime(2027, 1, 1, 12, tzinfo=timezone.utc))
                    page.goto(self.address + record + "?boundary=month#" + states[0])
                    wait_for_geist(page)
                    scroll = page.locator('section:not([hidden]) .sketch-day-strip-scroll')
                    page.wait_for_function("() => document.querySelector('section:not([hidden]) .sketch-day-strip').dataset.positioned")
                    day = scroll.locator('.sketch-day-strip-day').last.bounding_box()
                    group = scroll.locator('.sketch-day-strip-months > :last-child').bounding_box()
                    self.assertAlmostEqual(day['x'], group['x'], delta=1)
                    label = scroll.locator('.sketch-day-strip-months span').last.bounding_box()
                    viewport = scroll.bounding_box()
                    self.assertLessEqual(label['x'] + label['width'], viewport['x'] + viewport['width'] + 1)
                    self.assertGreaterEqual(label['x'], viewport['x'] - 1)
                with self.subTest(device=name, record=record, check="touch scroll and hold"):
                    page.goto(self.address + record + "?gesture=scroll#" + states[0])
                    wait_for_geist(page)
                    page.wait_for_function("() => document.querySelector('section:not([hidden]) .sketch-day-strip').dataset.positioned")
                    scroll = page.locator('section:not([hidden]) .sketch-day-strip-scroll')
                    days = scroll.locator('.sketch-day-strip-day')
                    box = scroll.bounding_box()
                    y = box['y'] + 30
                    left = box['x'] + 80
                    client = context.new_cdp_session(page)
                    chip = page.locator('section:not([hidden]) .sketch-day-strip-controls')
                    original = chip.bounding_box()
                    original['y'] += page.evaluate('scrollY')
                    def check():
                        self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
                        self.assertTrue(page.evaluate("!document.activeElement.closest('section[hidden]')"))
                        self.assertLess(page.evaluate('Math.max(window.strip_cls, window.strip_vitals_cls || 0)'), 0.1)
                        current = chip.bounding_box()
                        self.assertLessEqual(abs(current['x'] - original['x']), 1)
                        self.assertLessEqual(abs(current['y'] + page.evaluate('scrollY') - original['y']), 1)
                    def touch(kind, x=left):
                        client.send('Input.dispatchTouchEvent', {'type': kind, 'touchPoints': [] if kind in ('touchEnd', 'touchCancel') else [{'x': x, 'y': y}]})
                        check()
                    before = scroll.evaluate('e => e.scrollLeft')
                    touch('touchStart')
                    touch('touchMove', left + 60)
                    touch('touchMove', left + 120)
                    touch('touchEnd')
                    page.wait_for_function("before => document.querySelector('section:not([hidden]) .sketch-day-strip-scroll').scrollLeft < before - 20", arg=before)
                    expect(scroll.locator('[aria-pressed="true"]')).to_have_count(0)
                    page.goto(self.address + record + "?gesture=hold#" + states[0])
                    wait_for_geist(page)
                    page.wait_for_function("() => document.querySelector('section:not([hidden]) .sketch-day-strip').dataset.positioned")
                    last = days.last.bounding_box()
                    start = last['x'] + last['width'] / 2
                    before = scroll.evaluate('e => e.scrollLeft')
                    touch('touchStart', start)
                    page.clock.fast_forward(400)
                    check()
                    expect(days.last).to_have_attribute('aria-pressed', 'true')
                    touch('touchMove', start - 44)
                    touch('touchMove', start - 88)
                    touch('touchEnd')
                    expect(page.locator('section:not([hidden]) .sketch-day-strip-day[aria-pressed="true"]')).to_have_count(3)
                    self.assertLessEqual(abs(scroll.evaluate('e => e.scrollLeft') - before), 1)
                    page.keyboard.press('Escape')
                    check()
                    self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
                context.close()
