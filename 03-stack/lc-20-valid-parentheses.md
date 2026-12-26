# LC #20 — Valid Parentheses

**Problem Link:** [Valid Parentheses (LeetCode #20)](https://leetcode.com/problems/valid-parentheses/)  
**Pattern:** Stack (LIFO Matching)  
**Difficulty:** Easy  
**Status:** ✅ Solved *(last reviewed 2026-12-18)*

---

## 🎯 Problem in Plain English

* Given a string `s` made of `()[]{}`, return `True` if every bracket opens and closes in the **exact matching order**.
* Examples: `"([])"` → `True` · `"(]"` → `False` · `"("` → `False` · `")"` → `False`.

---

## 🧠 Core Mental Model & Invariant

* **Invariant:** `stack` always holds all currently unclosed opening brackets in order.
* The top (`stack[-1]`) is the **most recently opened** bracket, so it MUST be the next one closed.

---

## 🐢 Brute Force & Bottleneck

* **Approach:** Repeatedly delete adjacent `()`, `[]`, `{}` pairs until nothing changes.
* **Time:** `O(n²)` | **Space:** `O(n)`
* **Bottleneck:** Re-scanning the whole string over and over after every deletion.

---

## ⚡ Optimal Python Solution

* **Time Complexity:** `O(n)` — every bracket is pushed and popped at most once.
* **Space Complexity:** `O(n)` — worst case all openers like `"((((("`.

```python
class Solution:
    def isValid(self, s: str) -> bool:
        # Opening brackets in matching index order
        opened = ["(", "[", "{"]
        # Closing brackets in the exact same index order
        closed = [")", "]", "}"]
        # Stack holds unclosed opening brackets, newest on top
        stack = []

        # Walk through every bracket in the string once
        for brac in s:
            # Always check if it is an opener (NOT `if not stack:`!)
            if brac in opened:
                # Save opener on the stack to be closed later
                stack.append(brac)
            else:
                # Guard `if stack` first, then confirm top opener matches this closer
                if stack and opened.index(stack[-1]) == closed.index(brac):
                    # Valid pair matched: remove the closed opener
                    stack.pop()
                else:
                    # Empty stack or wrong bracket type: safe early exit
                    return False

        # Valid ONLY if no unclosed openers are left on the stack
        if stack:
            return False
        else:
            return True
```

---

## ⚠️ Traps to Watch

1. **Check `if brac in opened:`**, NOT `if not stack:` (otherwise `")"` gets pushed and crashes `closed.index`).
2. **Guard `if stack:`** before peeking `stack[-1]`.
3. **Final return:** return `False` if `stack` still has leftovers, `True` if empty.
