# LC #209 — Minimum Size Subarray Sum

* **LeetCode Link:** [Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/)
* **Difficulty:** Medium · **Pattern:** Sliding Window (Variable — Minimize Length)
* **Status:** ✅ Solved

---

## 🐢 Brute Force & Bottleneck

**Technique:** Try every start index `i` and extend `j` to the right while keeping a running sum; whenever `running_sum >= target`, record `j - i + 1`. _(Slicing `sum(nums[i:j+1])` from scratch takes `O(n³)` time and `O(n)` space.)_

```python
min_length = float("inf")                           # Start with infinity so any real length is smaller
for i in range(len(nums)):                          # Try every index i as the start of the subarray
    total = 0                                       # Fresh running sum starting at i
    for j in range(i, len(nums)):                   # Extend j to the right one number at a time
        total += nums[j]                            # Add the new number to our running sum
        if total >= target:                         # Reached or passed the target sum?
            min_length = min(min_length, j - i + 1) # Record this length if it's our shortest so far
            break                                   # No need to grow j further (adding more only makes it longer!)
return 0 if min_length == float("inf") else min_length  # Return 0 if no subarray ever reached target
```

* **⏱️ Time:** `O(n²)` · **💾 Space:** `O(1)` _(or `O(n³)` time / `O(n)` space if slicing)_
* **🚧 Bottleneck:** Throwing away the running sum and restarting `j` back at `i + 1` instead of simply subtracting `nums[left]`!

---

## 💡 Aha! Moment

1. Because **every number is positive**, expanding `right` always increases `total` and shrinking `left` always decreases `total` (monotonic!).
2. **The Shrink Flip:** Unlike maximize-length windows (shrink while _invalid_, measure _after_), minimize-length windows **shrink while VALID (`total >= target`)** and **measure INSIDE the `while` loop**!
3. **Scan to the end** (no early exit) because a shorter valid subarray can appear later.

## 🛡️ Invariant

* `total` always equals the exact sum of `nums[left..right]`.
* Whenever `total >= target`, we record `right - left + 1` before subtracting `nums[left]` and advancing `left += 1`.

## ⚠️ Traps & Gaps to Watch

1. **Measure length (`right - left + 1`), not sum (`total`)!** Passing `total` into `min(min_length, ...)` returns the smallest sum instead of the smallest length.
2. **Initialize `min_length = float("inf")`, NEVER `0`** — otherwise `min(0, length)` stays stuck at `0` forever! Return `0` at the end if `min_length` is still `float("inf")`.
3. **All-positive constraint is critical:** If negative numbers were allowed, shrinking `left` could increase the sum and break Sliding Window.

---

## 🐍 Optimal Python Solution

```python
class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left = 0                                          # Left edge of our window
        min_length = float("inf")                         # Start at infinity so any valid window beats it
        total = 0                                         # Current sum of numbers inside [left..right]

        for right in range(len(nums)):                    # Expand the right edge 1 number at a time
            total += nums[right]                          # Add the new number to our window's sum
            while total >= target:                        # Window is VALID! Try shrinking it to find a shorter one
                min_length = min(min_length, right - left + 1)  # Measure length BEFORE shrinking
                total -= nums[left]                       # Subtract the leftmost number from the sum FIRST
                left += 1                                 # Slide the left edge forward by 1

        return 0 if min_length == float("inf") else min_length  # Return 0 if we never hit target
```

* **⏱️ Time Complexity:** `O(n)` — both `right` and `left` move forward at most `n` steps total (`O(n + n) = O(n)`).
* **💾 Space Complexity:** `O(1)` — only scalar variables (`left`, `right`, `total`, `min_length`).
