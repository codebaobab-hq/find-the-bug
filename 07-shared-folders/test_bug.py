import importlib
import os
import unittest

# Tests run against change.py. Set TARGET=fixed to run them against the worked answer.
code = importlib.import_module(os.environ.get("TARGET", "change"))


class BugTests(unittest.TestCase):
    def test_a_folder_with_a_similar_name_stays_private(self):
        self.assertFalse(code.can_open("/plans-private/layoffs.docx", ["/plans"]))


if __name__ == "__main__":
    unittest.main()
