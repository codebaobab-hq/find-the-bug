import importlib
import os
import unittest

# Tests run against change.py. Set TARGET=fixed to run them against the worked answer.
code = importlib.import_module(os.environ.get("TARGET", "change"))


class ChangeTests(unittest.TestCase):
    def test_average(self):
        self.assertEqual(code.course_rating({"Intro": [5, 5], "Joins": [3, 4]}), 4.2)

    def test_no_ratings(self):
        self.assertIsNone(code.course_rating({"Intro": []}))


if __name__ == "__main__":
    unittest.main()
