# LC #69 — Sqrt(x)

**Problem Link:** [Sqrt(x) (LeetCode #69)](https://leetcode.com/problems/sqrtx/)  
**Pattern:** Binary Search on the Answer Space (`Last YES`)  
**Difficulty:** Easy  
**Status:** ✅ Solved *(last reviewed 2026-12-21)*

---

## 🎯 Problem in Plain English

* Given a non-negative integer `x`, return its square root **rounded down** to the nearest whole number.
* Do NOT use built-in exponent/sqrt functions (`** 0.5`, `math.sqrt`).

---

## 🧠 Core Mental Model (`YES, YES, ..., YES, NO, NO`)

* Test integers in `[0..x]`: if `mid * mid <= x`, it's a **`YES`**; if `mid * mid > x`, it's a **`NO`**.
* We want the **LAST `YES`** (biggest whole number whose square does not exceed `x`).
* **Invariant:** `res` always holds the largest valid `mid` found so far where `mid * mid <= x`.

```text
x = 8
mid:   0    1    2    3    4    5    6    7    8
mid²:  0    1    4    9   16   25   36   49   64
<= 8: YES  YES  YES   NO   NO   NO   NO   NO   NO
                 ^
             last YES = 2
```

---

## 🐢 Brute Force & Bottleneck

* **Approach:** Try `0, 1, 2, ...` until `i * i > x`, then return `i - 1`.
* **Time:** `O(sqrt(x))` (~44,721 steps when `x = 2^31 - 1`) | **Space:** `O(1)`
* **Bottleneck:** Walking `1 by 1` instead of halving `[0..x]`.

---

## ⚡ Optimal Python Solution

* **Time Complexity:** `O(log x)` — cuts `[0..x]` in half each iteration.
* **Space Complexity:** `O(1)` — only uses `left`, `right`, `mid`, and `res`.

```python
class Solution:
    def mySqrt(self, x: int) -> int:
        # Smallest possible whole-number square root is 0
        left = 0
        # Largest possible whole-number square root is x itself (handles x=0, x=1)
        right = x
        # Save the best valid answer found so far
        res = 0

        # Keep searching while [left, right] still has candidate numbers
        while left <= right:
            # Pick the middle candidate number
            mid = (left + right) // 2

            # If mid squared fits inside x, it is a valid answer (YES)
            if mid * mid <= x:
                # Save mid (NOT mid * mid!) as our best valid root so far
                res = mid
                # Try to find an even bigger valid root on the right
                left = mid + 1
            # Otherwise mid squared is too big (NO), search smaller numbers
            else:
                right = mid - 1

        # Return the largest valid whole-number root we found
        return res
```

---

## ⚠️ Traps to Watch

1. **Save `res = mid`**, NOT `max(mid * mid, res)`.
2. **Handle `x = 0` and `x = 1`:** starting `left = 0, right = x` covers both automatically.
3. **Interview note:** Python ints never overflow, though in Java/C++ use `mid <= x // mid` instead of `mid * mid <= x`.
