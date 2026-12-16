# LC #153 — Find Minimum in Rotated Sorted Array

**Problem Link:** [Find Minimum in Rotated Sorted Array (LeetCode #153)](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/)
**Pattern:** Binary Search (Rotated Array / Squeeze to 1 Candidate)
**Difficulty:** Medium
**Status:** ✅ Solved

---

## 🎯 Problem in Plain English

* You get a list of **unique numbers** that was sorted small-to-big, then **rotated** (shifted) some number of times.
* Return the **smallest number** in the list.
* **Speed limit:** **`O(log n)`** (so scanning the whole list is too slow!).

---

## 🧠 Core Mental Model (Two Uphill Staircases & One Cliff!)

* **Aha! Moment:** A rotated sorted array is just **two uphill staircases** with **one cliff drop** between them. Compare `nums[mid]` with `nums[right]`:
  * If **`nums[mid] > nums[right]`**: `mid` is standing on the **TALL staircase**, so the cliff drop (the minimum!) MUST be strictly to the **right** -> `left = mid + 1`.
  * Otherwise (**`nums[mid] <= nums[right]`**): `mid` is already on the **SHORT staircase**, so `mid` itself might **BE** the minimum! Keep `mid` in the search -> `right = mid`.
* **Invariant:** The true minimum always stays inside `[left, right]`. Because one branch keeps `mid` (`right = mid`), we loop **`while left < right:`** and stop the moment `left == right` (only 1 surviving box left!).

---

## 📐 ASCII Visual Diagram & Trace

Example: `nums = [4, 5, 6, 7, 0, 1, 2]`

```text
        7
      6
    5         <-- TALL staircase (all > right=2)
  4
  ----------- CLIFF DROP! -----------
                2
              1
            0 <-- SHORT staircase (minimum sits right here!)

Trace:
  Round 1: L=0, R=6 -> mid=3 -> nums[3]=7 > nums[6]=2 (on TALL stairs!) -> left = 4
  Round 2: L=4, R=6 -> mid=5 -> nums[5]=1 <= nums[6]=2 (on SHORT stairs!) -> right = 5
  Round 3: L=4, R=5 -> mid=4 -> nums[4]=0 <= nums[5]=1 (on SHORT stairs!) -> right = 4
  Stop! L == R == 4 -> return nums[4] = 0!
```

---

## 🐢 Brute Force & Bottleneck

* **Approach:** Scan every number from index `0` to `n - 1` and track the smallest value (`min(nums)`).
* **Time:** `O(n)` | **Space:** `O(1)`
* **Bottleneck:** Ignores the sorted/rotated staircase structure and checks every box one by one instead of cutting the search space in half.

```python
class Solution:
    def findMin(self, nums: list[int]) -> int:
        # Start by assuming the very first number is the smallest
        smallest = nums[0]
        # Visit every number in the list one by one
        for num in nums:
            # If we find a smaller number, update our best answer
            if num < smallest:
                smallest = num
        # Return the smallest number found after scanning everything
        return smallest
```

---

## ⚡ Optimal Solution (Binary Search — Squeeze to 1)

* **Time:** `O(log n)` (throws away half the list every step)
* **Space:** `O(1)` (only pointer variables)

```python
class Solution:
    def findMin(self, nums: list[int]) -> int:
        # Start left at the first index of the list
        left = 0
        # Start right at the last index of the list
        right = len(nums) - 1

        # Keep squeezing until left and right meet on the 1 surviving minimum
        while left < right:
            # Pick the middle index between left and right
            mid = (left + right) // 2

            # If mid is bigger than right, mid is on the tall left staircase
            if nums[mid] > nums[right]:
                # The cliff drop (minimum) must be strictly to the right of mid
                left = mid + 1
            else:
                # Otherwise mid is on the short right staircase and could BE the minimum, so keep mid
                right = mid

        # When left == right, both pointers point straight at the minimum value
        return nums[left]
```

---

## ⚠️ Traps to Watch

1. **`while left < right` vs `while left <= right`:** Use **`<`** here because `right = mid` keeps `mid` (if you used `<=`, `left == right` would loop forever!). Use `<=` only when BOTH branches skip `mid` (`mid + 1` and `mid - 1`).
2. **Never do `right = mid - 1`:** When `nums[mid] <= nums[right]`, `mid` itself might be the exact minimum (like `0` in `[4, 5, 6, 7, 0, 1, 2]`). Skipping `mid` would throw away the answer!
3. **Return `nums[left]` (the value)**, not the index `left`.
