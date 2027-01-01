import unittest

import email_code_signup_support as email_support


class EmailCodeSignupAddressGroupDTest(email_support.EmailCodeSignupAddressCase):
    SCREEN_SLICE = slice(12, 16)


if __name__ == "__main__":
    unittest.main()
