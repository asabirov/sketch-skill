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
