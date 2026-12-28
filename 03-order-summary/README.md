# Lighter order summary

**What it should do:** The order summary builds a list of prices only to add them up. Use less memory on large orders.

```diff
 def summary(lines):
-    prices = [line["price"] * line["quantity"] for line in lines]
+    prices = (line["price"] * line["quantity"] for line in lines)
     return {"total": sum(prices), "largest": max(prices, default=0)}
```

The author's tests are in [`test_change.py`](test_change.py), and they pass. Would you approve it?

<details><summary>Hint</summary>

Two characters changed. What can you do with a list that you cannot do with a generator?
</details>

<details><summary>The bug</summary>

A generator can be read only once. `sum` uses it up, so `max` sees nothing and returns its default of 0. The default hides what would have been an error.

**Remember:** Changing a list to a generator is safe only if it is read once.

See it fail with `python3 -m unittest test_bug`. A working version is in [`fixed.py`](fixed.py).
</details>

**Ask the author:** Was memory really the problem here? How would you find out?
