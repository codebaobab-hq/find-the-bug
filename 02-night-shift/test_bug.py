import importlib
import os
import unittest

# Tests run against change.py. Set TARGET=fixed to run them against the worked answer.
code = importlib.import_module(os.environ.get("TARGET", "change"))


class BugTests(unittest.TestCase):
    def test_night_team(self):
        self.assertTrue(code.is_working(23, start=22, end=6))
        self.assertTrue(code.is_working(2, start=22, end=6))
        self.assertFalse(code.is_working(6, start=22, end=6))
        self.assertFalse(code.is_working(12, start=22, end=6))


if __name__ == "__main__":
    unittest.main()
