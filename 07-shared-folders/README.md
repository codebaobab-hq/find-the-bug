# Open files in shared folders

**What it should do:** People can open any file inside a folder that was shared with them.

```diff
 def can_open(path, shared):
-    """Whether this exact file was shared."""
-    return path in shared
+    """Whether this file, or a folder it is in, was shared."""
+    return any(path.startswith(folder) for folder in shared)
```

The author's tests are in [`test_change.py`](test_change.py), and they pass. Would you approve it?

<details><summary>Hint</summary>

Think of another folder whose name starts with the same letters.
</details>

<details><summary>The bug</summary>

The check compares letters, not folders. Sharing `/plans` also opens `/plans-private`, because the text starts the same way.

**Remember:** Compare paths part by part. The same mistake happens with web addresses and domain names.

See it fail with `python3 -m unittest test_bug`. A working version is in [`fixed.py`](fixed.py).
</details>

**Ask the author:** The worked answer also refuses `..`. What about links that point outside the folder?
