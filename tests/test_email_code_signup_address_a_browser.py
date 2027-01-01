import unittest

import email_code_signup_support as email_support


class EmailCodeSignupAddressGroupATest(email_support.EmailCodeSignupAddressCase):
    SCREEN_SLICE = slice(0, 4)


if __name__ == "__main__":
    unittest.main()
