import importlib
import os
import unittest

# Tests run against change.py. Set TARGET=fixed to run them against the worked answer.
code = importlib.import_module(os.environ.get("TARGET", "change"))


class ChangeTests(unittest.TestCase):
    def test_day_team(self):
        self.assertTrue(code.is_working(9))
        self.assertFalse(code.is_working(17))

    def test_early_team(self):
        self.assertTrue(code.is_working(6, start=5, end=13))
        self.assertFalse(code.is_working(14, start=5, end=13))


if __name__ == "__main__":
    unittest.main()
