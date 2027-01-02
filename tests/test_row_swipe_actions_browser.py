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
from test_image_upload_modal_browser import screens

ROOT = pathlib.Path(__file__).parents[1]
SKETCH = (ROOT / "patterns" / "data" / "row-swipe-actions" / "sketch.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"

STATES = (
    "rest",
    "revealed",
    "action-menu",
    "revealed-end",
    "full-swipe",
    "deleted",
    "pointer",
    "touch",
    "touch-revealed",
    "empty",
    "error",
    "narrow-screen",
    "slow-network",
    "focus",
    "undone",
)


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class RowSwipeActionsBrowserTest(unittest.TestCase):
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

    def open(self, state, reduced_motion="no-preference", options=None):
        options = dict(options or {"viewport": {"width": 390, "height": 844}})
        options["timezone_id"] = "UTC"
        context = self.browser.new_context(**options, reduced_motion=reduced_motion)
        self.addCleanup(context.close)
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        self.errors = []
        page.on("pageerror", lambda error: self.errors.append(str(error)))
        page.goto(f"{SKETCH}#{state}")
        wait_for_geist(page)
        return page

    def check(self, page):
        self.assertFalse(page.evaluate("() => document.documentElement.scrollWidth > innerWidth"))
        self.assertEqual(self.errors, [])

    def start_point(self, row):
        row_box = row.bounding_box()
        face_box = row.locator(".row-face").bounding_box()
        left = max(row_box["x"], face_box["x"])
        right = min(row_box["x"] + row_box["width"], face_box["x"] + face_box["width"])
        return (left + right) / 2, row_box["y"] + row_box["height"] / 2

    def drag(self, page, section, index, dx, steps=8):
        row = section.locator(".swipe-row").nth(index)
        x, y = self.start_point(row)
        page.mouse.move(x, y)
        page.mouse.down()
        page.mouse.move(x + dx, y, steps=steps)
        page.mouse.up()

    def next_frame(self, page):
        page.evaluate("() => new Promise(resolve => requestAnimationFrame(() => resolve()))")

    def start_sampling(self, page, state, index, side):
        page.evaluate("""([state, index, side]) => {
            const row = document.querySelector(`section[data-state="${state}"]`).querySelectorAll('.swipe-row')[index];
            window.__readFrame = (row, side) => {
                const acts = row.querySelector(side === 'start' ? '.acts-start' : '.acts-end');
                const face = row.querySelector('.row-face');
                const rowBox = row.getBoundingClientRect();
                const actsBox = acts.getBoundingClientRect();
                const faceBox = face.getBoundingClientRect();
                const buttons = [...acts.querySelectorAll('.act')];
                return {
                    full: row.classList.contains('full'),
                    active: row.classList.contains('leaving') || row.classList.contains('returning'),
                    x: parseFloat(row.style.getPropertyValue('--x')) || 0,
                    acts: { left: actsBox.left - rowBox.left, right: actsBox.right - rowBox.left },
                    face: { left: faceBox.left - rowBox.left, right: faceBox.right - rowBox.left },
                    widths: buttons.map(button => button.getBoundingClientRect().width),
                    bodies: buttons.map(button => button.querySelector('.act-body').getBoundingClientRect().left - rowBox.left),
                    labels: buttons.map(button => button.querySelector('.act-label').getBoundingClientRect().left - rowBox.left),
                };
            };
            window.__frames = [];
            window.__sampling = true;
            window.__phase = 'wait';
            const loop = () => {
                if (!window.__sampling) return;
                if (row.closest('section').hidden || !row.getClientRects().length) { requestAnimationFrame(loop); return; }
                window.__frames.push({ phase: window.__phase, ...window.__readFrame(row, side) });
                requestAnimationFrame(loop);
            };
            requestAnimationFrame(loop);
        }""", [state, index, side])

    def read_frame(self, page, state, index, side):
        return page.evaluate("""([state, index, side]) => {
            const row = document.querySelector(`section[data-state="${state}"]`).querySelectorAll('.swipe-row')[index];
            return window.__readFrame(row, side);
        }""", [state, index, side])

    def animation_frames(self, page, state, index, side, step=16):
        return page.evaluate("""([state, index, side, step]) => {
            const row = document.querySelector(`section[data-state="${state}"]`).querySelectorAll('.swipe-row')[index];
            const animations = document.getAnimations().filter(animation => animation.effect && row.contains(animation.effect.target));
            animations.forEach(animation => animation.pause());
            const end = Math.max(...animations.map(animation => animation.effect.getComputedTiming().endTime));
            const frames = [];
            for (let time = 0; time <= end; time += step) {
                animations.forEach(animation => {
                    const timing = animation.effect.getComputedTiming();
                    animation.currentTime = Math.min(time, timing.endTime);
                });
                frames.push({ time, ...window.__readFrame(row, side) });
            }
            return frames;
        }""", [state, index, side, step])

    def wait_for_transitions(self, page):
        page.wait_for_function("() => document.getAnimations().every(animation => animation.playState !== 'running')")
        self.next_frame(page)

    def assert_smooth_values(self, values, label, min_total):
        total = max(values) - min(values)
        if total < min_total:
            return
        steps = [abs(values[position + 1] - values[position]) for position in range(len(values) - 1)]
        self.assertLess(max(steps), total * 0.85, f"{label} jumped {max(steps):.1f} px of {total:.1f} px")
        middle = {round(value, 1) for value in values if min(values) + 1 < value < max(values) - 1}
        self.assertGreaterEqual(len(middle), 2, f"{label} had no intermediate frame: {values}")

    def assert_smooth_widths(self, frames, label):
        self.assertGreaterEqual(len(frames), 4, label)
        for index in range(len(frames[0]["widths"])):
            values = [frame["widths"][index] for frame in frames]
            self.assert_smooth_values(values, f"{label}: action {index}", 15)

    def assert_smooth_bodies(self, frames, label, actions=None):
        self.assertGreaterEqual(len(frames), 4, label)
        indexes = range(len(frames[0]["bodies"])) if actions is None else actions
        for index in indexes:
            values = [frame["bodies"][index] for frame in frames]
            total = max(values) - min(values)
            if total < 2:
                continue
            steps = [abs(values[position + 1] - values[position]) for position in range(len(values) - 1)]
            self.assertLess(max(steps), total * 0.85, f"{label}: action {index} label jumped {max(steps):.1f} px of {total:.1f} px")
            middle = {round(value, 1) for value in values if min(values) + 0.5 < value < max(values) - 0.5}
            self.assertGreaterEqual(len(middle), 2, f"{label}: action {index} label had no intermediate frame: {values}")

    def assert_no_gap(self, frames, side, label):
        for frame in frames:
            if abs(frame["x"]) <= 1:
                continue
            if side == "start":
                gap = max(0, frame["face"]["left"] - frame["acts"]["right"])
            else:
                gap = max(0, frame["acts"]["left"] - frame["face"]["right"])
            self.assertLessEqual(gap, 1.0, f"{label}: gap {gap:.1f} px at x {frame['x']}")

    def test_each_state_shows_its_content(self):
        for state in STATES:
            with self.subTest(state=state):
                page = self.open(state)
                section = page.locator(f'section[data-state="{state}"]')
                expect(section).to_be_visible()
                if state == "rest":
                    expect(section.locator(".swipe-row")).to_have_count(6)
                    expect(section.locator(".swipe-row").first).to_contain_text("Water the plants")
                elif state == "revealed":
                    row = section.locator(".swipe-row").nth(1)
                    expect(row.get_by_role("button", name="Done")).to_be_visible()
                    expect(row.get_by_role("button", name="Later")).to_be_visible()
                    self.assertAlmostEqual(row.evaluate("el => parseFloat(el.style.getPropertyValue('--x'))"), 152, delta=0.5)
                elif state == "action-menu":
                    expect(section.get_by_role("menu", name="Later")).to_be_visible()
                    expect(section.get_by_role("menuitem")).to_have_count(4)
                elif state == "revealed-end":
                    row = section.locator(".swipe-row").nth(1)
                    expect(row.get_by_role("button", name="Delete")).to_be_visible()
                    self.assertAlmostEqual(row.evaluate("el => parseFloat(el.style.getPropertyValue('--x'))"), -88, delta=0.5)
                elif state == "full-swipe":
                    row = section.locator(".swipe-row").nth(1)
                    expect(row).to_have_class(re.compile(r"\bfull\b"))
                    width = row.locator(".acts-end .act.first").evaluate("el => el.getBoundingClientRect().width")
                    self.assertGreater(width, 200)
                elif state == "deleted":
                    expect(section.locator(".undo-toast")).to_contain_text("Task deleted")
                    expect(section.get_by_role("button", name="Undo")).to_be_visible()
                elif state == "pointer":
                    expect(section.locator(".swipe-row")).to_have_count(4)
                    expect(section.get_by_role("button", name="More actions for Release checklist")).to_be_visible()
                elif state == "touch":
                    expect(section.locator("[data-line]")).to_have_text("Swipe a row to the left to snooze or delete.")
                    expect(section.locator(".mail-more").first).to_be_hidden()
                elif state == "touch-revealed":
                    row = section.locator(".swipe-row").first
                    expect(row.get_by_role("button", name="Snooze")).to_be_visible()
                    expect(row.get_by_role("button", name="Delete")).to_be_visible()
                    self.assertAlmostEqual(row.evaluate("el => parseFloat(el.style.getPropertyValue('--x'))"), -152, delta=0.5)
                elif state == "empty":
                    expect(section.locator(".inbox-empty")).to_be_visible()
                    expect(page.locator("#count")).to_have_text("0 remaining")
                elif state == "error":
                    expect(section.locator("[data-line]")).to_have_text("Error: Release checklist was not deleted. Try again.")
                elif state == "narrow-screen":
                    width = section.evaluate("el => el.parentElement.getBoundingClientRect().width")
                    self.assertAlmostEqual(width, 300, delta=1)
                    widths = section.locator(".swipe-row").first.locator(".act").evaluate_all("els => els.map(el => el.getBoundingClientRect().width)")
                    self.assertEqual([round(value) for value in widths], [76, 76])
                elif state == "slow-network":
                    expect(section.locator("[data-line]")).to_have_text("Still deleting. The row stays until the answer comes.")
                    button = section.locator(".swipe-row").first.locator(".act.first")
                    expect(button).to_have_text("Deleting…")
                    expect(button).to_be_disabled()
                elif state == "focus":
                    expect(section.locator(".mail-more").first).to_have_class(re.compile(r"\bring\b"))
                elif state == "undone":
                    expect(section.locator("[data-line]")).to_have_text("Restored Mira Chen.")
                self.check(page)

    def test_main_interaction_opens_and_runs_actions(self):
        for label, options in screens(self.playwright.devices):
            with self.subTest(screen=label):
                page = self.open("rest", options=options, reduced_motion="reduce")
                section = page.locator('section[data-state="rest"]')
                self.drag(page, section, 1, 110)
                revealed = page.locator('section[data-state="revealed"]')
                expect(revealed).to_be_visible()
                row = revealed.locator(".swipe-row").nth(1)
                expect(row).to_have_attribute("data-side", "start")
                row.get_by_role("button", name="Later").click()
                menu = page.locator('section[data-state="action-menu"] .later-menu')
                expect(menu).to_be_visible()
                menu.get_by_role("menuitem", name="Tomorrow").click()
                rest = page.locator('section[data-state="rest"]')
                expect(rest).to_be_visible()
                expect(rest.locator(".swipe-row").nth(1)).to_contain_text("Later: tomorrow")
                self.drag(page, rest, 0, -110)
                end = page.locator('section[data-state="revealed-end"]')
                expect(end).to_be_visible()
                row0 = end.locator(".swipe-row").first
                row0.get_by_role("button", name="Delete").click()
                deleted = page.locator('section[data-state="deleted"]')
                expect(deleted).to_be_visible()
                expect(deleted.locator(".undo-toast")).to_contain_text("Task deleted")
                deleted.get_by_role("button", name="Undo").click()
                rest = page.locator('section[data-state="rest"]')
                expect(rest).to_be_visible()
                expect(rest.locator(".swipe-row").first).to_contain_text("Water the plants")
                self.check(page)

                inbox = self.open("touch", options=options, reduced_motion="reduce")
                touch = inbox.locator('section[data-state="touch"]')
                self.drag(inbox, touch, 0, -110)
                revealed_mail = inbox.locator('section[data-state="touch-revealed"]')
                expect(revealed_mail).to_be_visible()
                mail_row = revealed_mail.locator(".swipe-row").first
                mail_row.get_by_role("button", name="Delete").click()
                touch = inbox.locator('section[data-state="touch"]')
                expect(touch).to_be_visible()
                expect(touch.locator("[data-line]")).to_contain_text("Deleted Mira Chen.")
                touch.get_by_role("button", name="Undo").click()
                undone = inbox.locator('section[data-state="undone"]')
                expect(undone).to_be_visible()
                expect(undone.locator("[data-line]")).to_contain_text("Restored Mira Chen.")
                self.check(inbox)

    def test_drag_past_60_percent_moves_actions_without_a_jump(self):
        cases = (
            ("task start", "revealed", 1, "start", 1, 152, 0),
            ("task end", "revealed-end", 1, "end", -1, -88, 0),
            ("inbox", "touch-revealed", 0, "end", -1, -152, 1),
        )
        for label, state, index, side, direction, base, first_index in cases:
            page = self.open(state)
            section = page.locator(f'section[data-state="{state}"]')
            row = section.locator(".swipe-row").nth(index)
            width = row.bounding_box()["width"]
            threshold = width * 0.6
            near_x = direction * (threshold - 4)
            forward_x = direction * (threshold + 4)
            reverse_x = near_x
            start_x, start_y = self.start_point(row)
            self.start_sampling(page, state, index, side)
            page.evaluate("() => { window.__phase = 'pre'; }")
            page.mouse.move(start_x, start_y)
            page.mouse.down()
            travel = near_x - base
            steps = max(1, round(abs(travel) / 12))
            for step in range(1, steps + 1):
                page.mouse.move(start_x + travel * step / steps, start_y)
                self.next_frame(page)
            self.next_frame(page)
            baseline = self.read_frame(page, state, index, side)
            self.assertFalse(baseline["full"])
            page.evaluate("() => { window.__phase = 'forward'; }")
            page.mouse.move(start_x + (forward_x - base), start_y)
            self.wait_for_transitions(page)
            forward_post = page.evaluate("""([x]) => window.__frames.filter(frame =>
                frame.phase === 'forward' && frame.full && Math.abs(frame.x - x) < 1)""", [forward_x])
            forward_frames = [baseline] + forward_post
            bodies = page.evaluate("""([state, index, side]) => {
                const row = document.querySelector(`section[data-state="${state}"]`).querySelectorAll('.swipe-row')[index];
                const acts = row.querySelector(side === 'start' ? '.acts-start' : '.acts-end');
                const first = acts.querySelector('.act.first');
                const body = first.querySelector('.act-body').getBoundingClientRect();
                const label = first.querySelector('.act-label').getBoundingClientRect();
                const icon = first.querySelector('i');
                const iconBox = icon ? icon.getBoundingClientRect() : label;
                const actsBox = acts.getBoundingClientRect();
                return {
                    bodyCenter: body.left + body.width / 2,
                    labelCenter: label.left + label.width / 2,
                    iconCenter: iconBox.left + iconBox.width / 2,
                    edge: side === 'start' ? body.left - actsBox.left : actsBox.right - body.right,
                };
            }""", [state, index, side])
            baseline_reverse = self.read_frame(page, state, index, side)
            page.evaluate("() => { window.__phase = 'back'; }")
            page.mouse.move(start_x + (reverse_x - base), start_y)
            self.wait_for_transitions(page)
            frames = page.evaluate("() => { window.__sampling = false; return window.__frames; }")
            page.mouse.up()
            reverse_post = [frame for frame in frames
                            if frame["phase"] == "back" and not frame["full"] and abs(frame["x"] - reverse_x) < 1]
            reverse_frames = [baseline_reverse] + reverse_post
            other_actions = [position for position in range(len(baseline["bodies"])) if position != first_index]
            with self.subTest(case=label, direction="forward"):
                self.assertTrue(any(frame["full"] for frame in forward_frames))
                self.assert_smooth_widths(forward_frames, f"{label} forward")
                self.assert_smooth_bodies(forward_frames, f"{label} forward", [first_index])
                if other_actions:
                    self.assert_smooth_bodies(forward_post, f"{label} forward", other_actions)
                self.assert_no_gap(forward_frames, side, f"{label} forward")
                self.assertLessEqual(abs(bodies["labelCenter"] - bodies["bodyCenter"]), 1)
                self.assertLessEqual(abs(bodies["iconCenter"] - bodies["bodyCenter"]), 1)
                self.assertAlmostEqual(bodies["edge"], 24, delta=1.5)
            with self.subTest(case=label, direction="reverse"):
                self.assertFalse(reverse_frames[-1]["full"])
                self.assert_smooth_widths(reverse_frames, f"{label} reverse")
                self.assert_smooth_bodies(reverse_frames, f"{label} reverse", [first_index])
                if other_actions:
                    self.assert_smooth_bodies(reverse_post, f"{label} reverse", other_actions)
                self.assert_no_gap(reverse_frames, side, f"{label} reverse")
            self.check(page)

    def actions_geometry(self, row, side):
        return row.evaluate("""(row, side) => {
            const acts = row.querySelector(side === 'start' ? '.acts-start' : '.acts-end');
            const rowBox = row.getBoundingClientRect();
            const actsBox = acts.getBoundingClientRect();
            const buttons = [...acts.querySelectorAll('.act')];
            return {
                x: parseFloat(row.style.getPropertyValue('--x')) || 0,
                full: row.classList.contains('full'),
                acts: actsBox.width,
                first: buttons.findIndex(button => button.classList.contains('first')),
                widths: buttons.map(button => button.getBoundingClientRect().width),
                bodies: buttons.map(button => {
                    const body = button.querySelector('.act-body').getBoundingClientRect();
                    return { left: body.left - rowBox.left, width: body.width };
                }),
                labels: buttons.map(button => button.querySelector('.act-label').getBoundingClientRect().left - rowBox.left),
            };
        }""", side)

    def test_release_past_60_percent_continues_the_leave_motion(self):
        cases = (
            ("task start", "revealed", 1, "start", 1, 152, "#rest", "rest", "returning", "row-return"),
            ("task end", "revealed-end", 1, "end", -1, -88, "#deleted", "deleted", "leaving", "row-out"),
            ("inbox", "touch-revealed", 0, "end", -1, -152, "#touch", "touch", "leaving", "row-out"),
        )
        for label, state, index, side, direction, base, hash_id, dest_state, motion_class, animation_name in cases:
            with self.subTest(case=label):
                page = self.open(state)
                section = page.locator(f'section[data-state="{state}"]')
                row = section.locator(".swipe-row").nth(index)
                width = row.bounding_box()["width"]
                target_x = direction * round(width * 0.64)
                start_x, start_y = self.start_point(row)
                self.start_sampling(page, dest_state, index, side)
                page.evaluate("() => { window.__phase = 'leave'; }")
                page.mouse.move(start_x, start_y)
                page.mouse.down()
                steps = 6
                for step in range(1, steps + 1):
                    page.mouse.move(start_x + (target_x - base) * step / steps, start_y)
                    self.next_frame(page)
                self.next_frame(page)
                page.evaluate("""([state, index]) => {
                    const row = document.querySelector(`section[data-state="${state}"]`).querySelectorAll('.swipe-row')[index];
                    row.getAnimations({ subtree: true }).forEach(animation => { animation.pause(); animation.currentTime = 32; });
                }""", [state, index])
                source = self.actions_geometry(row, side)
                self.assertTrue(source["full"])
                if len(source["widths"]) > 1:
                    first_width = source["widths"][source["first"]]
                    self.assertGreater(first_width, source["acts"] * 0.55)
                    self.assertLess(first_width, source["acts"] - 5)
                else:
                    body = source["bodies"][source["first"]]
                    self.assertLess(body["left"] + body["width"], width - 25)
                page.evaluate("""([dest_state, index]) => {
                    addEventListener('hashchange', () => {
                        const row = document.querySelector(`section[data-state="${dest_state}"]`).querySelectorAll('.swipe-row')[index];
                        row.getAnimations({ subtree: true }).forEach(animation => { animation.pause(); animation.currentTime = 0; });
                    }, { once: true });
                }""", [dest_state, index])
                page.mouse.up()
                page.wait_for_function("""([hash_id, dest_state, index, motion_class]) => {
                    const row = document.querySelector(`section[data-state="${dest_state}"]`).querySelectorAll('.swipe-row')[index];
                    return location.hash === hash_id && row && row.classList.contains(motion_class);
                }""", arg=[hash_id, dest_state, index, motion_class])
                leaving = page.locator(f'section[data-state="{dest_state}"] .swipe-row').nth(index)
                facts = leaving.evaluate("""el => ({
                    x: parseFloat(el.style.getPropertyValue('--x')) || 0,
                    from: parseFloat(el.style.getPropertyValue('--from')) || 0,
                    to: parseFloat(el.style.getPropertyValue('--to')) || 0,
                    animation: getComputedStyle(el.querySelector('.row-face')).animationName,
                    motion: el.classList.contains('returning') ? 'returning' : el.classList.contains('leaving') ? 'leaving' : '',
                    full: el.classList.contains('full'),
                })""")
                self.assertEqual(facts["motion"], motion_class)
                self.assertIn(animation_name, facts["animation"])
                if motion_class == "leaving":
                    self.assertAlmostEqual(facts["x"], source["x"], delta=2)
                    self.assertAlmostEqual(facts["to"], -width, delta=1)
                    self.assertTrue(facts["full"])
                else:
                    self.assertAlmostEqual(facts["from"], source["x"], delta=2)
                    self.assertAlmostEqual(facts["x"], 0, delta=1)
                release_frames = self.animation_frames(page, dest_state, index, side)
                self.assertGreaterEqual(len(release_frames), 4, label)
                for position, width_at_source in enumerate(source["widths"]):
                    self.assertAlmostEqual(release_frames[0]["widths"][position], width_at_source, delta=2, msg=f"{label}: action {position} width jumped at release")
                for position, body_at_source in enumerate(source["bodies"]):
                    self.assertAlmostEqual(release_frames[0]["bodies"][position], body_at_source["left"], delta=2, msg=f"{label}: action {position} label jumped at release")
                first = source["first"]
                release_labels = [frame["labels"][first] for frame in release_frames]
                self.assertAlmostEqual(release_labels[0], source["labels"][first], delta=1, msg=f"{label}: label jumped at release")
                travel = release_labels[-1] - release_labels[0]
                if abs(travel) > 1:
                    forward = 1 if travel > 0 else -1
                    for position in range(len(release_labels) - 1):
                        movement = (release_labels[position + 1] - release_labels[position]) * forward
                        self.assertGreaterEqual(movement, -0.1, f"{label}: label moved backward from {release_labels[position]:.2f} to {release_labels[position + 1]:.2f} at {release_frames[position + 1]['time']} ms")
                    middle = {round(value, 1) for value in release_labels if min(release_labels) + 0.5 < value < max(release_labels) - 0.5}
                    self.assertGreaterEqual(len(middle), 1, f"{label}: label had no intermediate frame: {release_labels}")
                self.assert_smooth_widths(release_frames, f"{label} release")
                self.assert_smooth_bodies(release_frames, f"{label} release")
                self.check(page)

    def test_reduced_motion_has_no_action_animation(self):
        page = self.open("revealed", reduced_motion="reduce")
        section = page.locator('section[data-state="revealed"]')
        row = section.locator(".swipe-row").nth(1)
        durations = page.evaluate("""([state, index]) => {
            const row = document.querySelector(`section[data-state="${state}"]`).querySelectorAll('.swipe-row')[index];
            const act = row.querySelector('.acts-start .act');
            const body = act.querySelector('.act-body');
            return [getComputedStyle(act).transitionDuration, getComputedStyle(body).transitionDuration];
        }""", ["revealed", 1])
        for value in durations:
            for part in value.split(","):
                part = part.strip()
                number = float(part[:-2]) / 1000 if part.endswith("ms") else float(part[:-1])
                self.assertEqual(number, 0)
        width = row.bounding_box()["width"]
        x, y = self.start_point(row)
        page.mouse.move(x, y)
        page.mouse.down()
        page.mouse.move(x + (width * 0.65 - 152), y, steps=4)
        facts = page.evaluate("""([state, index]) => {
            const row = document.querySelector(`section[data-state="${state}"]`).querySelectorAll('.swipe-row')[index];
            const acts = row.querySelector('.acts-start');
            const first = acts.querySelector('.act.first');
            return {
                full: row.classList.contains('full'),
                width: first.getBoundingClientRect().width,
                acts: acts.getBoundingClientRect().width,
                running: document.getAnimations().filter(animation => animation.playState === 'running').length,
            };
        }""", ["revealed", 1])
        self.assertTrue(facts["full"])
        self.assertAlmostEqual(facts["width"], facts["acts"], delta=1)
        self.assertEqual(facts["running"], 0)
        page.mouse.up()
        self.check(page)


if __name__ == "__main__":
    unittest.main()
