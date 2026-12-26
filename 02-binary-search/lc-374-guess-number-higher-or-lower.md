# LC #374 — Guess Number Higher or Lower

**Problem Link:** [Guess Number Higher or Lower (LeetCode #374)](https://leetcode.com/problems/guess-number-higher-or-lower/)  
**Pattern:** Classic Binary Search (Interactive API / Range `[1..n]`)  
**Difficulty:** Easy  
**Status:** ✅ Solved *(2026-12-17)*

---

## 🎯 Problem in Plain English

* LeetCode picks a secret number between `1` and `n`.
* You call a pre-defined helper `guess(num)`:
  * `-1` → your guess is **too high** (secret is smaller).
  * `1` → your guess is **too low** (secret is bigger).
  * `0` → **exact match!** Return `num`.

---

## 🧠 Core Mental Model & Invariant

* **Invariant:** The secret number is always inside the inclusive range `[left..right]`.
* Each call to `guess(mid)` throws away half the remaining range.

---

## 🐢 Brute Force & Bottleneck

* **Approach:** Guess `1, 2, 3, ... n` one by one.
* **Time:** `O(n)` (up to 2 billion calls) | **Space:** `O(1)`
* **Bottleneck:** Ignoring the "higher/lower" feedback instead of jumping to `mid`.

---

## ⚡ Optimal Python Solution

* **Time Complexity:** `O(log n)` — halves `[1..n]` every guess.
* **Space Complexity:** `O(1)` — only uses `left`, `right`, `mid`, and `res`.

```python
class Solution:
    def guessNumber(self, n: int) -> int:
        # Secret number starts at 1 at minimum
        left = 1
        # Secret number can be up to n
        right = n

        # Keep guessing while [left, right] still holds at least 1 number
        while left <= right:
            # Pick the middle number to cut the search space in half
            mid = (left + right) // 2
            # Ask LeetCode's built-in guess API how mid compares to the secret
            res = guess(mid)

            # Exact match! Safe to return immediately
            if res == 0:
                return mid
            # Guess was too LOW, so secret must be bigger (search right)
            elif res == 1:
                left = mid + 1
            # Guess was too HIGH (-1), so secret must be smaller (search left)
            else:
                right = mid - 1
```

---

## ⚠️ Traps to Watch

1. **Sign convention:** `-1` means your guess is **too HIGH** (move `right = mid - 1`); `1` means **too LOW** (move `left = mid + 1`).
2. **Do not implement `guess(num)`** — LeetCode provides it automatically.
