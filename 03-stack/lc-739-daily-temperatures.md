# LC #739 — Daily Temperatures

**Problem Link:** [Daily Temperatures (LeetCode #739)](https://leetcode.com/problems/daily-temperatures/)  
**Pattern:** Stack (Monotonic Decreasing)  
**Difficulty:** Medium  
**Status:** ✅ Solved *(2026-12-24)*

---

## 🎯 Problem in Plain English

* Given daily `temperatures`, return a list where `result[i]` is how many days you must wait after day `i` to get a **warmer** temperature (or `0` if none exists).

---

## 🧠 Core Mental Model & Invariant

* Keep a waiting list (`stack`) of unsolved days sorted **warmest (bottom) → coolest (top)**.
* When a warmer day arrives, pop every cooler day from the top and record `wait = i - prev_i`.
* The second the top is `>= today`, **STOP** — everything deeper is even warmer!

```text
temps = [73, 74, 75, 71, 69, 72]
i=0 (73): push [73,0]
i=1 (74): 74>73 -> pop [73,0], res[0]=1; push [74,1]
i=2 (75): 75>74 -> pop [74,1], res[1]=1; push [75,2]
i=3 (71): push [71,3]
i=4 (69): push [69,4]
i=5 (72): 72>69 -> pop [69,4], res[4]=1
          72>71 -> pop [71,3], res[3]=2
          72<=75 -> STOP; push [72,5]
```

---

## ⚡ Optimal Python Solution

* **Time Complexity:** `O(n)` — even with a `while` inside a `for`, each day is pushed ONCE and popped AT MOST ONCE (`<= 2n` ops).
* **Space Complexity:** `O(n)` — worst case strictly decreasing temperatures stay on the stack.

```python
class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        # Waiting list of [temp, index], kept sorted warmest -> coolest
        stack = []
        # Default answer is 0 for every day that never sees a warmer day
        result = [0] * len(temperatures)

        # Walk through each day left -> right
        for i in range(len(temperatures)):
            # Pop every waiting day that is strictly cooler than today
            while stack and stack[-1][0] < temperatures[i]:
                # Remove the solved waiting day
                day = stack.pop()
                # Wait time = today's index minus waiting day's index
                result[day[1]] = i - day[1]
            # Always add today unconditionally AFTER the while loop!
            stack.append([temperatures[i], i])

        # Return wait counts for all days
        return result
```

---

## ⚠️ Traps to Watch

1. **Always `stack.append(...)` unconditionally after the `while` loop** — putting it inside `if`/`else` makes it easy to forget a branch and drop a day.
2. **Complexity:** nested `while` inside `for` is still **`O(n)`**, not `O(n²)`.
