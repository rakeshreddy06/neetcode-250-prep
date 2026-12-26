# LC #155 — Min Stack

**Problem Link:** [Min Stack (LeetCode #155)](https://leetcode.com/problems/min-stack/)  
**Pattern:** Stack (Pair `[value, current_min]`)  
**Difficulty:** Medium  
**Status:** ✅ Solved *(2026-12-24)*

---

## 🎯 Problem in Plain English

* Design a stack that supports `push`, `pop`, `top`, and `getMin` — **all in `O(1)` time**.

---

## 🧠 Core Mental Model & Invariant

* Store a pair **`[value, current_min]`** inside every stack slot!
* When you `pop()` the top slot, the slot underneath **already remembers** the previous minimum in `O(1)` time.
* **Invariant:** `self.arr[-1][1]` is always the smallest value among all items currently in `self.arr`.

```text
push(5) -> [[5, 5]]
push(2) -> [[5, 5], [2, 2]]
push(7) -> [[5, 5], [2, 2], [7, 2]]
pop()   -> [[5, 5], [2, 2]]   -> getMin() is 2 instantly!
```

---

## ⚡ Optimal Python Solution

* **Time Complexity:** `O(1)` for `push`, `pop`, `top`, and `getMin`.
* **Space Complexity:** `O(n)` overall to store `n` pushed pairs.

```python
class MinStack:

    def __init__(self):
        # Store [value, smallest_so_far] pairs in a list
        self.arr = []

    def push(self, value: int) -> None:
        # If the stack is empty, this first value is also the current min
        if not self.arr:
            # Always .append([value, value]), never overwrite self.arr = ...
            self.arr.append([value, value])
        else:
            # New min is whichever is smaller: new value or previous min
            curr_min = min(value, self.arr[-1][1])
            # Push the value paired with its snapshot of the running min
            self.arr.append([value, curr_min])

    def pop(self) -> None:
        # Remove the top pair; the slot below automatically restores the old min
        self.arr.pop()

    def top(self) -> int:
        # Index 0 of the top pair is the actual value
        return self.arr[-1][0]

    def getMin(self) -> int:
        # Index 1 of the top pair is the current minimum
        return self.arr[-1][1]
```

---

## ⚠️ Traps to Watch

1. **Append, don't overwrite:** use `self.arr.append([value, value])`, never `self.arr = [value, value]`.
2. **Use `min(value, self.arr[-1][1])`** to avoid flipping the `if`/`else` min comparison.
3. **Time vs Space:** every method is `O(1)` time, while total stack memory is `O(n)`.
