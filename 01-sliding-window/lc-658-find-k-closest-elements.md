# LC #658 — Find K Closest Elements

**Problem Link:** [Find K Closest Elements (LeetCode #658)](https://leetcode.com/problems/find-k-closest-elements/)
**Pattern:** Shrinking Two-Pointer Window
**Difficulty:** Medium
**Status:** ✅ Learned

---

## 🎯 Problem in Plain English

* You get a **sorted list** `arr` (small to big), a count `k`, and a target number `x`.
* Pick the **`k` numbers** closest to `x`, and return them in **small-to-big order**.
* **Tie-Breaker Rule:** If two numbers are the exact same distance from `x`, the **smaller number wins** (for example, if `x = 4`, `2` beats `6`).

---

## 🧠 Core Mental Model

* **Aha! Moment:** Because `arr` is sorted, the `k` closest numbers **always sit right next to each other** as one contiguous chunk, and the **worst (farthest)** number is always at either the `left` end or the `right` end!
* **Invariant:** Keep shrinking while `right - left + 1 > k`. Kick out `right` whenever `right` is farther **or tied** (`>=`), otherwise kick out `left`.

---

## 📐 ASCII Visual Trace

Example: `arr = [1, 2, 4, 6, 8]`, `k = 2`, `x = 4`

```text
Step 0 (size 5 > 2):
  [ 1,  2,  4,  6,  8 ]
    ^               ^
   left           right
  dist(1, 4) = 3  vs  dist(8, 4) = 4  -->  8 is farther, kick out right!

Step 1 (size 4 > 2):
  [ 1,  2,  4,  6,  8 ]
    ^           ^
   left       right
  dist(1, 4) = 3  vs  dist(6, 4) = 2  -->  1 is farther, kick out left!

Step 2 (size 3 > 2):
  [ 1,  2,  4,  6,  8 ]
        ^       ^
       left   right
  dist(2, 4) = 2  vs  dist(6, 4) = 2  -->  TIE! Smaller value (2) wins, kick out right!

Step 3 (size 2 == k -> STOP!):
  [ 1,  2,  4,  6,  8 ]
        ^   ^
       left right
  Return arr[1 : 3]  -->  [2, 4]
```

---

## 🐢 Brute Force (Sort by Distance)

* **Time:** `O(n log n)` (sorting all `n` numbers dominates sorting the final `k` numbers)
* **Space:** `O(n)` (Python sort uses extra memory)

```python
class Solution:
    def findClosestElements(self, arr: list[int], k: int, x: int) -> list[int]:
        # Sort every number by (distance from x, then smaller number first on ties)
        sorted_by_dist = sorted(arr, key=lambda num: (abs(num - x), num))
        # Grab the first k closest numbers from that sorted list
        closest_k = sorted_by_dist[:k]
        # Sort those k winners back into small-to-big value order and return
        return sorted(closest_k)
```

---

## ⚡ Optimal Solution (Shrinking Two-Pointer Window)

* **Time:** `O(n)` (we kick out `n - k` elements one by one, then slice `k` elements)
* **Space:** `O(1)` extra space (just two pointer variables, not counting the returned slice)

```python
class Solution:
    def findClosestElements(self, arr: list[int], k: int, x: int) -> list[int]:
        # Start left pointer at the very beginning of the list
        left = 0
        # Start right pointer at the very end of the list
        right = len(arr) - 1

        # Keep shrinking the window until its size is down to exact size k
        while (right - left + 1) > k:
            # Check if the right number is farther from x OR tied with the left number
            if abs(arr[right] - x) >= abs(arr[left] - x):
                # Kick out the right number (on a tie, the smaller left number wins!)
                right -= 1
            else:
                # Otherwise the left number is strictly farther, so kick out the left number
                left += 1

        # Slice from left up to right inclusive (Python stops right before right + 1)
        return arr[left : right + 1]
```

---

## ⚠️ Traps to Watch

1. **Slice syntax:** Use a **colon** `arr[left : right + 1]`, never a comma!
2. **Tie-breaker:** Use `>=` on the `right` side so ties always keep the **smaller value** on the left.
3. **`x` inside the list:** If `x` is in `arr`, its distance to itself is `0`, so it always gets picked first!
