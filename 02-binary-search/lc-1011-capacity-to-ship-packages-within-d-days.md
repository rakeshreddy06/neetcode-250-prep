# LC #1011 — Capacity To Ship Packages Within D Days

**Problem Link:** [Capacity To Ship Packages Within D Days (LeetCode #1011)](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/)
**Pattern:** Binary Search on the Answer (First `YES`)
**Difficulty:** Medium
**Status:** 🟨 In Progress *(Captain Mode Levels 1 & 2 cleared — Level 3 & Python code next!)*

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

---

## 📐 ASCII Visual Diagram

Example: `weights = [1, 2, 3, 1, 1]`, testing a `3kg` boat:

```text
  Conveyor belt -->   [1kg]  [2kg]  [3kg]  [1kg]  [1kg]

  DAY 1 BOAT (max 3kg):  \ [1kg] [2kg] /  = 3/3 kg FULL!
  DAY 2 BOAT (max 3kg):  \    [3kg]    /  = 3/3 kg FULL!
  DAY 3 BOAT (max 3kg):  \ [1kg] [1kg] /  = 2/3 kg DONE!   --> 3 Days Total

  Boat size search space (for [3, 2, 2, 4, 1, 4], deadline = 3 days):
    Boat size:   4kg    5kg    6kg    7kg    8kg  ...  16kg
    Days used:   5d     4d     3d     3d     2d         1d
    Beat 3d?:    NO     NO    YES    YES    YES        YES
                               ^
                      FIRST YES = 6kg (Cheapest winning boat!)
```

---

## 🐢 Brute Force & Bottleneck

* **Approach:** Test every boat capacity from `max(weights)` up to `sum(weights)` one by one, simulating the daily conveyor loading each time.
* **Time:** `O(n * sum(weights))` (sum can reach `25,000,000` -> way too slow!) | **Space:** `O(1)`
* **Bottleneck:** Testing boat sizes `1 by 1` instead of cutting the `[max(weights), sum(weights)]` range in half with Binary Search (`O(n * log(sum(weights)))`).

---

## ⚡ Optimal Solution (🚧 In Progress — Finish Level 3 & Code in Python!)

* **Target Complexity:** Time `O(n * log(sum(weights)))` | Space `O(1)`
* *Next step: Finish the pointer direction check (Level 3) and write the Python code from scratch!*
