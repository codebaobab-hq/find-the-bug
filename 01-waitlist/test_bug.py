import importlib
import os
import unittest

# Tests run against change.py. Set TARGET=fixed to run them against the worked answer.
code = importlib.import_module(os.environ.get("TARGET", "change"))


class BugTests(unittest.TestCase):
    def test_two_people_in_a_row_are_both_told(self):
        waitlist = [{"email": "ana@example.com", "party": 2}, {"email": "ben@example.com", "party": 2}]
        sent = []
        code.notify(waitlist, 4, sent.append)
        self.assertEqual(sent, ["ana@example.com", "ben@example.com"])
        self.assertEqual(waitlist, [])


if __name__ == "__main__":
    unittest.main()
