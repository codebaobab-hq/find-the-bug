import importlib
import os
import unittest

# Tests run against change.py. Set TARGET=fixed to run them against the worked answer.
code = importlib.import_module(os.environ.get("TARGET", "change"))


class BugTests(unittest.TestCase):
    def test_every_rating_counts_the_same(self):
        self.assertEqual(code.course_rating({"Intro": [5] * 9, "Joins": [1]}), 4.6)


if __name__ == "__main__":
    unittest.main()
