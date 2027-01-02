# 🎯 Engineering Learning — Interview Prep Dashboard

> Auto-generated from the independent track progress files via `python3 scripts/prep.py sync`. Do not hand-edit tables here.

## 🧭 Learning Tracks

| Track | Learning instructions | Notes | Progress |
| --- | --- | --- | --- |
| LeetCode | [Playbook](./AGENTS.md) | Problem notes below | [Tracker](./progress/tracker.json) |
| System design | [Playbook](./system-design/AGENTS.md) | [Concept journal](./system-design/concept-journal.md) | [15 understood (0 mastered), 9 reviews due](./system-design/progress.json) |
| AI | [Playbook](./ai-learning/AGENTS.md) | [Concept journal](./ai-learning/concept-journal.md) | [0 understood (0 mastered), 0 reviews due](./ai-learning/progress.json) |

Progress is evidence-based; tracks have independent review schedules.

## 💻 LeetCode Sprint

**Sprint Mode:** 4–6 Week Full-Time Sprint · **2-3 New + 3 Blind Interleaved Reviews / Day** + **1x/Week 45-Min Blind Mock (Sunday)**  
**Roadmap:** `Backtracking (finish core) → Trees → Graphs → Heaps → Linked Lists → 1D/2D DP → Intervals/Greedy → Two Pointers/Hashing`  
**Progress:** **27 / 110** sprint target (`7` Easy · `19` Medium · `1` Hard — **74% Med/Hard** · **0** Mastered)  
**Queue (2027-01-02):** **1** due today · **26** overdue  
**First-Try AC Streak:** 🔥 **0** · **Rate:** Tracking started

## ⚡ Quick Commands

```bash
python3 scripts/prep.py today      # 3 blind interleaved reviews (topics hidden)
python3 scripts/prep.py flash 5    # 5-min blind flash triage on overdue backlog
python3 scripts/prep.py mock       # Draw 2 blind Medium/Hard problems for weekly mock
python3 scripts/prep.py retro      # Progress bar, First-Try AC rate & top active bugs
python3 scripts/prep.py log <id> <pass|fail|triage-ok|triage-fail|easy-grad|practice> [--bug id] [--clean id]
```

See [PATTERN-TRIGGERS.md](./PATTERN-TRIGGERS.md) for the 1-page problem → pattern router and [AGENTS.md](./AGENTS.md) for the full sprint playbook & adaptive learning profile.

---

## 📊 Spaced-Repetition Review Tracker

| # | Problem | Pattern | Diff | Status | Int | Last | Next |
| :-: | --- | --- | :-: | :-: | :-: | :-: | :-: |
| 1 | [LC #121 — Best Time to Buy and Sell Stock](./01-sliding-window/lc-121-best-time-to-buy-and-sell-stock.md) | Sliding Window / Running Min | Easy | ✅ Solved | 3d | 2026-12-26 | 2026-12-29 |
| 2 | [LC #219 — Contains Duplicate II](./01-sliding-window/lc-219-contains-duplicate-ii.md) | Sliding Window (Fixed) | Easy | ✅ Solved | 7d | 2026-12-20 | 2026-12-30 |
| 3 | [LC #3 — Longest Substring Without Repeating Characters](./01-sliding-window/lc-3-longest-substring-without-repeating-characters.md) | Sliding Window (Variable) | Medium | 🟨 Learned | 1d | 2026-12-18 | 2026-12-28 |
| 4 | [LC #424 — Longest Repeating Character Replacement](./01-sliding-window/lc-424-longest-repeating-character-replacement.md) | Sliding Window (Variable + Freq Map) | Medium | ✅ Solved | 3d | 2026-12-18 | 2026-12-28 |
| 5 | [LC #567 — Permutation in String](./01-sliding-window/lc-567-permutation-in-string.md) | Sliding Window (Fixed + Freq Map) | Medium | ✅ Solved | 3d | 2027-01-01 | 2027-01-02 |
| 6 | [LC #209 — Minimum Size Subarray Sum](./01-sliding-window/lc-209-minimum-size-subarray-sum.md) | Sliding Window (Variable — Minimize) | Medium | ✅ Solved | 3d | 2026-12-17 | 2026-12-20 |
| 7 | [LC #658 — Find K Closest Elements](./01-sliding-window/lc-658-find-k-closest-elements.md) | Sliding Window / Two Pointers | Medium | ✅ Solved | 7d | 2026-12-20 | 2026-12-30 |
| 8 | [LC #704 — Binary Search](./02-binary-search/lc-704-binary-search.md) | Binary Search (Classic) | Easy | ✅ Solved | 7d | 2026-12-20 | 2026-12-27 |
| 9 | [LC #35 — Search Insert Position](./02-binary-search/lc-35-search-insert-position.md) | Binary Search (Lower Bound) | Easy | ✅ Solved | 3d | 2026-12-24 | 2026-12-28 |
| 10 | [LC #69 — Sqrt(x)](./02-binary-search/lc-69-sqrtx.md) | Binary Search on the Answer | Easy | ✅ Solved | 3d | 2026-12-21 | 2026-12-24 |
| 11 | [LC #374 — Guess Number Higher or Lower](./02-binary-search/lc-374-guess-number-higher-or-lower.md) | Binary Search (Interactive API) | Easy | ✅ Solved | 1d | 2026-12-31 | 2027-01-01 |
| 12 | [LC #74 — Search a 2D Matrix](./02-binary-search/lc-74-search-a-2d-matrix.md) | Binary Search (Virtual 1D Index) | Medium | ✅ Solved | 7d | 2026-12-21 | 2026-12-31 |
| 13 | [LC #153 — Find Minimum in Rotated Sorted Array](./02-binary-search/lc-153-find-minimum-in-rotated-sorted-array.md) | Binary Search (Rotated / Squeeze to 1) | Medium | ✅ Solved | 3d | 2026-12-18 | 2026-12-24 |
| 14 | [LC #33 — Search in Rotated Sorted Array](./02-binary-search/lc-33-search-in-rotated-sorted-array.md) | Binary Search (Rotated / Clean Half) | Medium | ✅ Solved | 7d | 2026-12-20 | 2026-12-27 |
| 15 | [LC #81 — Search in Rotated Sorted Array II](./02-binary-search/lc-81-search-in-rotated-sorted-array-ii.md) | Binary Search (Rotated + Duplicates) | Medium | ✅ Solved | 1d | 2026-12-18 | 2026-12-20 |
| 16 | [LC #981 — Time Based Key-Value Store](./02-binary-search/lc-981-time-based-key-value-store.md) | HashMap + Binary Search (Last Valid) | Medium | ✅ Solved | 3d | 2026-12-17 | 2026-12-23 |
| 17 | [LC #875 — Koko Eating Bananas](./02-binary-search/lc-875-koko-eating-bananas.md) | Binary Search on the Answer | Medium | ✅ Solved | 3d | 2026-12-17 | 2026-12-20 |
| 18 | [LC #1011 — Capacity To Ship Packages Within D Days](./02-binary-search/lc-1011-capacity-to-ship-packages-within-d-days.md) | Binary Search on the Answer | Medium | ✅ Solved | 3d | 2026-12-17 | 2026-12-20 |
| 19 | [LC #410 — Split Array Largest Sum](./02-binary-search/lc-410-split-array-largest-sum.md) | Binary Search on the Answer | Hard | ✅ Solved | 3d | 2026-12-28 | 2026-12-31 |
| 20 | [LC #20 — Valid Parentheses](./03-stack/lc-20-valid-parentheses.md) | Stack (LIFO Matching) | Easy | ✅ Solved | 3d | 2026-12-31 | 2027-01-01 |
| 21 | [LC #155 — Min Stack](./03-stack/lc-155-min-stack.md) | Stack (Pair [val, curr_min]) | Medium | ✅ Solved | 1d | 2026-12-26 | 2026-12-27 |
| 22 | [LC #739 — Daily Temperatures](./03-stack/lc-739-daily-temperatures.md) | Stack (Monotonic Decreasing) | Medium | ✅ Solved | 1d | 2026-12-24 | 2026-12-26 |
| 23 | [LC #150 — Evaluate Reverse Polish Notation](./03-stack/lc-150-evaluate-reverse-polish-notation.md) | Stack (Postfix Eval) | Medium | ✅ Solved | 1d | 2026-12-25 | 2026-12-27 |
| 24 | [LC #78 — Subsets](https://leetcode.com/problems/subsets/) | Backtracking (Subsets) | Medium | ✅ Solved | 1d | 2026-12-30 | 2026-12-31 |
| 25 | [LC #39 — Combination Sum](https://leetcode.com/problems/combination-sum/) | Backtracking (Unbounded Reuse) | Medium | ✅ Solved | 1d | 2026-12-27 | 2026-12-29 |
| 26 | [LC #46 — Permutations](https://leetcode.com/problems/permutations/) | Backtracking (Copy-list Permutations) | Medium | ✅ Solved | 1d | 2026-12-30 | 2026-12-31 |
| 27 | [LC #47 — Permutations II](https://leetcode.com/problems/permutations-ii/) | Backtracking (Duplicate Branch Pruning) | Medium | 🟨 Learned | 1d | 2026-12-31 | 2027-01-01 |

---

## 🧭 Pattern Guides

* [01 — Sliding Window](./01-sliding-window/README.md) (7 solved)
* [02 — Binary Search](./02-binary-search/README.md) (12 solved)
* [03 — Stack](./03-stack/README.md) (4 solved)
* [04 — Backtracking](./04-backtracking/README.md) (4 solved)

---

## 🎯 5-Point Pre-Submit Bug Bounty (3 Clean Streak Retires a Rule)

| ID | Rule | Hits | Streak | Check BEFORE Clicking Run/Submit | Seen In |
| --- | --- | :-: | :-: | --- | --- |
| `empty-base-return` | Empty / 1-item / Return | 6 | 0/3 | Handled "" / [] / len 1? Returned inside base case? Called helper & returned result? | #1011, #3, #20, #209, #155, #46 |
| `var-condition-check` | Variable & Condition Sanity | 6 | 0/3 | Comparing lengths to lengths (len(temp) == len(nums)), checking right container (ele in temp), <= vs <, min() over manual flip? | #81, #3, #410, #155, #150, #46 |
| `state-before-pointer` | State-Before-Pointer / Window Length | 3 | 0/3 | Updated freq map/set BEFORE left += 1? Window length is right - left if right already incremented (else + 1)? | #424, #3, #46 |
| `loop-progress-guard` | Loop Progress & Stack Guards | 6 | 0/3 | Every if/else moves a pointer or shrinks space? Checked if stack: before stack[-1]? Popped right then left? Append outside while? | #424, #81, #153, #739, #20, #150 |
| `search-bounds-math` | Search Bounds & Math | 4 | 1/3 | Defined [lo, hi] as exact smallest/largest valid ANSWER (Koko [1..max], Ship/Split [max..sum], Classic n-1)? Used math.ceil where needed? | #875, #35, #410, #81 |
