import importlib
import os
import unittest
from datetime import datetime

# Tests run against change.py. Set TARGET=fixed to run them against the worked answer.
code = importlib.import_module(os.environ.get("TARGET", "change"))


class ChangeTests(unittest.TestCase):
    def test_a_new_ticket_is_fine(self):
        self.assertFalse(code.is_late(datetime(2026, 5, 4, 9), datetime(2026, 5, 4, 11)))

    def test_five_hours_is_late(self):
        self.assertTrue(code.is_late(datetime(2026, 5, 4, 9), datetime(2026, 5, 4, 14)))


if __name__ == "__main__":
    unittest.main()
