# LC #981 — Time Based Key-Value Store

**Problem Link:** [Time Based Key-Value Store (LeetCode #981)](https://leetcode.com/problems/time-based-key-value-store/)
**Pattern:** HashMap + Binary Search (Last Valid `<= target`)
**Difficulty:** Medium
**Status:** ✅ Solved

---

## 🎯 Problem in Plain English

Design a time-traveling dictionary (`TimeMap`) with two actions:
* **`set(key, value, timestamp)`:** Save `value` under `key` at the given `timestamp`. (Guarantee: timestamps for `set` always arrive **strictly increasing**!)
* **`get(key, timestamp)`:** Return the value saved under `key` at the **most recent time `<= timestamp`** (now or in the past — **NEVER** the future!). If no such value exists, return `""`.

---

## 🧠 Core Mental Model (Already-Sorted Timeline: `YES, YES, NO, NO`)

* **Aha! Moment:** Because `set()` timestamps arrive strictly increasing, each key's list of `[timestamp, value]` pairs is **already sorted** with zero sorting work!
* On `get(key, timestamp)`, every saved timestamp is either valid (`<= target` -> **YES**) or in the future (`> target` -> **NO**). We want the **LAST (rightmost) YES**:
  * If `arr[mid][0] <= timestamp` (**YES!**): save `result = arr[mid][1]`, then keep searching right (`left = mid + 1`) to see if an even more recent valid timestamp exists!
  * If `arr[mid][0] > timestamp` (**NO, future!**): throw away `mid` and everything to its right (`right = mid - 1`).
* **Invariant:** `result` always holds the best valid value seen so far (starting at `""`). Both moves skip `mid`, so `while left <= right:` stops cleanly.

---

## 📐 ASCII Visual Diagram & Trace

Example: `self.map["food"] = [[1, "a"], [4, "b"], [7, "c"], [10, "d"]]`, call `get("food", 5)`

```text
  index:     0          1          2           3
  list:   [[1,"a"],  [4,"b"],   [7,"c"],   [10,"d"]]     target = 5
  <= 5?:    YES        YES        NO          NO
                        ^
             We want the LAST (biggest) YES!

  Never look into the future!
  If asked get("food", 0) -> nothing <= 0 -> returns ""

  Trace for get("food", 5):
    Start:   L = 0, R = 3, result = ""
    Round 1: mid = 1 -> [4, "b"] -> 4 <= 5 is YES! -> result = "b", left = 2
    Round 2: mid = 2 -> [7, "c"] -> 7 <= 5 is NO!  -> right = 1
    Stop!    L = 2 > R = 1 -> return result = "b"!
```

---

## 🐢 Brute Force & Bottleneck

* **Approach:** In `set()`, append `[timestamp, value]` in `O(1)`. In `get()`, scan the key's list linearly from start to end keeping the latest value with `time <= timestamp`.
* **Time:** `set` = `O(1)`, `get` = `O(n)` | **Space:** `O(M)` total stored entries
* **Bottleneck:** Scanning all `n` entries one by one even though the timestamps are already sorted in strictly increasing order!

```python
class TimeMapBruteForce:
    def __init__(self):
        # Create an empty dictionary mapping each key to its list of [timestamp, value] pairs
        self.map = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        # If the key already exists, append the new pair to its history list
        if key in self.map:
            self.map[key].append([timestamp, value])
        else:
            # Otherwise start a brand-new list for this key
            self.map[key] = [[timestamp, value]]

    def get(self, key: str, timestamp: int) -> str:
        # If the key has never been saved, return an empty string
        if key not in self.map:
            return ""
        # Default answer is empty string in case all saved times are in the future
        result = ""
        # Scan every saved [time, val] pair in order
        for saved_time, saved_val in self.map[key]:
            # If this entry happened at or before target time, update our best answer
            if saved_time <= timestamp:
                result = saved_val
            else:
                # Since timestamps are sorted, everything after this is in the future so stop
                break
        # Return the latest valid value found
        return result
```

---

## ⚡ Optimal Solution (HashMap + Binary Search)

* **Time:** `set` = `O(1)` | `get` = `O(log n)`
* **Space:** `get` extra space = `O(1)` | Total `TimeMap` storage = `O(M)` for `M` saved entries

```python
class TimeMap:

    def __init__(self):
        # Create an empty dictionary to store key -> list of [timestamp, value] pairs
        self.map = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        # If we already have a history list for this key, append the new pair at the end
        if key in self.map:
            self.map[key].append([timestamp, value])
        else:
            # Otherwise create a new history list starting with this [timestamp, value] pair
            self.map[key] = [[timestamp, value]]

    def get(self, key: str, timestamp: int) -> str:
        # If the key does not exist in our dictionary, return an empty string right away
        if key not in self.map:
            return ""
        else:
            # Start left at the beginning of this key's history list
            left = 0
            # Grab the sorted list of [timestamp, value] pairs for this key
            arr = self.map[key]
            # Start right at the last valid index (len - 1 prevents IndexError!)
            right = len(arr) - 1
            # Default answer is empty string if every saved time is in the future
            result = ""

            # Keep searching while our range [left, right] still has at least 1 entry
            while left <= right:
                # Pick the middle index of the current range
                mid = (left + right) // 2

                # Check if the middle entry's timestamp is at or before the asked timestamp
                if arr[mid][0] <= timestamp:
                    # Save this entry's string value as our best valid answer so far
                    result = arr[mid][1]
                    # Keep searching right to see if an even more recent valid timestamp exists
                    left = mid + 1
                else:
                    # Middle timestamp is in the future, so throw away mid and the right half
                    right = mid - 1

        # Return the most recent valid value found (or "" if none existed)
        return result
```

---

## ⚠️ Traps to Watch

1. **Never look into the future:** "Nearest" is wrong if that timestamp is `> target`. Always require `saved_time <= timestamp`.
2. **Index inside the pair:** `arr[mid]` is `[timestamp, value]`, so compare **`arr[mid][0] <= timestamp`** and save **`result = arr[mid][1]`**!
3. **Default `result = ""` (not `0`):** Must return an empty string if no valid timestamp exists.
4. **Set `right = len(arr) - 1`:** Forgetting `- 1` causes an `IndexError`.
5. **No early return on `<=`:** Finding one valid timestamp does not mean it is the most recent one; save `result` and keep pushing `left = mid + 1`!
6. **Never swap pointer directions:** `left` always moves forward (`mid + 1`) and `right` always moves backward (`mid - 1`).
