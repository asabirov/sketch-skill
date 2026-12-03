"""Browser checks of the catalog variation with-sets, in the headless Chromium of Playwright.

Each click path of the owner's notes of round rev_f0aa489babfa has a check: the picture of a set
opens its page, View all sets opens the page with all the sets, the page of an item has the parts
of its source, and the foot of the table is the pager of data/table-pager.

Install: pip install -r requirements-dev.txt && python3 -m playwright install chromium
Without Playwright or its browser, these tests skip. With REQUIRE_BROWSER_TESTS=1, they fail instead.
"""
import os
import pathlib
import unittest

try:
    from playwright.sync_api import Error as PlaywrightError
    from playwright.sync_api import expect, sync_playwright
except ImportError:
    sync_playwright = None

ROOT = pathlib.Path(__file__).parents[1]
SKETCH = (ROOT / "library" / "data" / "catalog" / "sketch-with-sets.html").as_uri()
REQUIRED = os.environ.get("REQUIRE_BROWSER_TESTS") == "1"
WIDTHS = (390, 1280)


def skip_or_fail(reason):
    if REQUIRED:
        raise RuntimeError(f"REQUIRE_BROWSER_TESTS=1, but {reason}")
    raise unittest.SkipTest(reason)


class CatalogWithSetsBrowserTest(unittest.TestCase):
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

    def open(self, state, width):
        context = self.browser.new_context(viewport={"width": width, "height": 900})
        self.addCleanup(context.close)
        page = context.new_page()
        self.errors = []
        page.on("pageerror", lambda error: self.errors.append(str(error)))
        page.goto(f"{SKETCH}#{state}")
        return page

    def section(self, page, state):
        return page.locator(f'[data-state="{state}"]')

    def test_the_picture_and_the_logos_of_a_set_open_its_page(self):
        for width in WIDTHS:
            for target in (".sets_kind", ".sets_marks .sketch-avatar", ".sets_art", "strong"):
                with self.subTest(width=width, target=target):
                    page = self.open("with-sets-catalog", width)
                    expect(self.section(page, "with-sets-catalog").locator("h1")).to_be_visible()
                    card = self.section(page, "with-sets-catalog").locator(".sets_card").nth(1)
                    # The link of the card covers its logos, so a click on a logo lands on that link.
                    card.locator(target).first.click(force=True)
                    expect(page).to_have_url(f"{SKETCH}#with-sets-set-page")
                    expect(self.section(page, "with-sets-set-page").locator("h1")).to_have_text("Most popular")
                    self.assertEqual(self.errors, [])

    def test_view_all_sets_opens_the_page_with_all_the_sets(self):
        for width in WIDTHS:
            with self.subTest(width=width):
                page = self.open("with-sets-catalog", width)
                self.section(page, "with-sets-catalog").get_by_role("link", name="View all sets").click()
                expect(page).to_have_url(f"{SKETCH}#with-sets-all-sets")
                all_page = self.section(page, "with-sets-all-sets")
                expect(all_page.locator("h1")).to_have_text("All sets")
                expect(all_page.locator("h1")).to_be_visible()
                expect(all_page.locator(".sets_card")).to_have_count(6)
                # A set of this page opens its page, and the back link returns to the page of all the sets.
                all_page.locator(".sets_card").nth(3).locator(".sets_kind").click(force=True)
                expect(page).to_have_url(f"{SKETCH}#with-sets-set-page")
                set_page = self.section(page, "with-sets-set-page")
                expect(set_page.locator("h1")).to_have_text("For a team")
                set_page.get_by_role("link", name="All sets").click()
                expect(page).to_have_url(f"{SKETCH}#with-sets-all-sets")
                self.assertEqual(self.errors, [])

    def test_the_page_of_an_item_has_the_parts_of_its_source(self):
        for width in WIDTHS:
            with self.subTest(width=width):
                page = self.open("with-sets-catalog", width)
                self.section(page, "with-sets-catalog").get_by_role("link", name="Starter kit").click()
                expect(page).to_have_url(f"{SKETCH}#with-sets-item-page")
                item = self.section(page, "with-sets-item-page")
                expect(item.locator("h1")).to_contain_text("Starter kit")
                for heading in ("Details", "How to redeem", "About Starter kit", "What do you get with this item?", "Rules", "Disclosures", "Explore all sets"):
                    expect(item.get_by_role("heading", name=heading)).to_be_visible()
                expect(item.locator(".sets_card")).to_have_count(3)
                item.get_by_role("link", name="View all sets").click()
                expect(page).to_have_url(f"{SKETCH}#with-sets-all-sets")
                self.assertEqual(self.errors, [])

    def test_the_foot_of_the_table_is_the_pager_of_the_pager_pattern(self):
        for width in WIDTHS:
            with self.subTest(width=width):
                page = self.open("with-sets-catalog", width)
                catalog = self.section(page, "with-sets-catalog")
                pager = catalog.locator(".pager")
                expect(pager.locator(".pager_count")).to_have_text("48 items")
                expect(pager.get_by_role("button", name="First page")).to_be_disabled()
                expect(pager.get_by_role("button", name="Previous page")).to_be_disabled()
                pager.get_by_role("button", name="Next page").click()
                expect(catalog.locator("[data-range]")).to_have_text("11 to 20 of 48")
                expect(pager.get_by_role("button", name="First page")).to_be_enabled()
                pager.get_by_role("button", name="Last page").click()
                expect(catalog.locator("[data-range]")).to_have_text("41 to 48 of 48")
                expect(pager.get_by_role("button", name="Next page")).to_be_disabled()
                expect(pager.get_by_role("button", name="Previous page")).to_be_focused()
                pager.get_by_role("button", name="First page").click()
                expect(catalog.locator("[data-range]")).to_have_text("1 to 10 of 48")
                self.assertEqual(self.errors, [])

    def test_the_pager_follows_the_filter_and_the_search(self):
        page = self.open("with-sets-filtered", 1280)
        filtered = self.section(page, "with-sets-filtered")
        expect(filtered.locator(".pager_count")).to_have_text("2 items")
        expect(filtered.locator(".pager_buttons")).to_be_hidden()
        page = self.open("with-sets-no-results", 1280)
        expect(self.section(page, "with-sets-no-results").locator(".pager")).to_be_hidden()
        self.assertEqual(self.errors, [])


if __name__ == "__main__":
    unittest.main()
