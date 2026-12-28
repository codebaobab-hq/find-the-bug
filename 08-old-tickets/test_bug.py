import importlib
import os
import unittest
from datetime import datetime

# Tests run against change.py. Set TARGET=fixed to run them against the worked answer.
code = importlib.import_module(os.environ.get("TARGET", "change"))


class BugTests(unittest.TestCase):
    def test_a_day_and_an_hour_is_late(self):
        self.assertTrue(code.is_late(datetime(2026, 5, 4, 9), datetime(2026, 5, 5, 10)))


if __name__ == "__main__":
    unittest.main()
