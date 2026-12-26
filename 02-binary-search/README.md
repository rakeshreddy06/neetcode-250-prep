# ✂️ Binary Search

## 🎯 What Is Binary Search? (Dictionary Mental Model)

Imagine looking up a word in a paper dictionary. You never check page 1, page 2, page 3... You flip straight to the **middle**, see if your word is earlier or later, and **throw away half the book** every single step!

---

## 📐 ASCII Picture: Why Cutting in Half Is `O(log n)`

`log2(n)` simply asks: **"How many times can I cut `n` in half before I hit `1`?"**

```text
Start:   [ 16 numbers ]
Cut 1:   [  8 numbers ]   (threw away half!)
Cut 2:   [  4 numbers ]   (threw away half!)
Cut 3:   [  2 numbers ]   (threw away half!)
Cut 4:   [  1 number  ]   (DONE!)
```

* **16 numbers** -> only **4 checks**
* **1,000 numbers** -> only **10 checks**
* **1,000,000 numbers** -> only **20 checks!**

---

## 📚 Problems Solved (12)

| # | Problem | Sub-Pattern | Difficulty |
| :-: | --- | --- | :-: |
| 1 | [LC #704 — Binary Search](./lc-704-binary-search.md) | Classic | Easy |
| 2 | [LC #35 — Search Insert Position](./lc-35-search-insert-position.md) | Lower Bound / Insert Index | Easy |
| 3 | [LC #374 — Guess Number Higher or Lower](./lc-374-guess-number-higher-or-lower.md) | Interactive API / Range | Easy |
| 4 | [LC #69 — Sqrt(x)](./lc-69-sqrtx.md) | Answer Space (`Last YES`) | Easy |
| 5 | [LC #74 — Search a 2D Matrix](./lc-74-search-a-2d-matrix.md) | Virtual 1D Index | Medium |
| 6 | [LC #153 — Find Minimum in Rotated Sorted Array](./lc-153-find-minimum-in-rotated-sorted-array.md) | Rotated / Squeeze to 1 | Medium |
| 7 | [LC #33 — Search in Rotated Sorted Array](./lc-33-search-in-rotated-sorted-array.md) | Rotated / Clean Half | Medium |
| 8 | [LC #81 — Search in Rotated Sorted Array II](./lc-81-search-in-rotated-sorted-array-ii.md) | Rotated + Duplicates | Medium |
| 9 | [LC #981 — Time Based Key-Value Store](./lc-981-time-based-key-value-store.md) | HashMap + Last Valid | Medium |
| 10 | [LC #875 — Koko Eating Bananas](./lc-875-koko-eating-bananas.md) | Answer Space (`First YES`) | Medium |
| 11 | [LC #1011 — Capacity To Ship Packages Within D Days](./lc-1011-capacity-to-ship-packages-within-d-days.md) | Answer Space (`First YES`) | Medium |
| 12 | [LC #410 — Split Array Largest Sum](./lc-410-split-array-largest-sum.md) | Answer Space (`First YES`) | Hard |

---

## 🔍 Binary Search vs. Sliding Window

| Clue | Sliding Window | Binary Search |
| --- | --- | --- |
| **What do you find?** | Best neighboring chunk (subarray / substring) | One exact spot (index, target, or cutoff) |
| **Is input sorted?** | Usually NO | YES (sorted list or clear `No -> Yes` boundary) |
| **Pointer move** | Slide 1 step at a time | Jump to `mid` and cut space in half |
| **Target Speed** | `O(n)` | `O(log n)` |

---

## 🔑 The 3 Golden Rules

1. **Loop condition:** Use `while left <= right:` when BOTH moves skip `mid` (`mid + 1` / `mid - 1`); use `while left < right:` when one branch keeps `mid` (`right = mid`).
2. **Pointer direction:** `left` ONLY ever moves forward (`mid + 1`), and `right` ONLY ever moves backward (`mid - 1` or `mid`).
3. **Direction check:**
   * If `nums[mid]` is **too BIG** (`> target`) -> go **left** (`right = mid - 1`).
   * If `nums[mid]` is **too SMALL** (`< target`) -> go **right** (`left = mid + 1`).

---

## 🐍 Reusable Python Template (Line-by-Line)

```python
def binary_search(nums: list[int], target: int) -> int:
    # Start left at the first index of the list
    left = 0
    # Start right at the last valid index of the list
    right = len(nums) - 1

    # Keep searching while there is at least 1 element left in [left, right]
    while left <= right:
        # Find the middle index between left and right
        mid = (left + right) // 2

        # If middle value is too big, throw away mid and everything to its right
        if nums[mid] > target:
            right = mid - 1
        # If middle value is too small, throw away mid and everything to its left
        elif nums[mid] < target:
            left = mid + 1
        # Otherwise we found the exact target! Return its index immediately
        else:
            return mid

    # If the loop finishes without finding target, it is not in the list
    return -1
```
