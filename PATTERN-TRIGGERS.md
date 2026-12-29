# 🧭 PATTERN-TRIGGERS — 1-Page Problem → Pattern Router

Use this during **Blind Reviews** and **Mocks** to map prompt clues → pattern → canonical Python template.

| If the prompt says… | Pattern | Core Invariant / Mental Model | #1 Trap |
| --- | --- | --- | --- |
| **Contiguous** subarray/substring + optimize length/sum (no negatives for sum) | **Sliding Window** | 3-Beat Room: add `right` → shrink `left` while broken → measure | Update `mem` BEFORE `left += 1`; length is `right - left + 1` |
| **Sorted** array, rotated sorted, or "find exact spot / first true" | **Binary Search (Index)** | Throw away half each step; `left <= right` (skip `mid`) or `left < right` (keep `mid`) | Left-half check in rotated uses `<=`; shrink both on dupes |
| **"Minimum possible max / maximum possible min"** + greedy check in `O(n)` | **Binary Search on Answer** | Answer space is `NO, NO, YES, YES`; search `[lo..hi]` values, not indices | Range: `[1..max]` vs `[max..sum]`; start `count = 1` |
| **Match latest opener**, "next warmer/greater/smaller", postfix eval, undo/`O(1)` min | **Stack / Monotonic Stack** | LIFO waiting list of unresolved items; pop when new item resolves top | Guard `if stack:`; `append` outside `while`; pop `right` then `left` |
| **"All subsets / combinations / permutations"**, small `n` (`n <= 20`) | **Backtracking** | Decision tree: Base case + `return` → loop choices → recurse → undo/copy | `len(temp) == len(nums)`, `ele in temp`, don't overwrite `temp` |
| **Hierarchical data**, path sum, depth, LCA, validate BST | **Trees (DFS / BFS)** *(upcoming)* | Trust the recursion: solve child subtrees, combine at node (or level queue) | Check `if not node:` base case before accessing `.val` / `.left` |
| **Grid islands, shortest unweighted path, prerequisites/dependencies** | **Graphs (BFS / DFS / Topo)** *(upcoming)* | Mark visited **when pushing** to queue/stack; BFS = shortest edge count | Cycles! Never skip `visited`; check bounds `0 <= r < R and 0 <= c < C` |
| **"Top K", "Kth largest", merge K sorted lists, running median** | **Heap (Priority Queue)** *(upcoming)* | Keep a size-`k` VIP club (`min-heap` for top `k` largest) | Python `heapq` is a **min-heap** (negate values for max-heap) |
| **In-place reorder, cycle detection, merge/reverse nodes** | **Linked Lists** *(upcoming)* | Dummy head eliminates edge cases; fast/slow pointers find middle/cycle | Save `nxt = curr.next` BEFORE rewiring `curr.next` |
| **Count ways / min cost / max score** with overlapping choices | **Dynamic Programming (1D/2D)** *(upcoming)* | State = subproblem answer; recurrence = transition from smaller states | Base case init & loop direction (never read unwritten cells) |
| **Overlapping meetings, merge ranges, max non-overlapping** | **Intervals / Greedy** *(upcoming)* | Sort by start (merge) or end time (max non-overlapping), sweep once | Touching endpoints: check `<` vs `<=` in problem statement |
