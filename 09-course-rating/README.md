# Show one rating per course

**What it should do:** Each course has several lessons, and each lesson has its own rating. Show one average rating for the course.

```diff
 def lesson_ratings(lessons):
     """The average rating of each lesson that has one."""
     return {name: sum(stars) / len(stars) for name, stars in lessons.items() if stars}
+
+
+def course_rating(lessons):
+    """The average of every rating in the course, or None if there are none."""
+    ratings = lesson_ratings(lessons).values()
+    return round(sum(ratings) / len(ratings), 1) if ratings else None
```

The author's tests are in [`test_change.py`](test_change.py), and they pass. Would you approve it?

<details><summary>Hint</summary>

Every lesson in the test has the same number of ratings.
</details>

<details><summary>The bug</summary>

It averages the lesson averages. Nine people gave 5 and one gave 1, so the course should show 4.6. It shows 3.0, because the single rating counts as much as the other nine together.

**Remember:** An average of averages is right only when every group is the same size. Keep the sums and counts, and divide once.

See it fail with `python3 -m unittest test_bug`. A working version is in [`fixed.py`](fixed.py).
</details>

**Ask the author:** When would averaging the lessons equally be the better choice?
