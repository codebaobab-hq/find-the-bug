import importlib
import os
import unittest

# Tests run against change.py. Set TARGET=fixed to run them against the worked answer.
code = importlib.import_module(os.environ.get("TARGET", "change"))


class ChangeTests(unittest.TestCase):
    def test_older_version(self):
        self.assertTrue(code.needs_update("2.3.1", "2.4.0"))

    def test_same_or_newer_version(self):
        self.assertFalse(code.needs_update("2.4.0", "2.4.0"))
        self.assertFalse(code.needs_update("3.0.0", "2.4.0"))


if __name__ == "__main__":
    unittest.main()
