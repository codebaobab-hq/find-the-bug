# Flag tickets that wait too long

**What it should do:** Flag a support ticket when it has waited more than four hours for a reply.

```diff
+LIMIT_HOURS = 4
+
+
 def waiting_hours(opened, now):
     return round((now - opened).total_seconds() / 3600, 1)
+
+
+def is_late(opened, now):
+    """Whether a ticket has waited more than four hours."""
+    return (now - opened).seconds > LIMIT_HOURS * 3600
```

The author's tests are in [`test_change.py`](test_change.py), and they pass. Would you approve it?

<details><summary>Hint</summary>

Try a ticket opened yesterday. Then compare the new function with the one above it.
</details>

<details><summary>The bug</summary>

`timedelta.seconds` is only the part left over after whole days. A ticket that waited 25 hours reports one hour, so the oldest tickets are the ones that lose their flag.

**Remember:** `total_seconds()` is the whole duration. The correct call was already in the file, a few lines up.

See it fail with `python3 -m unittest test_bug`. A working version is in [`fixed.py`](fixed.py).
</details>

**Ask the author:** Should nights and weekends count towards the four hours?
