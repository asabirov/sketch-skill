import re
import unittest

from email_code_signup_support import PATTERN, STATES


class EmailCodeSignupRecordTest(unittest.TestCase):
    def test_the_centered_variation_lists_its_seven_states(self):
        record = (PATTERN / "pattern.md").read_text(encoding="utf-8")
        section = record.split("### `centered`", 1)[1].split("\n## ", 1)[0]
        states = section.split("#### States", 1)[1].split("#### Transitions", 1)[0]
        listed = re.findall(r"^- `([a-z0-9-]+)`:", states, re.M)
        self.assertEqual(tuple(listed), STATES)
        sketch = (PATTERN / "sketch-centered.html").read_text(encoding="utf-8")
        self.assertEqual(tuple(re.findall(r'data-state="([a-z0-9-]+)"', sketch)), STATES)


if __name__ == "__main__":
    unittest.main()
