# LC #3 — Longest Substring Without Repeating Characters

* **LeetCode Link:** [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/)
* **Difficulty:** Medium · **Pattern:** Sliding Window (Variable)
* **Status:** ✅ Learned

---

## 🐢 Brute Force & Bottleneck

**Technique:** Try every starting index `i`, grow `j` forward while adding characters to a fresh `seen = set()`, and break as soon as `s[j]` is already in `seen`.

```python
max_length = 0                                      # Track the longest valid substring we find
for i in range(len(s)):                             # Try every index i as the starting letter
    seen = set()                                    # Fresh set of letters for this new starting spot
    for j in range(i, len(s)):                      # Grow the substring to the right
        if s[j] in seen:                            # Hit a repeat letter?
            break                                   # Stop growing from i and move to the next start
        seen.add(s[j])                              # Record this unique letter
        max_length = max(max_length, j - i + 1)     # Update the longest length seen so far
return max_length                                   # Return the longest length found
```

* **⏱️ Time:** `O(n²)` _(or `O(n · min(n, m))` where `m` is charset size)_ · **💾 Space:** `O(min(n, m))`
* **🚧 Bottleneck:** When a duplicate appears at `j`, throwing away the whole `seen` set and restarting at `i + 1` re-checks all the unique characters we _already_ know are valid between `i + 1` and `j - 1`!

---

## 💡 Aha! Moment

When a duplicate enters on the right, slide the front of the line (`left`) forward until past its twin — **never** restart the whole scan from scratch.

## 🛡️ Invariant

* Window `[left..right]` is always **contiguous** (no gaps) and contains **zero duplicates**.

## ⚠️ Traps & Gaps to Watch

1. **Check constraints first:** `0 <= len(s) <= 50,000`, any ASCII letter/digit/symbol/space (including empty string `""`!).
2. **Substring means no duplicates anywhere inside the window**, not just adjacent characters.
3. **Complexity precision:**
   * Time is `O(n)` (`2n → O(n)`).
   * Space is `O(min(n, m))` where `m` is the character set size — avoid saying `O(26)` because any ASCII symbol/space is allowed!
4. **Python syntax traps:**
   * `{}` is an empty `dict`, **not** `set()`.
   * Pass `s[left]` (the character), **not** `left` (the index), to `window.remove()`.
   * No need for `list(s)` — strings are directly indexable.

---

## 🐍 Optimal Python Solution

```python
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window = set()                    # Stores the unique characters currently inside our window
        left = 0                          # Left edge of our window
        max_length = 0                    # Longest duplicate-free window we have seen so far

        for right in range(len(s)):       # Expand the right edge 1 character at a time
            while s[right] in window:     # If the new character is already in the room, shrink from the left
                window.remove(s[left])    # Kick out the leftmost character FIRST
                left += 1                 # Slide the left edge forward until the twin is gone
            window.add(s[right])          # Now it's safe to let the new character into the window
            max_length = max(max_length, right - left + 1)  # Measure this valid window and keep the best

        return max_length                 # Return the longest valid substring length
```

* **⏱️ Time Complexity:** `O(n)` — both `left` and `right` advance at most `n` times.
* **💾 Space Complexity:** `O(min(n, m))` — bounded by string length and charset size `m`.
