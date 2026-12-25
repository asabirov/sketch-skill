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
CSS = ROOT / "assets" / "sketch.css"
JS = ROOT / "assets" / "sketch.js"
GALLERY = (ROOT / "assets" / "sketch-gallery.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class HandDrawnShapesTest(unittest.TestCase):
    def setUp(self):
        self.css = CSS.read_text(encoding="utf-8")
        self.js = JS.read_text(encoding="utf-8")

    def test_bars_and_goal_track_share_one_rough_edge_rule(self):
        self.assertRegex(
            self.css,
            r"\[data-sketch\] :is\(\.sketch-bars i, \.sketch-plot > div > i, \.sketch-goal > \.track\) \{ filter: url\(#sketch-rough\); \}",
        )

    def test_rough_edge_filter_is_defined(self):
        self.assertIn("id', 'sketch-rough'", self.js)
        self.assertIn("'feTurbulence'", self.js)
        self.assertIn("'feDisplacementMap'", self.js)

    def test_reference_label_sits_above_the_plot(self):
        self.assertRegex(self.css, r"\.sketch-plot:has\(> \.sketch-ref\) \{ margin-top: 20px; \}")
        self.assertRegex(self.css, r"\.sketch-ref > span \{ [^}]*top: -20px;")
        self.assertNotRegex(self.css, r"\.sketch-ref > span \{ [^}]*bottom:")


class HandDrawnShapesBrowserTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sync_playwright is None:
            skip_or_fail("the playwright package is not installed")
        cls.playwright = sync_playwright().start()
        try:
            cls.browser = cls.playwright.chromium.launch()
        except PlaywrightError as error:
            cls.playwright.stop()
            skip_or_fail(f"the Playwright Chromium does not start ({error.message.splitlines()[0]})")

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.playwright.stop()

    def test_reference_label_never_sits_under_a_bar(self):
        context = self.browser.new_context(viewport={"width": 390, "height": 844})
        self.addCleanup(context.close)
        page = context.new_page()
        page.goto(GALLERY)
        chart = page.locator(".sketch-chart:has(.sketch-ref)")
        expect(chart).to_be_visible()
        chart.locator(".sketch-plot > div > i").evaluate_all(
            "bars => bars.forEach(bar => bar.style.setProperty('--v', '95%'))"
        )
        label = chart.locator(".sketch-ref > span")
        plot = chart.locator(".sketch-plot")
        self._assert_label_clear_of_bars(chart, label, plot)
        # A long label on a narrow plot would wrap to 2 lines without the one-line rule.
        label.evaluate("label => { label.textContent = 'Minimum level that each quarter must reach'; }")
        plot.evaluate("plot => { plot.style.width = '120px'; }")
        self._assert_label_clear_of_bars(chart, label, plot)

    def _assert_label_clear_of_bars(self, chart, label, plot):
        label_box = label.bounding_box()
        plot_box = plot.bounding_box()
        self.assertLessEqual(label_box["y"] + label_box["height"], plot_box["y"] + 1)
        covered = chart.evaluate(
            """chart => {
                const label = chart.querySelector('.sketch-ref > span').getBoundingClientRect();
                const covers = box => box.left < label.right && box.right > label.left && box.top < label.bottom && box.bottom > label.top;
                return [...chart.querySelectorAll('.sketch-plot > div > i')]
                    .filter(bar => covers(bar.getBoundingClientRect())).length;
            }"""
        )
        self.assertEqual(covered, 0)

    def test_bars_and_goal_track_carry_the_rough_edge(self):
        context = self.browser.new_context(viewport={"width": 1280, "height": 800})
        self.addCleanup(context.close)
        page = context.new_page()
        page.goto(GALLERY)
        bar = page.locator(".sketch-plot > div > i").first
        self.assertIn("sketch-rough", bar.evaluate("el => getComputedStyle(el).filter"))
        self.assertEqual(
            page.evaluate("() => document.getElementById('sketch-rough')?.querySelector('feDisplacementMap')?.getAttribute('scale')"),
            "3",
        )


if __name__ == "__main__":
    unittest.main()
