import unittest

import email_code_signup_support as email_support


class EmailCodeSignupAddressGroupBTest(email_support.EmailCodeSignupAddressCase):
    SCREEN_SLICE = slice(4, 8)


if __name__ == "__main__":
    unittest.main()
