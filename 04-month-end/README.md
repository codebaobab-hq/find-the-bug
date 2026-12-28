# Monthly renewals

**What it should do:** Plans renew on the same day each month. If the month is too short, renew on its last day.

```diff
+from calendar import monthrange
 from datetime import date
 
 
+def next_month(day):
+    year, month = (day.year + 1, 1) if day.month == 12 else (day.year, day.month + 1)
+    return date(year, month, min(day.day, monthrange(year, month)[1]))
+
+
 def renewals(start, count):
-    """The next renewal dates. Only plans that start on the 1st to the 28th."""
+    """The next renewal dates, for a plan that starts on any day."""
     dates = []
-    year, month = start.year, start.month
+    current = start
     for _ in range(count):
-        year, month = (year + 1, 1) if month == 12 else (year, month + 1)
-        dates.append(date(year, month, start.day))
+        current = next_month(current)
+        dates.append(current)
     return dates
```

The author's tests are in [`test_change.py`](test_change.py), and they pass. Would you approve it?

<details><summary>Hint</summary>

The short-month test asks for one renewal. Ask for three.
</details>

<details><summary>The bug</summary>

Each date is worked out from the one before it. A plan that starts on 31 January renews on 28 February, and then on the 28th forever. The original day is lost.

**Remember:** Work repeated dates out from the original start, not from the last result. Small losses add up when each step feeds the next.

See it fail with `python3 -m unittest test_bug`. A working version is in [`fixed.py`](fixed.py).
</details>

**Ask the author:** A customer changes plan in February. Which day should they keep?
