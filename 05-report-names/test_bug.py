import importlib
import os
import unittest

# Tests run against change.py. Set TARGET=fixed to run them against the worked answer.
code = importlib.import_module(os.environ.get("TARGET", "change"))


class BugTests(unittest.TestCase):
    def test_letters_before_the_dot_are_kept(self):
        self.assertEqual(code.title("refunds.csv"), "refunds")
        self.assertEqual(code.title("topics.csv"), "topics")


if __name__ == "__main__":
    unittest.main()
