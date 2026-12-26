# LC #150 — Evaluate Reverse Polish Notation

**Problem Link:** [Evaluate Reverse Polish Notation (LeetCode #150)](https://leetcode.com/problems/evaluate-reverse-polish-notation/)  
**Pattern:** Stack (Postfix Evaluation / LIFO)  
**Difficulty:** Medium  
**Status:** ✅ Solved *(2026-12-25)*

---

## 🎯 Problem in Plain English

* Given arithmetic `tokens` in postfix order (operator comes **after** its 2 numbers, like `["4", "13", "5", "/", "+"]`), evaluate and return the final integer.
* Division must **truncate toward zero** (e.g., `-3 / 2 = -1`, NOT `-2`).

---

## 🧠 Core Mental Model (Why Stack?)

* Every operator grabs the **2 MOST RECENT** saved numbers (`Last In, First Out` = **Stack**!).
* **Trace on `["4", "13", "5", "/", "+"]`:**

```text
tok   Action                             stack
------------------------------------------------------
"4"   number -> push 4                   [4]
"13"  number -> push 13                  [4, 13]
"5"   number -> push 5                   [4, 13, 5]
"/"   pop 5 (right), pop 13 (left)       [4]
      int(13 / 5) = 2 -> push 2          [4, 2]
"+"   pop 2 (right), pop 4 (left)        []
      4 + 2 = 6 -> push 6                [6]
```

---

## 🐢 Brute Force & Bottleneck

* **Approach:** Scan left-to-right for the first operator, compute the 2 items before it, erase 3 slots in the middle and replace with 1 result.
* **Time:** **`O(n²)`** — deleting 3 items in the middle of a Python list shifts all items on the right left (forming a shrinking triangle like `8 + 6 + 4 + 2 + 0`).
* **Optimization:** Only push/pop at the **END** of a `stack` → **`0` shifts (`O(1)` per token)** → **`O(n)`** time!

---

## ⚡ Optimal Python Solution

* **Time Complexity:** `O(n)` — touch each token once with `O(1)` end-of-stack operations.
* **Space Complexity:** `O(n)` — stack holds pending numbers *(drop the `1` in `O(1n)`!)*.

```python
class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        # Stack holds unresolved numbers in left -> right order
        stack = []

        # Walk through every token once
        for t in tokens:
            # Subtraction: pop RIGHT first, LEFT second, compute left - right
            if t == "-":
                right = stack.pop()
                left = stack.pop()
                stack.append(left - right)
            # Addition: pop both numbers and push their sum
            elif t == "+":
                right = stack.pop()
                left = stack.pop()
                stack.append(left + right)
            # Division: pop RIGHT divisor first, LEFT dividend second, truncate toward 0
            elif t == "/":
                right = stack.pop()
                left = stack.pop()
                stack.append(int(left / right))
            # Multiplication: pop both numbers and push their product
            elif t == "*":
                right = stack.pop()
                left = stack.pop()
                stack.append(left * right)
            # Plain number token: convert string to int and push
            else:
                stack.append(int(t))

        # Final single result left on the stack
        return stack[-1]
```

---

## ⚠️ Traps to Watch

1. **Operand order for `-` and `/`:** name pops `right` then `left` so `left - right` and `int(left / right)` never flip!
2. **Truncate toward zero:** use `int(left / right)` (NOT `left // right`, because `-3 // 2 == -2` in Python).
3. **Say `O(n)`**, not `O(1n)`.
