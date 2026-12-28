import importlib
import os
import unittest

# Tests run against change.py. Set TARGET=fixed to run them against the worked answer.
code = importlib.import_module(os.environ.get("TARGET", "change"))


class BugTests(unittest.TestCase):
    def test_largest_line(self):
        lines = [{"price": 5, "quantity": 2}, {"price": 30, "quantity": 1}]
        self.assertEqual(code.summary(lines)["largest"], 30)


if __name__ == "__main__":
    unittest.main()
