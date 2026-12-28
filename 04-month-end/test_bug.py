import importlib
import os
import unittest
from datetime import date

# Tests run against change.py. Set TARGET=fixed to run them against the worked answer.
code = importlib.import_module(os.environ.get("TARGET", "change"))


class BugTests(unittest.TestCase):
    def test_the_day_comes_back_after_a_short_month(self):
        self.assertEqual(
            code.renewals(date(2026, 1, 31), 3),
            [date(2026, 2, 28), date(2026, 3, 31), date(2026, 4, 30)],
        )


if __name__ == "__main__":
    unittest.main()
