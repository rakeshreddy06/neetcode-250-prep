# 🥞 Stack

## 🎯 What Is a Stack? (LIFO Mental Model)

A **Stack** follows one rule: **Last In, First Out (LIFO)** — like a stack of plates. You only add (`append`) and remove (`pop`) at the **END**, which costs **`O(1)`** time with zero shifting!

> **Dead-giveaway rule:** You need to come back to the **MOST RECENT unfinished item** first.

---

## 📚 Problems Solved (4)

| # | Problem | Sub-Pattern | Difficulty |
| :-: | --- | --- | :-: |
| 1 | [LC #20 — Valid Parentheses](./lc-20-valid-parentheses.md) | LIFO Matching | Easy |
| 2 | [LC #155 — Min Stack](./lc-155-min-stack.md) | Pair `[value, curr_min]` | Medium |
| 3 | [LC #739 — Daily Temperatures](./lc-739-daily-temperatures.md) | Monotonic Decreasing | Medium |
| 4 | [LC #150 — Evaluate Reverse Polish Notation](./lc-150-evaluate-reverse-polish-notation.md) | Postfix Evaluation | Medium |

---

## 🔍 The 5 Main Cues to Spot a Stack

1. **Match / close the latest opener** — e.g., `"( [ ] )"` (LC #20).
2. **Next bigger / warmer / smaller to the right (or left)** — Monotonic Stack (LC #739).
3. **Evaluate / apply operator to the 2 most recent items** — Postfix / RPN (LC #150).
4. **Track extra history / undo / restore previous state in `O(1)`** — Min Stack (LC #155).
5. **Nested structure / remove adjacent duplicates** — resolve inner chunks before outer chunks.

---

## ⚠️ Top Stack Traps

1. **Guard before peeking:** always check `if stack:` before reading `stack[-1]`.
2. **Unconditional `append` after `while`:** on monotonic stacks, put `stack.append(...)` outside `if`/`else` so you never drop a branch.
3. **Operand order on `-` and `/`:** the **earlier** pushed item goes on the **LEFT** (`left - right`, `int(left / right)`).
4. **Final emptiness check:** in matching problems, return `True` only when `stack` is empty at the end.
