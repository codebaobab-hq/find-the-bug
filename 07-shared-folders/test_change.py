import importlib
import os
import unittest

# Tests run against change.py. Set TARGET=fixed to run them against the worked answer.
code = importlib.import_module(os.environ.get("TARGET", "change"))


class ChangeTests(unittest.TestCase):
    def test_a_file_in_a_shared_folder(self):
        self.assertTrue(code.can_open("/plans/2026/budget.xlsx", ["/plans"]))

    def test_a_file_somewhere_else(self):
        self.assertFalse(code.can_open("/payroll/may.xlsx", ["/plans"]))


if __name__ == "__main__":
    unittest.main()
