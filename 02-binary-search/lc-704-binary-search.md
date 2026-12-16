# LC #704 — Binary Search

**Problem Link:** [Binary Search (LeetCode #704)](https://leetcode.com/problems/binary-search/)
**Pattern:** Classic Binary Search
**Difficulty:** Easy
**Status:** ✅ Solved

---

## 🎯 Problem in Plain English

* You get a **sorted list** `nums` (small to big, no duplicates) and a number `target`.
* If `target` is inside `nums`, return its **index** (position).
* If `target` is not in `nums`, return **`-1`**.
* **Speed limit:** Must run in **`O(log n)`** time.

---

## 🧠 Core Mental Model

* **Aha! Moment:** Because `nums` is sorted, checking the middle element `nums[mid]` lets you safely throw away **half the remaining list** every single step!
* **Invariant:** If `target` exists in `nums`, it is guaranteed to sit inside the inclusive range `[left, right]`.

---

## 📐 ASCII Visual Trace

Example: `nums = [-1, 0, 3, 5, 9, 12]`, `target = 9`

```text
Step 1: left = 0, right = 5  ->  mid = (0 + 5) // 2 = 2
  Index:   0   1   2   3   4   5
  Value: [-1,  0,  3,  5,  9, 12]
           ^       ^           ^
         left     mid        right
  nums[2] = 3 < 9 (too small!) -> throw away 0..2, set left = mid + 1 = 3

Step 2: left = 3, right = 5  ->  mid = (3 + 5) // 2 = 4
  Index:   0   1   2   3   4   5
  Value: [-1,  0,  3,  5,  9, 12]
                       ^   ^   ^
                     left mid right
  nums[4] = 9 == 9 (MATCH!) -> return index 4!
```

---

## 🐢 Brute Force (Linear Scan)

* **Time:** `O(n)` (may check every number in the worst case)
* **Space:** `O(1)` (no extra memory)

```python
class Solution:
    def search(self, nums: list[int], target: int) -> int:
        # Walk through every index and value from left to right
        for idx, num in enumerate(nums):
            # If the current number matches target, return its index immediately
            if num == target:
                return idx
        # If the loop finishes without finding target, return -1
        return -1
```

---

## ⚡ Optimal Solution (Binary Search)

* **Time:** `O(log n)` (cuts the remaining search space in half every step)
* **Space:** `O(1)` (only 3 variables: `left`, `right`, `mid`)

```python
class Solution:
    def search(self, nums: list[int], target: int) -> int:
        # Start left pointer at the first index
        left = 0
        # Start right pointer at the last valid index
        right = len(nums) - 1

        # Keep searching as long as left has not crossed right (<= handles 1-element lists!)
        while left <= right:
            # Jump to the middle index of the current range
            mid = (left + right) // 2

            # If middle number is too big, search only the left half
            if nums[mid] > target:
                right = mid - 1
            # If middle number is too small, search only the right half
            elif nums[mid] < target:
                left = mid + 1
            # Otherwise we hit target! Return its index (not its value)
            else:
                return mid

        # Target was never found in the list
        return -1
```

---

## ⚠️ Traps to Watch

1. **`while left <= right:` (not `<`)**: On a 1-element list like `nums = [5], target = 5`, `left == right == 0`. Using `<` skips index `0` and wrongly returns `-1`!
2. **Always move past `mid`**: Use `mid + 1` or `mid - 1` so the search range always shrinks and never infinite-loops.
3. **Return index, not value**: Return `mid`, never `nums[mid]`.
