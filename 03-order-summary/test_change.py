import importlib
import os
import unittest

# Tests run against change.py. Set TARGET=fixed to run them against the worked answer.
code = importlib.import_module(os.environ.get("TARGET", "change"))


class ChangeTests(unittest.TestCase):
    def test_total(self):
        lines = [{"price": 5, "quantity": 2}, {"price": 30, "quantity": 1}]
        self.assertEqual(code.summary(lines)["total"], 40)

    def test_empty_order(self):
        self.assertEqual(code.summary([]), {"total": 0, "largest": 0})


if __name__ == "__main__":
    unittest.main()
