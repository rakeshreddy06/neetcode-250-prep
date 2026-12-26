# LC #35 — Search Insert Position

**Problem Link:** [Search Insert Position (LeetCode #35)](https://leetcode.com/problems/search-insert-position/)  
**Pattern:** Classic Binary Search (Lower Bound / Insert Index)  
**Difficulty:** Easy  
**Status:** ✅ Solved *(last reviewed 2026-12-24)*

---

## 🎯 Problem in Plain English

* Given a sorted list `nums` of distinct integers and a `target`.
* If `target` is in `nums`, return its index.
* If `target` is missing, return the index where it **should be inserted** so `nums` stays sorted.

---

## 🧠 Core Mental Model & Invariant

* **Invariant:**
  * Every index **before `left`** holds a number strictly `< target`.
  * Every index **after `right`** holds a number strictly `> target`.
* When `while left <= right` finishes with no exact match, `left` ALWAYS lands on the **exact insert position** (works for `0`, middle, and `len(nums)`).

---

## 🐢 Brute Force & Bottleneck

* **Approach:** Scan left-to-right for the first number `>= target`.
* **Time:** `O(n)` | **Space:** `O(1)`
* **Bottleneck:** Checking items one by one ignores the fact that `nums` is sorted.

---

## ⚡ Optimal Python Solution

* **Time Complexity:** `O(log n)` — halves the search range each step.
* **Space Complexity:** `O(1)` — only uses `left`, `right`, and `mid`.

```python
class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        # Start search at the first index of nums
        left = 0
        # Start search at the last valid index (not 0!)
        right = len(nums) - 1

        # Keep checking while the inclusive range [left, right] has at least 1 item
        while left <= right:
            # Pick the middle index to split the range in half
            mid = (left + right) // 2

            # Exact match found: returning immediately is 100% safe
            if nums[mid] == target:
                return mid
            # Middle number is too small, so insert spot must be to the right
            elif nums[mid] < target:
                left = mid + 1
            # Middle number is too big, so insert spot must be to the left
            else:
                right = mid - 1

        # Loop ended with no match: left sits at the exact sorted insert index
        return left
```

---

## ⚠️ Traps to Watch

1. **Initialize `right = len(nums) - 1`** (never `0`).
2. **Return `left`**, not `right` or `-1` when `target` is missing.
