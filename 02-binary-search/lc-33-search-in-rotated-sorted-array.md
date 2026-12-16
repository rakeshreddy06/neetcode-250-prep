# LC #33 — Search in Rotated Sorted Array

**Problem Link:** [Search in Rotated Sorted Array (LeetCode #33)](https://leetcode.com/problems/search-in-rotated-sorted-array/)
**Pattern:** Modified Binary Search (Clean Room vs. Other Room)
**Difficulty:** Medium
**Status:** ✅ Solved

---

## 🎯 Problem in Plain English

* You get a rotated sorted list of **unique integers** `nums` and a number `target`.
* Return the **index** of `target` if it exists in `nums`, or **`-1`** if it is not there.
* **Speed limit:** **`O(log n)`**.

---

## 🧠 Core Mental Model (Clean Half vs. Broken Half!)

* **Aha! Moment:** Because a rotated sorted array has at most **ONE cliff**, cutting it at `mid` **ALWAYS** leaves at least **ONE cleanly sorted half**!
  1. **Outer check:** Find which half is clean (`nums[left] <= nums[mid]` means the **left half** is cleanly sorted; otherwise the **right half** is cleanly sorted).
  2. **Inner check:** Ask *"Does `target` sit inside that clean range?"*
     * **YES** -> search inside the clean half!
     * **NO** -> throw the whole clean half away and jump into the other half (which will split into a new clean half on the next step!).
* **Invariant:** `target` (if present) always stays inside inclusive `[left, right]`. Both moves skip `mid` (`left = mid + 1` or `right = mid - 1`), so **`while left <= right:`** checks every final box safely.

---

## 📐 ASCII Visual Diagram & Trace

Example: `nums = [4, 5, 6, 7, 0, 1, 2]`, `target = 0`

```text
  index:   0   1   2   3   4   5   6
  nums:  [ 4,  5,  6,  7,  0,  1,  2 ]
           L          mid          R

  Step 1: L=0, R=6 -> mid=3 (val=7).
          Is left half clean? nums[0]=4 <= nums[3]=7 -> YES! [4..7] is clean!
          Is target=0 inside [4..7]? NO! -> throw left half away -> left = mid + 1 = 4

  Step 2: L=4, R=6 -> mid=5 (val=1).
          Is left half clean? nums[4]=0 <= nums[5]=1 -> YES! [0..1] is clean!
          Is target=0 inside [0..1]? YES! -> search left half -> right = mid - 1 = 4

  Step 3: L=4, R=4 -> mid=4 (val=0) == target -> return 4!
```

---

## 🐢 Brute Force & Bottleneck

* **Approach:** Loop through every index from `0` to `n - 1` and return `i` when `nums[i] == target`.
* **Time:** `O(n)` | **Space:** `O(1)`
* **Bottleneck:** Checks every box linearly instead of using the sorted halves to cut the array in half every step.

```python
class Solution:
    def search(self, nums: list[int], target: int) -> int:
        # Check every index and value in the list from left to right
        for i in range(len(nums)):
            # If the current value matches target, return its index right away
            if nums[i] == target:
                return i
        # If we finish scanning without finding target, return -1
        return -1
```

---

## ⚡ Optimal Solution (Binary Search — Clean Half Check)

* **Time:** `O(log n)` (eliminates half the search space every turn)
* **Space:** `O(1)` (only `left`, `right`, `mid` pointers — extra memory is constant!)

```python
class Solution:
    def search(self, nums: list[int], target: int) -> int:
        # Start left at index 0 and right at the last valid index
        left = 0
        right = len(nums) - 1

        # Keep searching while [left, right] still has at least 1 box
        while left <= right:
            # Find the middle index of the current range
            mid = (left + right) // 2

            # If we hit target right on mid, return its index immediately
            if nums[mid] == target:
                return mid

            # Outer Check: Is the LEFT half [left..mid] cleanly sorted? (Use <= for 2-element arrays!)
            if nums[left] <= nums[mid]:
                # Inner Check: Does target sit inside the clean left half?
                if nums[left] <= target < nums[mid]:
                    # Target is in the left half, so shrink right
                    right = mid - 1
                else:
                    # Target is NOT in the left half, so jump to the right half
                    left = mid + 1
            else:
                # Otherwise the RIGHT half [mid..right] is cleanly sorted
                # Inner Check: Does target sit inside the clean right half?
                if nums[mid] < target <= nums[right]:
                    # Target is in the right half, so advance left
                    left = mid + 1
                else:
                    # Target is NOT in the right half, so jump to the left half
                    right = mid - 1

        # Target was never found in the list
        return -1
```

---

## ⚠️ Traps to Watch

1. **Use 2 nested `if/else` levels** (Outer = *which half is clean?*, Inner = *is target inside that clean half?*). Never flatten them into a single `elif ... and ...` chain!
2. **MUST use `<=` in `nums[left] <= nums[mid]`:** For a 2-element rotated array like `[3, 1]` with `target = 1`, `left = 0` and `mid = 0` (`nums[left] == nums[mid]`). Without `=`, you fall into the broken right branch and miss `1`!
3. **Pointer direction rule:** `left` ONLY ever moves forward (`mid + 1`), and `right` ONLY ever moves backward (`mid - 1`).
4. **Space complexity is `O(1)`:** Count extra variables created by your algorithm, NOT the input list size `O(n)`.
