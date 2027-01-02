import os
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parent))

try:
    from playwright.sync_api import Error as PlaywrightError
    from playwright.sync_api import expect, sync_playwright
except ImportError:
    sync_playwright = None

from browser_fonts import GEIST_FONT_FACE, wait_for_geist

ROOT = pathlib.Path(__file__).parents[1]
CHECKLIST = (ROOT / "patterns" / "onboarding" / "first-steps-checklist" / "sketch.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"
PHONE = [(390, 844), (844, 390)]
SIZES = [(390, 844), (844, 390), (820, 1180), (1280, 800), (1920, 1080), (360, 800), (466, 678), (984, 1016), (1536, 864), (2560, 1440)]
DEVICES = ["Galaxy Z Fold 7", "Galaxy Z Fold 7 Cover", "Galaxy Z Flip 7", "Galaxy Z Flip 7 Cover"]
DUO = [(466, 678), (890, 626)]
CLS_OBSERVER = """
window.checklist_cls = 0;
new PerformanceObserver(list => {
  for (const entry of list.getEntries()) if (!entry.hadRecentInput) window.checklist_cls += entry.value;
}).observe({ type: 'layout-shift', buffered: true });
"""


def screens(devices):
    if os.environ.get("UI_MATRIX") != "full":
        return [(f"{w}x{h}", {"viewport": {"width": w, "height": h}}) for w, h in PHONE]
    touch = {"device_scale_factor": 3, "is_mobile": True, "has_touch": True}
    return (
        [(f"{w}x{h}", {"viewport": {"width": w, "height": h}}) for w, h in SIZES]
        + [(name, devices[name]) for name in DEVICES]
        + [(f"iPhone Duo {w}x{h}", {"viewport": {"width": w, "height": h}, **touch}) for w, h in DUO]
    )


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class FirstStepsChecklistBrowserTest(unittest.TestCase):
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

    def open(self, state, options):
        context = self.browser.new_context(**options, timezone_id="UTC")
        self.addCleanup(context.close)
        context.add_init_script(CLS_OBSERVER)
        context.add_init_script(GEIST_FONT_FACE)
        page = context.new_page()
        self.errors = []
        page.on("pageerror", lambda error: self.errors.append(str(error)))
        page.goto(f"{CHECKLIST}#{state}")
        wait_for_geist(page)
        page.wait_for_function("() => window.initSketch")
        page.evaluate("() => document.fonts.ready.then(() => new Promise(requestAnimationFrame)).then(() => new Promise(requestAnimationFrame)).then(() => { window.checklist_cls = 0; })")
        return page

    def assert_page(self, page):
        facts = page.evaluate("() => ({ sideways: document.documentElement.scrollWidth > innerWidth, cls: window.checklist_cls })")
        self.assertFalse(facts["sideways"])
        self.assertLess(facts["cls"], 0.1)

    def test_a_reopened_ticked_task_has_a_note_and_action(self):
        for name, options in screens(self.playwright.devices):
            with self.subTest(screen=name):
                page = self.open("checked", options)
                section = page.locator('section[data-state="checked"]')
                section.locator('[data-check="space"]').uncheck()
                opener = section.locator('[data-key="open-space"]')
                expect(opener).to_be_visible()
                opener.click()
                expect(section.locator(".fsc_task.open .fsc_note p").first).to_have_text("Name the workspace and choose its address.")
                expect(section.locator(".fsc_task.open .fsc_note .sketch-button")).to_have_text("Create")
                self.assert_page(page)
                self.assertEqual(self.errors, [])

    def test_fold_hides_the_empty_and_loading_bodies(self):
        for name, options in screens(self.playwright.devices):
            for state, body in (("empty", ".fsc_empty"), ("loading", ".fsc_list")):
                with self.subTest(screen=name, state=state):
                    page = self.open(state, options)
                    section = page.locator(f'section[data-state="{state}"]')
                    fold = section.locator('[data-key="fold"]')
                    fold.click()
                    expect(fold).to_have_attribute("aria-expanded", "false")
                    expect(fold).to_contain_text("Show")
                    expect(section.locator(body)).to_be_hidden()
                    self.assert_page(page)
                    self.assertEqual(self.errors, [])

    def test_focus_moves_when_a_completed_row_leaves_the_open_list(self):
        for name, options in screens(self.playwright.devices):
            with self.subTest(screen=name):
                page = self.open("default", options)
                section = page.locator('section[data-state="default"]')
                invite = section.locator('[data-check="invite"]')
                invite.focus()
                invite.check()
                expect(section.locator('[data-check="invite"]')).to_have_count(0)
                self.assertEqual(page.evaluate("() => document.activeElement.dataset.key"), "check-repo")
                two = section.locator('[data-check="two"]')
                two.focus()
                two.check()
                expect(section.locator('[data-check="two"]')).to_have_count(0)
                self.assertEqual(page.evaluate("() => document.activeElement.dataset.key"), "done-row")
                self.assert_page(page)
                self.assertEqual(self.errors, [])

    def test_a_click_near_the_edge_of_the_check_box_area_ticks_the_task(self):
        for name, options in screens(self.playwright.devices):
            with self.subTest(screen=name):
                page = self.open("default", options)
                section = page.locator('section[data-state="default"]')
                area = section.locator('[data-check="invite"]').locator("xpath=..")
                area.click(position={"x": 2, "y": 2})
                expect(section.locator(".fsc_title p")).to_have_text("2 of 4 done")
                self.assert_page(page)
                self.assertEqual(self.errors, [])

    def test_the_whole_check_box_label_takes_the_press(self):
        for name, options in (
            ("390x844", {"viewport": {"width": 390, "height": 844}}),
            ("1280x800", {"viewport": {"width": 1280, "height": 800}}),
        ):
            with self.subTest(screen=name):
                page = self.open("default", options)
                section = page.locator('section[data-state="default"]')
                hits = section.evaluate("""section => [...section.querySelectorAll('.fsc_box')].map(box => {
                    const r = box.getBoundingClientRect();
                    const input = box.querySelector('input');
                    return [r.left + 1, r.left + r.width / 2, r.right - 1].map(x => {
                        const hit = document.elementFromPoint(x, r.top + r.height / 2);
                        return hit === box ? 'label' : hit === input ? 'checkbox' : hit ? hit.className : 'none';
                    });
                })""")
                for index, label_hits in enumerate(hits):
                    for edge, hit in zip(("left", "middle", "right"), label_hits):
                        self.assertIn(hit, ("label", "checkbox"), f"step {index} {edge}: {hit}")
                self.assert_page(page)
                self.assertEqual(self.errors, [])


if __name__ == "__main__":
    unittest.main()
