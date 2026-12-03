import pathlib
import unittest

ROOT = pathlib.Path(__file__).parents[1]

MOTIONS = ("open", "close", "dismiss", "move-in", "move-out", "layout", "push")


class MotionLibraryTest(unittest.TestCase):
    def setUp(self):
        self.css = (ROOT / "assets" / "sketch.css").read_text(encoding="utf-8")
        self.js = (ROOT / "assets" / "sketch.js").read_text(encoding="utf-8")

    def test_each_motion_has_keyframes_a_class_and_variables(self):
        for name in MOTIONS:
            with self.subTest(name=name):
                self.assertIn(f"@keyframes sketch-motion-{name}", self.css)
                self.assertIn(f".sketch-motion-{name}", self.css)
                self.assertIn(f"--sketch-motion-{name}-duration", self.css)
                self.assertIn(f"--sketch-motion-{name}-easing", self.css)

    def test_each_motion_is_in_the_script(self):
        for name in MOTIONS:
            with self.subTest(name=name):
                key = f"'{name}'" if "-" in name else name
                self.assertIn(f"{key}:", self.js)

    def test_reduced_motion_ends_each_motion_at_once(self):
        self.assertIn("prefers-reduced-motion: reduce", self.css)
        self.assertIn("prefers-reduced-motion: reduce", self.js)

    def test_the_present_slide_in_motion_still_works(self):
        self.assertIn("@keyframes sketch-slide-in", self.css)
        self.assertIn(".sketch-slide-in", self.css)

    def test_motion_reads_the_elements_computed_style(self):
        self.assertIn("const style = getComputedStyle(element)", self.js)
        self.assertNotIn("getComputedStyle(page)", self.js)

    def test_duration_accepts_css_time_units(self):
        self.assertIn("endsWith('ms')", self.js)
        self.assertIn("endsWith('s')", self.js)
        self.assertIn("* 1000", self.js)

    def test_a_new_motion_cancels_the_previous_one(self):
        self.assertIn("element.sketchMotion?.cancel()", self.js)

    def test_dismiss_preserves_the_horizontal_transform(self):
        # The script moves the element down with the translate property, so an
        # existing transform such as translateX(-50%) stays in place.
        self.assertIn(
            "dismiss: [{opacity: 1, translate: '0 0'}, {opacity: 0, translate: '0 24px'}]",
            self.js,
        )
        self.assertNotIn("translateY(24px)", self.js)
        # The CSS class does the same.
        self.assertIn(
            "@keyframes sketch-motion-dismiss { to { opacity: 0; translate: 0 24px; } }",
            self.css,
        )
        self.assertIn(
            "[data-sketch] .sketch-motion-dismiss { opacity: 0; translate: 0 24px; }",
            self.css,
        )
        self.assertNotIn("transform: translateY(24px)", self.css)

    def test_easing_applies_to_each_keyframe_interval(self):
        # CSS applies the timing function to each pair of keyframes, so the script
        # copies the easing onto each keyframe and keeps the whole animation linear.
        self.assertIn("{ ...keyframe, easing }", self.js)
        self.assertIn("index < keyframes.length - 1", self.js)
        self.assertIn("easing: 'linear'", self.js)
