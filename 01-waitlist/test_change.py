import importlib
import os
import unittest

# Tests run against change.py. Set TARGET=fixed to run them against the worked answer.
code = importlib.import_module(os.environ.get("TARGET", "change"))


class ChangeTests(unittest.TestCase):
    def test_a_party_that_fits_is_told_and_removed(self):
        waitlist = [{"email": "ana@example.com", "party": 2}, {"email": "ben@example.com", "party": 6}]
        sent = []
        code.notify(waitlist, 4, sent.append)
        self.assertEqual(sent, ["ana@example.com"])
        self.assertEqual([p["email"] for p in waitlist], ["ben@example.com"])


if __name__ == "__main__":
    unittest.main()
