import importlib
import os
import unittest

# Tests run against change.py. Set TARGET=fixed to run them against the worked answer.
code = importlib.import_module(os.environ.get("TARGET", "change"))


class ChangeTests(unittest.TestCase):
    def test_csv_is_hidden(self):
        self.assertEqual(code.title("orders-may.csv"), "orders-may")
        self.assertEqual(code.title("revenue.csv"), "revenue")

    def test_other_names_stay(self):
        self.assertEqual(code.title("readme"), "readme")


if __name__ == "__main__":
    unittest.main()
