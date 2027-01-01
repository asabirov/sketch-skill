import unittest

from email_code_signup_support import STATES, EmailCodeSignupBrowserCase


class EmailCodeSignupStatesBrowserTest(EmailCodeSignupBrowserCase):
    def test_each_state_opens_without_a_script_error_or_sideways_scroll(self):
        for width, height in ((390, 844), (1280, 800)):
            for state in STATES:
                with self.subTest(width=width, state=state):
                    page, errors = self.open({"viewport": {"width": width, "height": height}}, state)
                    self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), width)
                    self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
