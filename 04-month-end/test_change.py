import importlib
import os
import unittest
from datetime import date

# Tests run against change.py. Set TARGET=fixed to run them against the worked answer.
code = importlib.import_module(os.environ.get("TARGET", "change"))


class ChangeTests(unittest.TestCase):
    def test_same_day_each_month(self):
        self.assertEqual(code.renewals(date(2026, 11, 15), 2), [date(2026, 12, 15), date(2027, 1, 15)])

    def test_a_short_month_uses_its_last_day(self):
        self.assertEqual(code.renewals(date(2026, 1, 31), 1), [date(2026, 2, 28)])


if __name__ == "__main__":
    unittest.main()
