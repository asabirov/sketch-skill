"""Browser checks of the voice-message speed switch, in the headless Chromium of Playwright.

The speed switch is the one control of a playing player besides Pause. It must work in
each variation file, and the player must have no rewind button.

Install: pip install -r requirements-dev.txt && python3 -m playwright install chromium
Without Playwright or its browser, these tests skip. With REQUIRE_BROWSER_TESTS=1, they fail instead.
"""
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
# Each variation file and the state where its player is playing.
PLAYING = (
    ("sketch.html", "playing"),
    ("sketch-hold-to-record.html", "hold-to-record-playing"),
    ("sketch-transcript.html", "transcript-playing"),
)
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class VoiceMessageSpeedBrowserTest(unittest.TestCase):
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

    def test_speed_switch_cycles_in_each_playing_variation(self):
        for file, state in PLAYING:
            with self.subTest(file=file):
                context = self.browser.new_context(viewport={"width": 390, "height": 844})
                self.addCleanup(context.close)
                context.add_init_script(GEIST_FONT_FACE)
                page = context.new_page()
                errors = []
                page.on("pageerror", lambda error: errors.append(str(error)))
                path = (ROOT / "patterns" / "communication" / "voice-message" / file).as_uri()
                page.goto(f"{path}#{state}")
                wait_for_geist(page)
                section = page.locator(f'section[data-state="{state}"]')
                expect(section).to_be_visible()
                self.assertEqual(section.locator("[data-rewind]").count(), 0, f"{file} has a rewind button")
                speed = section.get_by_role("button", name="Playback speed")
                for label in ("1.5x", "2x", "1x"):
                    speed.click()
                    expect(speed).to_have_text(label)
                expect(section.locator("[data-play-time]")).to_have_text(re.compile(r"^0:\d{2}$"))
                self.assertEqual(errors, [], f"The speed switch threw a page error in {file}: {errors}")


if __name__ == "__main__":
    unittest.main()
