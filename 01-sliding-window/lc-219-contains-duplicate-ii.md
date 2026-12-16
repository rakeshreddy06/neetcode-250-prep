# LC #219 — Contains Duplicate II

* **LeetCode Link:** [Contains Duplicate II](https://leetcode.com/problems/contains-duplicate-ii/)
* **Difficulty:** Easy · **Pattern:** Sliding Window (Fixed)
* **Status:** ✅ Learned

---

## 🐢 Brute Force & Bottleneck

**Technique:** For every index `i`, scan the next `k` elements (`j` from `i + 1` up to `min(i + k, n - 1)`) to see if `nums[i] == nums[j]`.

```python
for i in range(len(nums)):                          # Pick each number at index i
    for j in range(i + 1, min(i + k + 1, len(nums))):  # Check up to k spots ahead (without going past the end)
        if nums[i] == nums[j]:                      # Found a matching number within distance k?
            return True                             # Stop right away and return True
return False                                        # Checked every nearby pair and found no match
```

* **⏱️ Time:** `O(n · k)` _(worst case `O(n²)` when `k ≈ n`)_ · **💾 Space:** `O(1)`
* **🚧 Bottleneck:** Adjacent windows `[i..i+k]` and `[i+1..i+k+1]` share `k - 1` elements, yet brute force re-scans all of them from scratch on every step!

---

## 💡 Aha! Moment

Keep a moving spotlight (**HashSet**) of at most `k` recent elements. The moment a new element is already inside the spotlight, return `True` immediately!

## 🛡️ Invariant

* `window` holds at most `k` unique elements from the last `k` indices.
* Whenever `right - left > k`, evict `nums[left]` **before** doing `left += 1`.

## ⚠️ Traps & Gaps to Watch

1. **Distance = index difference `j - i`** (adjacent elements have distance `1`, never `0`).
2. **`k = 0` always returns `False`** (two distinct indices can never have `j - i <= 0`).
3. **Early-exit safety:** Returning `True` immediately on a match avoids `KeyError` later when duplicate values leave a `set` that only stores unique items.
4. **Eviction order:** Always `window.remove(nums[left])` _before_ `left += 1`.

---

## 🐍 Optimal Python Solution

```python
class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        window = set()                    # Spotlight holding the last k numbers we saw (instant lookup)
        left = 0                          # Left edge of our moving spotlight

        for right in range(len(nums)):    # Move the right edge forward 1 number at a time
            if right - left > k:          # Is the oldest number now more than k steps behind?
                window.remove(nums[left]) # Kick the oldest number out of the spotlight FIRST
                left += 1                 # Slide the left edge forward by 1
            if nums[right] in window:     # Is today's number already inside our spotlight?
                return True               # Yes! Duplicate found within distance k, exit immediately
            window.add(nums[right])       # Otherwise, add today's number into the spotlight

        return False                      # Scanned the whole list with no nearby duplicate
```

* **⏱️ Time Complexity:** `O(n)` — each element is added and removed at most once.
* **💾 Space Complexity:** `O(min(n, k))` — the set holds at most `k` elements.
