import unittest

import email_code_signup_support as email_support


class EmailCodeSignupAddressGroupCTest(email_support.EmailCodeSignupAddressCase):
    SCREEN_SLICE = slice(8, 12)


if __name__ == "__main__":
    unittest.main()
