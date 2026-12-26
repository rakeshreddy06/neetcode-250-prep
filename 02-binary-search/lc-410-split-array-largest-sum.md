# LC #410 — Split Array Largest Sum

**Problem Link:** [Split Array Largest Sum (LeetCode #410)](https://leetcode.com/problems/split-array-largest-sum/)  
**Pattern:** Binary Search on the Answer (`First YES`)  
**Difficulty:** Hard *(first LeetCode Hard solved! 🏆)*  
**Status:** ✅ Solved *(2026-12-17)*

---

## 🎯 Problem in Plain English

* Given an array `nums` and an integer `k`, split `nums` into `k` **non-empty contiguous subarrays**.
* Each subarray has a sum; look at the **largest** of those `k` sums.
* Return the **smallest possible value** of that largest sum.

---

## 🧠 Core Mental Model (Exact Twin of LC #1011!)

* Just like **LC #1011 (Ship Packages)**:
  * Each subarray is one **boat / day**.
  * `k` is the max number of **days** allowed.
  * The max allowed subarray sum `limit` is the **boat capacity**!
* **Search range:**
  * `left = max(nums)` — when every number gets its own group (`k = n`).
  * `right = sum(nums)` — when all numbers sit in 1 single group (`k = 1`).
* Feasibility follows **`NO, NO, YES, YES, YES`** → binary search for the **FIRST `YES`**!

---

## 🐢 Brute Force & Bottleneck

* **Approach:** Try every possible way to place `k - 1` cuts (exponential) or use DP.
* **Bottleneck:** Testing every split combination instead of guessing the answer `limit` directly and checking greedily in `O(n)`.

---

## ⚡ Optimal Python Solution

* **Time Complexity:** `O(n * log(sum(nums) - max(nums)))` — each binary search guess walks `nums` once.
* **Space Complexity:** `O(1)` — only uses fixed variables.

```python
class Solution:
    def splitArray(self, nums: list[int], k: int) -> int:
        # Smallest possible max group sum is the biggest single number
        left = max(nums)
        # Largest possible max group sum is the whole array in 1 group
        right = sum(nums)
        # Start best answer at the worst-case valid limit
        res = right

        # Binary search the allowed max sum per group
        while left <= right:
            # Guess the middle max group sum limit
            limit = (left + right) // 2
            # Start with 1 group (just like Day 1 in Ship Packages!)
            total_splits = 1
            # Running sum inside the current group
            total = 0

            # Greedily pack numbers left-to-right into the current group
            for n in nums:
                # Add next number to current group
                total += n
                # If this group overflows the guessed limit...
                if total > limit:
                    # ...start a brand new group
                    total_splits += 1
                    # Put current number as the first item of the new group
                    total = n

            # Compare GROUP COUNT (total_splits) to k, NOT current group sum!
            if total_splits <= k:
                # This limit works: save it and try a smaller limit on the left
                res = min(res, limit)
                right = limit - 1
            else:
                # Too many groups needed: increase the allowed limit on the right
                left = limit + 1

        # Return the smallest working max group sum
        return res
```

---

## ⚠️ Traps to Watch

1. **Search answer VALUES `[max(nums)..sum(nums)]`**, NOT array indices `[1..len(nums)]`.
2. **Compare `total_splits <= k`** (group count), NOT `total <= k` (current group sum).
3. **Start `total_splits = 1`**, NOT `0`.
4. **Never return early** when `total_splits <= k` — a smaller limit may still work!
