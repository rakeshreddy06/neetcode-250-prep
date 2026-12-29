# 04 — Backtracking

## Core Pattern
Build a solution one step at a time using recursion:
1. **Base case:** If the current path is a valid solution, save a copy and `return`.
2. **Choose:** Pick a valid next option.
3. **Explore:** Recurse with the updated choice.
4. **Unchoose (Backtrack):** Undo the choice (or pass a fresh copy like `temp + [ele]`) before trying the next option.

## Completed Problems
| # | Problem | Notes | Status | Next Review |
| :-: | --- | --- | :-: | :-: |
| 78 | LC #78 — Subsets | Take/skip or loop template | ✅ Completed (2026-12-27) | Ready for active recall |
| 39 | LC #39 — Combination Sum | Reuse index `i` for unbounded picks | ✅ Completed (2026-12-27) | Ready for active recall |
| 46 | LC #46 — Permutations | Copy-list `dfs(temp + [ele])` approach | ✅ Completed (2026-12-28) | 2026-12-29 |

## Traps to Watch (from LC 46)
- Compare `len(temp) == len(nums)` (not `temp == len(nums)`).
- Check `if ele in temp:` (not `if ele in nums:`).
- Always `return` inside the base case.
- Pass `temp + [ele]` into `dfs(...)` rather than overwriting `temp`.
- Don't forget to call `dfs([])` and `return result`.
