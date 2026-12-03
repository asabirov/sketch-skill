"""Browser checks of the voice-message rewind, in the headless Chromium of Playwright.

The rewind button must play each variation on its own player. Finding 3 of the review
of PR 87: one file called draw() with no player, so rewind threw a TypeError.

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


class VoiceMessageRewindBrowserTest(unittest.TestCase):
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

    def test_rewind_does_not_crash_in_each_playing_variation(self):
        for file, state in PLAYING:
            with self.subTest(file=file):
                context = self.browser.new_context(viewport={"width": 390, "height": 844})
                self.addCleanup(context.close)
                page = context.new_page()
                errors = []
                page.on("pageerror", lambda error: errors.append(str(error)))
                path = (ROOT / "library" / "communication" / "voice-message" / file).as_uri()
                page.goto(f"{path}#{state}")
                section = page.locator(f'section[data-state="{state}"]')
                expect(section).to_be_visible()
                section.locator("[data-rewind]").click()
                expect(section.locator("[data-play-time]")).to_have_text(re.compile(r"^0:\d{2}$"))
                self.assertEqual(errors, [], f"Rewind threw a page error in {file}: {errors}")


if __name__ == "__main__":
    unittest.main()
