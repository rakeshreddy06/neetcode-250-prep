# 🪟 Sliding Window

## 🔍 Pattern Cues (How to Spot It Fast)

Look for **2–3 of these clues** in the problem statement:

* **Contiguous** subarray or substring (no gaps allowed)
* **Optimize** length, sum, or profit (longest, shortest, max, or exists within distance `k`)
* **Shrinking from `left` restores validity** whenever expanding `right` breaks the rule

---

## 🚪 The 3-Beat "Room Rhythm" (Variable Window)

Treat `[left..right]` like a room with an entrance (`right`) and an exit (`left`):

1. **➕ Let 1 item in** at `right` (update `mem` / `window` **first**!)
2. **🚨 Room broke the rule?** Kick items out from `left` (`while` invalid — update `mem[s[left]]` **before** `left += 1`!)
3. **📸 Room is valid!** Measure or record the answer (`max_length = max(max_length, right - left + 1)`)

```python
left = 0                              # Start the left edge of the window at the beginning
for right in range(len(s)):           # Expand the right edge 1 step at a time
    # 1. Add s[right] to window state # Let the new item into the window first
    # 2. while window is invalid:     # If the window broke the rule, shrink it from the left
    #        remove s[left]           # Update the window state BEFORE moving left
    #        left += 1                # Slide the left edge forward by 1
    # 3. Update answer                # Window is valid now, so record the best answer
```

---

## ⚠️ Universal Sliding Window Traps to Watch

* **State/Length Sync:** Never check `(right - left + 1)` against `mem` _before_ adding `s[right]` — they will describe two different windows!
* **Eviction Order:** Always decrement/remove `s[left]` **before** doing `left += 1`.
* **Early-Exit Safety:**
  * _Existence_ problems (like **LC #219**) can `return True` immediately on a match.
  * _Optimization_ problems (like **LC #3** and **LC #424**) must scan to the end.
* **Check Constraints First:** Empty string `""`, length `1`, `k = 0`, and full ASCII vs. uppercase `A–Z`.
