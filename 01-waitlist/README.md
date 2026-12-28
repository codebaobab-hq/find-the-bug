# Tell the waitlist when seats open

**What it should do:** When seats open, email the people whose party fits, in the order they joined, and take them off the waitlist.

```diff
 def notify(waitlist, seats, send):
-    """Tell the first person in line that seats are open."""
-    if waitlist and waitlist[0]["party"] <= seats:
-        send(waitlist.pop(0)["email"])
+    """Tell everyone whose party fits, in the order they joined."""
+    for person in waitlist:
+        if person["party"] <= seats:
+            send(person["email"])
+            waitlist.remove(person)
```

The author's tests are in [`test_change.py`](test_change.py), and they pass. Would you approve it?

<details><summary>Hint</summary>

The test has one person who fits. Try two in a row.
</details>

<details><summary>The bug</summary>

The loop removes people from the list it is walking through. After Ana is removed, Ben moves into her place and the loop steps past him. Every second match is skipped, with no error.

**Remember:** Loop over a copy, or build a new list of the people who stay.

See it fail with `python3 -m unittest test_bug`. A working version is in [`fixed.py`](fixed.py).
</details>

**Ask the author:** Should everyone who fits be told, or only as many people as there are seats?
