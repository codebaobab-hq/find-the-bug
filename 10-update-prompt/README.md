# Ask people to update

**What it should do:** Ask people to update when their app is older than the oldest version we support.

```diff
 def needs_update(installed, minimum):
-    """Any other version has to update."""
-    return installed != minimum
+    """Whether the installed version is older than the minimum."""
+    return installed < minimum
```

The author's tests are in [`test_change.py`](test_change.py), and they pass. Would you approve it?

<details><summary>Hint</summary>

What comes after 2.9?
</details>

<details><summary>The bug</summary>

The versions are compared as text, letter by letter. `"2.10.0"` sorts before `"2.9.0"` because `1` comes before `9`. People on the newest version are told to update, and people on the old one are not.

**Remember:** Turn versions into numbers before comparing. Nothing breaks until the first two-digit release, which may be a year away.

See it fail with `python3 -m unittest test_bug`. A working version is in [`fixed.py`](fixed.py).
</details>

**Ask the author:** What should happen with a version such as `2.4.0-beta`?
