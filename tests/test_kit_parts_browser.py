import os
import pathlib
import unittest

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None

ROOT = pathlib.Path(__file__).parents[1]


class KitMotionTest(unittest.TestCase):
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
