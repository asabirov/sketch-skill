import unittest

from email_code_signup_support import EmailCodeSignupBrowserCase, expect


class EmailCodeSignupInvalidBrowserTest(EmailCodeSignupBrowserCase):
    def test_an_invalid_address_stays_in_the_error_field(self):
        address = "misspelled@example"
        for label, options in self.screens():
            with self.subTest(screen=label):
                page, errors = self.open(options, "centered-email")
                section = page.locator('section[data-state="centered-email"]')
                section.get_by_label("Email").fill(address)
                section.get_by_role("button", name="Send code", exact=True).click()
                error = page.locator('section[data-state="centered-error"]')
                expect(error).to_be_visible()
                expect(error.get_by_role("alert")).to_have_text("Error: Enter an address like name@example.com.")
                expect(error.get_by_label("Email")).to_have_value(address)
                expect(error.get_by_label("Email")).to_have_attribute("aria-invalid", "true")
                self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
