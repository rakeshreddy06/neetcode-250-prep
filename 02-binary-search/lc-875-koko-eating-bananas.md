# LC #875 — Koko Eating Bananas

**Problem Link:** [Koko Eating Bananas (LeetCode #875)](https://leetcode.com/problems/koko-eating-bananas/)
**Pattern:** Binary Search on the Answer (First `YES`)
**Difficulty:** Medium
**Status:** 🟨 In Progress *(Mental model nailed — Python implementation from scratch pending!)*

---

## 🎯 Problem in Plain English

* Koko has `piles` of bananas and `h` hours before the guards come back.
* She picks **one steady eating speed `k`** (bananas per hour).
* Each hour she eats up to `k` bananas from **one pile** (if a pile has fewer than `k`, she finishes it and waits for the next hour).
* Find the **smallest speed `k`** that lets her finish **all piles** within `h` hours.

---

## 🧠 Core Mental Model (Binary Search the Answer Range!)

* **Aha! Moment:** We are **NOT** binary searching `piles`! We are binary searching all possible **eating speeds** from **`1`** up to **`max(piles)`**.
  * Why stop at `max(piles)`? Because eating faster than the biggest pile saves **zero** extra hours (she can only eat at most 1 pile per hour anyway!).
* Every speed forms a clean **`NO, NO, NO, YES, YES, YES`** boundary -> we want the **FIRST (smallest) `YES`**!
* **Invariant:** Search `[left, right] = [1, max(piles)]`. At speed `mid`, calculate total `hours = sum(ceil(p / mid))`.
  * If `hours <= h` (**YES, fast enough!**): save `res = mid`, then try a **slower** speed -> `right = mid - 1`.
  * If `hours > h` (**NO, too slow!**): must eat **faster** -> `left = mid + 1`.

---

## 📐 ASCII Visual Diagram

Example: `piles = [3, 6, 7, 11]`, `h = 8`

```text
  Speed k:    1     2     3     4     5     6   ...   11
  Hours:     27    15    10     8     8     6          4
  <= 8h?:    NO    NO    NO   YES   YES   YES        YES
                                ^
                       FIRST YES = 4 (Answer!)
```

---

## 🐢 Brute Force & Bottleneck

* **Approach:** Test every speed `k = 1, 2, 3, ... max(piles)` one by one and return the first `k` where total hours `<= h`.
* **Time:** `O(n * M)` where `n = len(piles)` and `M = max(piles)` (up to `10^9` -> way too slow!) | **Space:** `O(1)`
* **Bottleneck:** Checking speeds linearly `1, 2, 3...` instead of halving the `[1, max(piles)]` speed range with Binary Search (`O(n * log M)`).

---

## ⚡ Optimal Solution (🚧 Pending Solo Python Pass!)

* **Target Complexity:** Time `O(n * log M)` | Space `O(1)`
* *Next step: Write the Python solution from scratch without autocomplete, then update this section with line-by-line commented code!*

---

## ⚠️ Traps to Watch

1. **Upper bound is `max(piles)`** (not `sum(piles)`), because eating faster than the biggest pile never finishes any pile in less than 1 hour.
2. **Do NOT return early when `hours <= h`:** A slower speed to the left might also beat `h` hours! Save `res = mid` and keep searching left (`right = mid - 1`).
3. **Round UP each pile's hours:** Use `math.ceil(p / mid)` (or `(p + mid - 1) // mid`) because leftover bananas still cost a full extra hour.
