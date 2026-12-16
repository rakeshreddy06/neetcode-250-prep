# LC #121 — Best Time to Buy and Sell Stock

* **LeetCode Link:** [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/)
* **Difficulty:** Easy · **Pattern:** Sliding Window / Running Min
* **Status:** ✅ Learned

---

## 🐢 Brute Force & Bottleneck

**Technique:** Try every possible `(buy_day, sell_day)` pair where `buy < sell` using two nested loops, and track the maximum `prices[sell] - prices[buy]`.

```python
max_profit = 0                                      # Start with 0 profit (we can choose not to trade)
for i in range(len(prices)):                        # Try every day i as our buy day
    for j in range(i + 1, len(prices)):             # Try every later day j as our sell day
        max_profit = max(max_profit, prices[j] - prices[i])  # Keep the biggest profit we see
return max_profit                                   # Return the best profit overall
```

* **⏱️ Time:** `O(n²)` · **💾 Space:** `O(1)`
* **🚧 Bottleneck:** For every sell day `j`, we re-compare it against _every_ earlier buy day `i`, even though only the **single lowest price** before `j` can ever give the best profit!

---

## 💡 Aha! Moment

A cheaper price today **always** beats any older, higher buy price for every future day — so you never need to look back.

## 🛡️ Invariant

* `min_price` = cheapest price seen so far.
* `max_profit` = best profit seen so far (`price - min_price`).

## ⚠️ Traps & Gaps to Watch

1. Only **1 buy and 1 sell** are allowed (you cannot buy and sell multiple times).
2. **Space complexity `O(1)`** counts extra variables (just 2 sticky notes: `min_price` and `max_profit`), **not** the input array size.
3. If today's price updates `min_price`, today's profit is `0`, so using `elif` skips the redundant profit check.

---

## 🐍 Optimal Python Solution

```python
class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_price = float("inf")          # Start with infinity so day 1's price is guaranteed to be cheaper
        max_profit = 0                    # Start with 0 profit (if prices only go down, we return 0)

        for price in prices:              # Walk through each day's price one by one
            if price < min_price:         # Found a new cheapest day to buy?
                min_price = price         # Remember this new lowest buy price
            elif price - min_price > max_profit:  # Otherwise, check if selling today beats our best profit
                max_profit = price - min_price    # Update our best profit so far

        return max_profit                 # Return the highest profit we found
```

* **⏱️ Time Complexity:** `O(n)` — single pass through `prices`.
* **💾 Space Complexity:** `O(1)` — two scalar variables.
