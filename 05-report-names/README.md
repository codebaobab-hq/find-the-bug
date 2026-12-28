# Nicer report names

**What it should do:** Reports are listed by file name. Hide the `.csv` at the end.

```diff
 def title(filename):
-    return filename
+    """The file name without .csv at the end."""
+    return filename.rstrip(".csv")
```

The author's tests are in [`test_change.py`](test_change.py), and they pass. Would you approve it?

<details><summary>Hint</summary>

Try a report whose name ends in the letter s.
</details>

<details><summary>The bug</summary>

`rstrip` takes a set of characters, not a word. It removes every `.`, `c`, `s` and `v` from the end, so `refunds.csv` becomes `refund` and `topics.csv` becomes `topi`.

**Remember:** Check what a familiar-looking function really takes. `removesuffix` removes the exact ending, once.

See it fail with `python3 -m unittest test_bug`. A working version is in [`fixed.py`](fixed.py).
</details>

**Ask the author:** Which other string functions are easy to misread like this?
