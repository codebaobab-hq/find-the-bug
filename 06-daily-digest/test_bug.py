import importlib
import os
import unittest

# Tests run against change.py. Set TARGET=fixed to run them against the worked answer.
code = importlib.import_module(os.environ.get("TARGET", "change"))


class BugTests(unittest.TestCase):
    def test_updates_that_arrive_mixed_are_all_kept(self):
        updates = [
            {"project": "web", "text": "New footer"},
            {"project": "app", "text": "Dark mode"},
            {"project": "web", "text": "Faster search"},
        ]
        self.assertEqual(code.digest(updates), {"web": ["New footer", "Faster search"], "app": ["Dark mode"]})


if __name__ == "__main__":
    unittest.main()
