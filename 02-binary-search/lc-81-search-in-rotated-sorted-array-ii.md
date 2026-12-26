# LC #81 — Search in Rotated Sorted Array II

**Problem Link:** [Search in Rotated Sorted Array II (LeetCode #81)](https://leetcode.com/problems/search-in-rotated-sorted-array-ii/)  
**Pattern:** Modified Binary Search (Rotated Array + Duplicates)  
**Difficulty:** Medium  
**Status:** ✅ Solved *(last reviewed 2026-12-18)*

---

## 🎯 Problem in Plain English

* Exact same problem as **LC #33 (Search in Rotated Sorted Array)**, except **duplicates are allowed**.
* Return `True` if `target` is in `nums`, else `False`.

---

## 🧠 Core Mental Model (LC #33 + 1 Twin-Shaving Rule!)

* Normally, splitting at `mid` leaves at least one cleanly sorted half.
* **The duplicate trap:** If `nums[left] == nums[mid] == nums[right]`, both sides look identical, so you cannot tell which half is sorted!
* **Fix:** Since we already checked `nums[mid] == target` (and it wasn't), we can safely **shave both ends inward** (`left += 1`, `right -= 1`) without losing `target`.

```text
[2, 5, 6, 0, 0, 1, 2]
 ^        ^        ^
left     mid     right   -> nums[left]==nums[right] only if mid also matches!
Example trap: [1, 0, 1, 1, 1] -> left=1, mid=1, right=1 -> shave both ends -> [0, 1, 1]
```

---

## ⚡ Optimal Python Solution

* **Time Complexity:** `O(log n)` average; **`O(n)` worst case** when almost all elements are duplicates (shaving 2 items per step takes `n / 2` rounds).
* **Space Complexity:** `O(1)` — only uses pointers.

```python
class Solution:
    def search(self, nums: list[int], target: int) -> bool:
        # Start left at the first index of nums
        left = 0
        # Start right at the last valid index of nums
        right = len(nums) - 1

        # Keep searching while [left, right] still has at least 1 element
        while left <= right:
            # Find the middle index
            mid = (left + right) // 2

            # Found target! Safe to return True immediately
            if nums[mid] == target:
                return True

            # Duplicate tie: left, mid, and right all match, so shave both ends inward
            if nums[left] == nums[mid] == nums[right]:
                # Move left one step forward (inward)
                left += 1
                # Move right one step backward (inward, NOT right += 1!)
                right -= 1
            # Left half is cleanly sorted (NO target in this outer check!)
            elif nums[left] <= nums[mid]:
                # If target fits inside the clean left half, search left
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                # Otherwise target must be in the right half
                else:
                    left = mid + 1
            # Otherwise right half is cleanly sorted (use plain else)
            else:
                # If target fits inside the clean right half, search right
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                # Otherwise target must be in the left half
                else:
                    right = mid - 1

        # Loop ended with no match, so target is not in nums
        return False
```

---

## ⚠️ Traps to Watch

1. **Shave `right` inward (`right -= 1`)**, never `right += 1`.
2. **Keep `target` out of the outer `elif`:** write `elif nums[left] <= nums[mid]:` and put `target` only inside the inner `if`.
3. **Always include the inner `else`** in both halves so pointers always move every iteration.
4. **Always `return False`** after the `while` loop ends.
