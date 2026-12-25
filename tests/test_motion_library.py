import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).parents[1]

MOTIONS = ("open", "close", "dismiss", "move-in", "move-out", "layout", "push")

# The two flows that the review of PR 91 asked to calm: the forum
# page (now the discussions prototype) and the assistant question must
# use a motion whose easing never passes 1.
FLOW_SKETCHES = (
    "patterns/communication/assistant/sketch.html",
    "prototypes/communication/discussions/discussions-prototype.html",
)


def easing_of(css, name):
    match = re.search(rf"--sketch-motion-{name}-easing:\s*([^;]+);", css)
    return match.group(1).strip() if match else None


def max_of_easing(value, css):
    seen = set()
    while value.startswith("var(--"):
        if value in seen:
            return None
        seen.add(value)
        inner = value[len("var("):-1]
        name = inner[len("--sketch-motion-"):-len("-easing")]
        value = easing_of(css, name)
        if value is None:
            return None
    value = value.strip()
    if value.startswith("cubic-bezier("):
        numbers = [float(number) for number in re.findall(r"-?\d*\.?\d+", value)]
        if len(numbers) < 4:
            return None
        y1, y2 = numbers[1], numbers[3]
        peak = 0.0
        for step in range(1001):
            t = step / 1000
            peak = max(peak, 3 * (1 - t) ** 2 * t * y1 + 3 * (1 - t) * t ** 2 * y2 + t ** 3)
        return peak
    if value.startswith("linear("):
        points = [float(pair) for pair in re.findall(r"(-?\d*\.?\d+)\s+[\d.]+%", value)]
        return max(points) if points else None
    return None


def used_motions(html):
    names = set()
    for name in MOTIONS:
        pattern = rf"play_motion\([^;]*['\"]{name}['\"]\)|sketch\.motion\([^;]*['\"]{name}['\"]\)"
        if re.search(pattern, html):
            names.add(name)
    return names


class MotionLibraryTest(unittest.TestCase):
    def setUp(self):
        self.css = (ROOT / "assets" / "sketch.css").read_text(encoding="utf-8")
        self.js = (ROOT / "assets" / "sketch.js").read_text(encoding="utf-8")

    def test_each_motion_has_keyframes_and_variables(self):
        for name in MOTIONS:
            with self.subTest(name=name):
                self.assertIn(f"@keyframes sketch-motion-{name}", self.css)
                self.assertIn(f"--sketch-motion-{name}-duration", self.css)
                self.assertIn(f"--sketch-motion-{name}-easing", self.css)

    def test_only_the_used_motions_keep_an_animation_class(self):
        for name in ("open", "layout"):
            self.assertIn(f"[data-sketch] .sketch-motion-{name} {{ animation:", self.css)
        for name in ("close", "dismiss", "move-in", "move-out", "push"):
            self.assertNotIn(f"[data-sketch] .sketch-motion-{name} {{ animation:", self.css)

    def test_the_kit_has_one_spin_and_one_pulse(self):
        self.assertIn("@keyframes sketch-spin", self.css)
        self.assertIn("@keyframes sketch-pulse", self.css)
        self.assertIn("--sketch-motion-spin-duration", self.css)
        self.assertIn("--sketch-motion-pulse-duration", self.css)

    def test_move_in_does_not_overshoot(self):
        easing = easing_of(self.css, "move-in")
        peak = max_of_easing(easing, self.css)
        self.assertIsNotNone(peak)
        self.assertLessEqual(peak, 1 + 1e-6)

    def test_the_measured_spring_stays_under_its_own_name(self):
        self.assertIn("--sketch-motion-spring-easing", self.css)
        spring = easing_of(self.css, "spring")
        self.assertTrue(spring.startswith("linear("))

    def test_each_motion_is_in_the_script(self):
        for name in MOTIONS:
            with self.subTest(name=name):
                key = f"'{name}'" if "-" in name else name
                self.assertIn(f"{key}:", self.js)

    def test_reduced_motion_ends_each_motion_at_once(self):
        # The script ends each motion at once. The stylesheet needs no reduce
        # rule because every animation is gated on no-preference.
        self.assertIn("prefers-reduced-motion: reduce", self.js)
        self.assertIn("prefers-reduced-motion: no-preference", self.css)

    def test_the_slide_in_part_is_gone(self):
        self.assertNotIn("sketch-slide-in", self.css)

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
        self.assertNotIn("transform: translateY(24px)", self.css)

    def test_easing_applies_to_each_keyframe_interval(self):
        # CSS applies the timing function to each pair of keyframes, so the script
        # copies the easing onto each keyframe and keeps the whole animation linear.
        self.assertIn("{ ...keyframe, easing }", self.js)
        self.assertIn("index < keyframes.length - 1", self.js)
        self.assertIn("easing: 'linear'", self.js)

    def test_the_assistant_and_discussion_flows_use_a_calm_motion(self):
        bad = []
        for rel in FLOW_SKETCHES:
            html = (ROOT / rel).read_text(encoding="utf-8")
            for name in sorted(used_motions(html)):
                easing = easing_of(self.css, name)
                peak = max_of_easing(easing, self.css) if easing is not None else None
                if peak is None or peak > 1 + 1e-6:
                    bad.append(f"{rel} uses {name} (max {peak})")
        self.assertEqual(bad, [])
