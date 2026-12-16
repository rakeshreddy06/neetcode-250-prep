# LC #567 — Permutation in String

* **LeetCode Link:** [Permutation in String](https://leetcode.com/problems/permutation-in-string/)
* **Difficulty:** Medium · **Pattern:** Sliding Window (Fixed + Frequency Map)
* **Status:** ✅ Solved

---

## 🐢 Brute Force & Bottleneck

**Technique:** Build a frequency dict for `s1`, then grab every length-`m` substring of `s2` (where `m = len(s1)`, `n = len(s2)`), build a fresh frequency dict for that slice, and check if it matches `s1`'s counts.

```python
if len(s1) > len(s2):                               # If s1 is longer than s2, it can never fit inside s2
    return False
d1 = {}                                             # Letter counts we need to match (from s1)
for ch in s1:
    d1[ch] = d1.get(ch, 0) + 1                      # Count each letter in s1

m = len(s1)                                         # Fixed window size = length of s1
for i in range(len(s2) - m + 1):                    # Try every starting spot in s2 where a length-m slice fits
    d2 = {}                                         # Fresh letter counter for this slice
    for ch in s2[i : i + m]:                        # Count every letter in the slice from scratch
        d2[ch] = d2.get(ch, 0) + 1
    if d1 == d2:                                    # Exact same letter counts? Found a permutation!
        return True
return False                                        # No slice matched s1's letter counts
```

* **⏱️ Time:** `O(m * n)` · **💾 Space:** `O(1)` _(at most 26 lowercase English letters)_
* **🚧 Bottleneck:** Every adjacent window shares `m - 1` identical letters, yet brute force throws `d2` away and recounts all `m` letters from scratch on every shift!

---

## 💡 Aha! Moment

1. A permutation of `s1` is any contiguous substring of `s2` with the **exact same length (`len(s1)`)** and **exact same letter counts** (order doesn't matter).
2. Sliding a fixed-size window by 1 step only needs **2 tiny updates**: **add `s2[right]`** (walks in) and **subtract `s2[left]`** (walks out).
3. **Early exit is 100% safe:** the moment `d1 == d2`, return `True` immediately!

## 🛡️ Invariant

* `d2` always holds the exact **non-zero** letter counts of the current length-`len(s1)` window inside `s2`.
* Whenever a count drops to `0`, delete its key from `d2` so `d1 == d2` stays accurate.

## ⚠️ Traps & Gaps to Watch

1. **Zero-count dictionary trap:** `{'a': 1, 'b': 1, 'i': 0} == {'a': 1, 'b': 1}` evaluates to **`False`** in Python — always `del d2[s2[left]]` when a count hits `0`!
2. **Slide FIRST, check `d1 == d2` SECOND:** Checking `if d1 == d2:` _before_ sliding inside the `while` loop skips checking the very last window at the end of `s2` (e.g., `s1 = "ab"`, `s2 = "cba"`).
3. **Edge guard:** Always check `if len(s1) > len(s2): return False` right at the top.
4. **Watch `s1` vs `s2` and `d1` vs `d2` swaps:** Build `d1` from `s1` (starting at `1`, not `0`), and update/delete on `d2` using `s2[left]`.

---

## 🐍 Optimal Python Solution

```python
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):                     # Edge case: s1 can't fit inside a shorter s2
            return False
        d1 = {}                                   # Target letter counts from s1
        d2 = {}                                   # Current window letter counts inside s2
        for ele in s1:                            # Build the target count dictionary from s1
            d1[ele] = d1.get(ele, 0) + 1

        left = 0                                  # Left edge of our fixed-size window
        right = 0                                 # Right edge of our fixed-size window
        while right < len(s1):                    # Fill the very first window of size len(s1)
            d2[s2[right]] = d2.get(s2[right], 0) + 1  # Add letter at right into window counts
            right += 1                            # Move right forward
        if d1 == d2:                              # Does the very first window already match?
            return True                           # Yes! Exit immediately

        while right < len(s2):                    # Slide the fixed window 1 step at a time across s2
            d2[s2[right]] = d2.get(s2[right], 0) + 1  # Add the new letter walking in on the right
            right += 1                            # Advance right edge
            d2[s2[left]] = d2.get(s2[left], 0) - 1    # Subtract the old letter walking out on the left
            if d2[s2[left]] == 0:                 # Did that letter's count drop to 0?
                del d2[s2[left]]                  # Delete it so zero-counts don't break d1 == d2!
            left += 1                             # Advance left edge
            if d1 == d2:                          # Check if this newly slid window matches s1
                return True                       # Match found! Exit immediately

        return False                              # Reached the end of s2 with no permutation found
```

* **⏱️ Time Complexity:** `O(n)` — both pointers move at most `n` steps and comparing dicts of at most **26 lowercase letters** takes `O(26) = O(1)` per step (`O(26n) = O(n)`).
* **💾 Space Complexity:** `O(1)` — `d1` and `d2` hold at most 26 lowercase English letters (`a–z`).
