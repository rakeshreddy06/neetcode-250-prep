# LC #74 — Search a 2D Matrix

**Problem Link:** [Search a 2D Matrix (LeetCode #74)](https://leetcode.com/problems/search-a-2d-matrix/)
**Pattern:** Binary Search on a Virtual 1D Index
**Difficulty:** Medium
**Status:** ✅ Learned

---

## 🎯 Problem in Plain English

* You get a **2D grid** (`m` rows by `n` columns) and a number `target`.
* Every row is **sorted small to big** from left to right.
* Each new row starts **strictly bigger** than the last number of the row above it.
* Return **`True`** if `target` is inside the grid, or **`False`** if it is not.
* **Speed limit:** **`O(log(m * n))`**.

---

## 🧠 Core Mental Model (Movie Theater Seats!)

* **Aha! Moment:** Because every row picks up right after the previous row, the entire `m x n` grid is really just **one flat sorted list** of indices `0` to `m * n - 1`! We do **NOT** copy it into a 1D list; we just convert any flat seat number `mid` back to `(row, col)` using the row width `cols = len(matrix[0])`:
  * **`row = mid // cols`** (how many full rows of width `cols` fit before `mid`)
  * **`col = mid % cols`** (how many leftover seats inside that row)
* **Invariant:** Search `[left, right]` inclusive (`0` to `m * n - 1`). If `matrix[row][col] > target` (too big), move `right = mid - 1`; if `< target` (too small), move `left = mid + 1`.

---

## 📐 ASCII Visual Diagram & Trace

Example: `3` rows, `4` seats wide (`cols = 4`), `12` seats total (`0` to `11`), `target = 16`

```text
             Col 0     Col 1     Col 2     Col 3   <-- 4 seats wide (cols = 4)
Row 0:     [  1 (0)  |  3 (1)  |  5 (2)  |  7 (3)  ]
Row 1:     [ 10 (4)  | 11 (5)  | 16 (6)  | 20 (7)  ]
Row 2:     [ 23 (8)  | 30 (9)  | 34 (10) | 60 (11) ]

Seat #6 conversion check:
  row = 6 // 4 = 1   (1 full row of 4 passed)
  col = 6 % 4  = 2   (2 seats left over)
  matrix[1][2] = 16!

Binary Search Trace (target = 16):
  Step 1: left = 0, right = 11 -> mid = 5 -> (1, 1) -> val = 11 < 16 -> left = 6
  Step 2: left = 6, right = 11 -> mid = 8 -> (2, 0) -> val = 23 > 16 -> right = 7
  Step 3: left = 6, right = 7  -> mid = 6 -> (1, 2) -> val = 16 == 16 -> return True!
```

---

## 🐢 Brute Force (Scan Every Cell)

* **Time:** `O(m * n)` (checks every cell in the grid)
* **Space:** `O(1)` (no extra memory needed)

```python
class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        # Loop through every row in the grid
        for row in matrix:
            # Loop through every number inside that row
            for val in row:
                # If we find target, return True immediately
                if val == target:
                    return True
        # If we scanned every cell and never saw target, return False
        return False
```

---

## ⚡ Optimal Solution (Virtual 1D Binary Search)

* **Time:** `O(log(m * n))` (cuts all `m * n` cells in half every step)
* **Space:** `O(1)` (only pointer and index variables, never copies the grid!)

```python
class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        # Store the number of rows and columns (row width)
        rows = len(matrix)
        cols = len(matrix[0])

        # Start left at seat 0 and right at the last valid seat (rows * cols - 1)
        left = 0
        right = rows * cols - 1

        # Keep searching while our range [left, right] still has at least 1 seat
        while left <= right:
            # Pick the middle flat seat index
            mid = (left + right) // 2

            # Convert flat seat index mid into its 2D (row, col) coordinates
            row = mid // cols
            col = mid % cols

            # If this cell is too big, throw away the right half
            if matrix[row][col] > target:
                right = mid - 1
            # If this cell is too small, throw away the left half
            elif matrix[row][col] < target:
                left = mid + 1
            # Otherwise exact match found! Return True immediately
            else:
                return True

        # Target does not exist anywhere in the matrix
        return False
```

---

## ⚠️ Traps to Watch

1. **Do NOT forget `- 1` on `right`**: `right = rows * cols - 1` (for a `3 x 4` grid, the last seat is `11`, not `12`! Forgetting `- 1` causes an `IndexError` when `target` is larger than every number).
2. **Do NOT flip `left` and `right` moves**:
   * Cell **too big** (`> target`) -> move **`right = mid - 1`** (search smaller numbers on the left).
   * Cell **too small** (`< target`) -> move **`left = mid + 1`** (search bigger numbers on the right).
3. **Always divide/mod by `cols` (row width)**, never by `rows`!
