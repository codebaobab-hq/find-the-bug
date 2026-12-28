# Support shifts

**What it should do:** Each support team has a start hour and an end hour. Show whether a team is working now.

```diff
-def is_working(hour):
-    """Every team works 9:00 to 17:00."""
-    return 9 <= hour < 17
+def is_working(hour, start=9, end=17):
+    """Whether a team that works from start to end is working at this hour."""
+    return start <= hour < end
```

The author's tests are in [`test_change.py`](test_change.py), and they pass. Would you approve it?

<details><summary>Hint</summary>

Which team is missing from the tests?
</details>

<details><summary>The bug</summary>

A night shift starts at 22 and ends at 6. No hour is both at least 22 and below 6, so the night team never shows as working.

**Remember:** When a range can wrap around, such as hours, weekdays or angles, test one that does.

See it fail with `python3 -m unittest test_bug`. A working version is in [`fixed.py`](fixed.py).
</details>

**Ask the author:** What should happen when start and end are the same hour?
