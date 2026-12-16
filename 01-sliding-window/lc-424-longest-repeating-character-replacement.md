# LC #424 — Longest Repeating Character Replacement

* **LeetCode Link:** [Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/)
* **Difficulty:** Medium · **Pattern:** Sliding Window (Variable + Frequency Map)
* **Status:** ✅ Solved

---

## 🐢 Brute Force & Bottleneck

**Technique:** Generate every substring `s[i..j]`, count character frequencies inside it, and check whether `(j - i + 1) - max_freq <= k`.

```python
max_length = 0                                      # Longest valid window we have found
for i in range(len(s)):                             # Try every index i as the start of the substring
    counts = {}                                     # Fresh letter counter for this starting spot
    max_freq = 0                                    # Count of the most common letter in this slice
    for j in range(i, len(s)):                      # Grow the substring to the right
        counts[s[j]] = counts.get(s[j], 0) + 1      # Add 1 to the count of the new letter
        max_freq = max(max_freq, counts[s[j]])      # Update the most common letter count
        if (j - i + 1) - max_freq <= k:             # Are the "other" letters <= k replacements?
            max_length = max(max_length, j - i + 1) # Yes! Record this valid length if it's a new best
return max_length                                   # Return the longest valid length found
```

* **⏱️ Time:** `O(n²)` · **💾 Space:** `O(1)` _(at most 26 uppercase letters)_
* **🚧 Bottleneck:** Every new start index `i` rebuilds the frequency map from scratch, even though sliding `left` by 1 only removes a single character's count!

---

## 💡 Aha! Moment

1. Inside any window `[left..right]`, **keep the most frequent letter** and replace the rest: `replacements_needed = (right - left + 1) - max(mem.values())`
2. Follow the **3-Beat Room Rhythm** (`Let in s[right] → Kick out from left while broken → Measure`) so `mem` and `right - left + 1` **always** describe the exact same slice `[left..right]`.
3. **Scan to the end** (no early exit) because a longer valid window could appear later.

## 🛡️ Invariant

* `mem` counts always match `[left..right]` exactly.
* After the `while` loop, `(right - left + 1) - max(mem.values()) <= k` is guaranteed.

## ⚠️ Traps & Gaps to Watch

1. **Do NOT copy LC #3's check-before-add `if / else`:**
   * Checking `max(mem.values())` on an empty `{}` crashes with `ValueError`.
   * Checking `(right - left + 1) - max(mem.values())` _before_ adding `s[right]` mixes a length **WITH** `s[right]` against counts **WITHOUT** `s[right]`!
2. **Don't start `right = 1` with `max_length = 0`** — it skips 1-letter strings like `s = "A"` (returns `0` instead of `1`).
3. **Always decrement `mem[s[left]] -= 1` BEFORE `left += 1`.**

---

## 🐍 Optimal Python Solution

```python
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0                                          # Left edge of our window
        mem = {}                                          # Counts how many times each letter appears in the window
        max_length = 0                                    # Longest valid window seen so far

        for right in range(len(s)):                       # 1. Expand right edge 1 letter at a time
            mem[s[right]] = mem.get(s[right], 0) + 1      # Let s[right] into the room FIRST so counts match length
            while (right - left + 1) - max(mem.values()) > k:  # 2. Need more than k replacements? Window is invalid!
                mem[s[left]] -= 1                         # Subtract the leftmost letter's count FIRST
                left += 1                                 # Shrink the window from the left by 1
            max_length = max(max_length, right - left + 1)  # 3. Window is valid now, record the longest length

        return max_length                                 # Return the best length across the whole string
```

* **⏱️ Time Complexity:** `O(n)` — both pointers move at most `n` steps and `max(mem.values())` scans at most 26 keys (`O(26n) = O(n)`).
* **💾 Space Complexity:** `O(1)` — `mem` holds at most 26 uppercase English letters (`A–Z`).
