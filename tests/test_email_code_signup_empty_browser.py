import unittest

from email_code_signup_support import EmailCodeSignupBrowserCase, expect


class EmailCodeSignupEmptyBrowserTest(EmailCodeSignupBrowserCase):
    def test_send_code_with_an_empty_field_opens_the_error_state(self):
        for label, options in self.screens():
            with self.subTest(screen=label):
                page, errors = self.open(options, "centered-email")
                section = page.locator('section[data-state="centered-email"]')
                button = section.get_by_role("button", name="Send code", exact=True)
                expect(button).to_be_enabled()
                button.click()
                error = page.locator('section[data-state="centered-error"]')
                expect(error).to_be_visible()
                expect(error.get_by_role("alert")).to_have_text("Error: Enter an address like name@example.com.")
                expect(error.get_by_label("Email")).to_have_value("")
                self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), page.evaluate("innerWidth"))
                self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
