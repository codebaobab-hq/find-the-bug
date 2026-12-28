# Group the digest by project

**What it should do:** The daily email lists every update in one long block. Group the updates by project.

```diff
+from itertools import groupby
+
+
 def digest(updates):
-    return [update["text"] for update in updates]
+    """Updates for each project, in the order they arrived."""
+    return {
+        project: [update["text"] for update in group]
+        for project, group in groupby(updates, key=lambda update: update["project"])
+    }
```

The author's tests are in [`test_change.py`](test_change.py), and they pass. Would you approve it?

<details><summary>Hint</summary>

The test data is already in a helpful order. Real updates are not.
</details>

<details><summary>The bug</summary>

`itertools.groupby` starts a new group each time the key changes. When projects are mixed, `web` appears twice, and the second group replaces the first in the dictionary. Updates vanish from the email.

**Remember:** It is not the same as SQL `GROUP BY`. Sort first, or collect into a dictionary.

See it fail with `python3 -m unittest test_bug`. A working version is in [`fixed.py`](fixed.py).
</details>

**Ask the author:** If you sorted by project instead, what would happen to the order of the updates?
