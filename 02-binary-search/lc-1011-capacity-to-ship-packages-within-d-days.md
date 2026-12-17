# LC #1011 — Capacity To Ship Packages Within D Days

**Problem Link:** [Capacity To Ship Packages Within D Days (LeetCode #1011)](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/)
**Pattern:** Binary Search on the Answer (First `YES`)
**Difficulty:** Medium
**Status:** ✅ Solved *(2026-12-17)*

---

## 🎯 Problem in Plain English

* Packages sit on a conveyor belt with given `weights`.
* Every day you load packages **in the exact order they sit on the belt** (no reordering, no splitting a package).
* Total weight on one day cannot exceed the ship's **capacity**.
* Find the **smallest ship capacity** that delivers all packages within `days`.

---

## 🧠 Core Mental Model (Captain Mode — Rent the Cheapest Boat!)

* **Aha! Moment:** Just like Koko Eating Bananas, we binary search the **boat capacity** directly!
  * **Smallest possible boat (`left`):** **`max(weights)`** (anything smaller sinks on the heaviest single package!).
  * **Biggest boat ever needed (`right`):** **`sum(weights)`** (ships every package in 1 mega-trip!).
* Boat sizes follow **`NO, NO, YES, YES, YES`** -> we want the **FIRST (cheapest) `YES`**!
* Whenever a boat size `mid` works (`day <= days`), save it in `res` and keep checking smaller boats (`right = mid - 1`). Never return early!

---

## 🐢 Brute Force & Bottleneck

* **Approach:** Test every boat capacity from `max(weights)` up to `sum(weights)` one by one, simulating the daily conveyor loading each time.
* **Time:** `O(n * sum(weights))` (sum can reach `25,000,000` -> way too slow!) | **Space:** `O(1)`
* **Bottleneck:** Testing boat sizes `1 by 1` instead of cutting the `[max(weights), sum(weights)]` range in half with Binary Search (`O(n * log(sum(weights)))`).

---

## ⚡ Optimal Python Solution

* **Time Complexity:** `O(n * log(S))` where `n = len(weights)` and `S = sum(weights)` — binary search makes `log(S)` guesses, and each guess walks through all `n` packages once.
* **Space Complexity:** `O(1)` extra space — only a handful of fixed sticky-note variables (`left`, `right`, `mid`, `res`, `day`, `sum_for_day`).

```python
class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        # Smallest boat must at least carry the single heaviest box
        left = max(weights)
        # Biggest boat ever needed carries every box in 1 single day
        right = sum(weights)
        # Start with the worst-case working boat as our best answer so far
        res = right

        # Keep cutting the boat-size range in half until pointers cross
        while left <= right:
            # Pick the middle boat capacity to test right now
            mid = (left + right) // 2
            # Always start at Day 1 so the very first boat is counted!
            day = 1
            # Track how much weight is currently loaded on today's boat
            sum_for_day = 0

            # Walk through every box in conveyor-belt order
            for w in weights:
                # Try putting the next box onto today's boat
                sum_for_day += w
                # If today's boat overflows its capacity...
                if sum_for_day > mid:
                    # ...send it off and start a fresh boat for the next day
                    day += 1
                    # Put this box as the first item on the fresh boat
                    sum_for_day = w

            # If this boat size finished within the allowed deadline...
            if day <= days:
                # Save this working boat capacity (not the day count!)
                res = min(mid, res)
                # Try to find an even smaller working boat on the left
                right = mid - 1
            else:
                # Boat was too small (took too many days), so try bigger boats on the right
                left = mid + 1

        # Return the smallest working boat capacity we found
        return res
```

---

## ⚠️ Traps to Watch

1. **Start `day = 1`, NOT `day = 0`:** `day += 1` only runs when a boat overflows, so starting at `0` forgets to count Boat #1 (always off by 1!).
2. **Save `mid`, NOT `day`:** We want the smallest **boat capacity** (`mid`), not the number of days (`day`).
3. **Never return early on `day <= days`:** A smaller boat to the left might still beat the deadline, so save `res` and keep shrinking `right = mid - 1`.
4. **Complexity multiplier:** Don't forget the `n`! Each of the `log(S)` guesses loops over all `n` weights -> `O(n * log(S))`.
