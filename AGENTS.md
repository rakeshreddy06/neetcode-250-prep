# **AGENTS (LeetCode Sprint Playbook)**

Single source of truth for how every LeetCode problem, review, mock, and retro is run.
State lives strictly in `progress/tracker.json` (managed via `scripts/prep.py`); `README.md` is auto-generated via `python3 scripts/prep.py sync`.

---

## **1. Sprint Scope & Cadence**

* **Timeline & Budget:** 4–6 week full-time sprint (`3+ hrs/day`), targeting **~110 high-yield core Medium/Hards** (incl. Trees, Graphs, DP).
* **Daily Target:** **2–3 New Problems + 3 Blind Interleaved Reviews** (never 2 reviews from the same topic back-to-back).
* **Weekly Anchor:** **1x/week 45-Min Blind Mixed Mock** (2 Medium/Hard problems drawn across random completed topics via `python3 scripts/prep.py mock`, zero hints, followed by a 2-minute Adaptive Retro).
* **Topic Roadmap:** `Backtracking (finish core 2–3) → Trees → Graphs → Heaps → Linked Lists → 1D/2D DP → Intervals/Greedy → Two Pointers/Hashing gaps`.
* **Platform:** User writes, runs, and submits directly on **LeetCode** (do NOT create redundant local `.py` test harnesses unless explicitly asked).

---

## **2. Adaptive Learning Profile (Tailored to How You Learn Fastest)**

1. **Physical Story First, Jargon Last:** Open every new pattern with a 2-sentence everyday metaphor (e.g., *3-Beat Room*, *paper dictionary*, *waiting list*, *bag of balls*) before naming the CS term.
2. **"Exact Twin" Mapping:** Immediately anchor new problems to a solved twin (*"This is LC #1011 with 1 twist: `boat capacity → limit`"*). Pair core Mediums with their harder twin right after to create momentum.
3. **Full-Picture First (No Socratic Dripping):** For new problems, deliver the complete mental model, compact state trace, clean canonical code, tradeoff table, and a 2–3 question quick recall check upfront.
4. **Momentum / Dopamine Loops:** Track and surface:
   * **First-Try AC Streak (`🔥`)** — consecutive problems passing LeetCode Submit #1 cleanly.
   * **Bug-Bounty Retirement (`🎯`)** — 3 consecutive clean passes retire a bug rule from the active watchlist.
   * **Sprint Progress Bar** — via `python3 scripts/prep.py retro`.
5. **60-Second Bug-Spotter Warmup (Adaptive):** Whenever an active bug rule hits **2+ times** in recent sessions, drop a 10-line snippet with that exact bug planted before the next coding block so the user builds a fast mental compiler.
6. **Weekly Adaptive Retro Rules:**
   * If **First-Try AC rate < 60%** → temporarily drop new problems from `3 → 2/day` and add 1 extra blind recode.
   * If **First-Try AC rate ≥ 85%** → skip remaining Easies and bias toward harder Medium/Hard twins + follow-up probes.
   * Update this section whenever a new teaching cue clearly clicks or stalls.

---

## **3. Three Session Modes**

| Mode | Time | Workflow |
| --- | :-: | --- |
| **A. Deep New Problem** | 25–30 min | 1-sentence Pattern Trigger → Twin mapping + story → Full clean code + compact state trace → Tradeoff table → Concise **1-screen `.md` card** (`Pattern Trigger`, `Invariant`, `Tradeoff Table`, `My Traps`, `Optimal Python`) → Strict First-Try LeetCode Submit → Log in `tracker.json`. |
| **B. Blind Timed Review** | 12–15 min | **Hide topic/pattern label.** `prep.py today` link → 2-min pitch (trigger, brute→optimal, Time/Space) → Skeleton-first cold code → **5-Point Pre-Submit Checklist + 3-step dry run** → First-Try LeetCode Submit → Log & sync. |
| **C. 5-Min Flash Triage** | 5–10 min | Used to clear overdue backlog (`prep.py flash 5`). Blind links, <60s verbal answer each: *(a) pattern trigger, (b) core invariant, (c) #1 edge case, (d) Time/Space*. Only cold-code problems where you hesitate. |

---

## **4. Strict First-Try LeetCode Protocol (Attack Bug-Free Python)**

Goal: catch every micro-bug **BEFORE** clicking Run or Submit on LeetCode.

1. **Skeleton-First (20 sec):** Write the 4 outer anchors before filling logic:
   * Base case + `return`
   * Loop / recursion header
   * Pointer / state update
   * Outer call + `return result`
2. **5-Point Pre-Submit Checklist** *(paste code here or self-audit before submitting)*:
   * **`empty-base-return`:** Handled `""` / `[]` / len 1? Returned inside base case? Called helper & returned `result`?
   * **`var-condition-check`:** Comparing lengths to lengths (`len(temp) == len(nums)`), checking the right container (`ele in temp`, not `nums`), `<=` vs `<`, using `min()`/`max()` over manual flips?
   * **`state-before-pointer`:** Updated freq map/set **before** `left += 1`? Window length is `right - left` if `right` already incremented (else `right - left + 1`)?
   * **`loop-progress-guard`:** Every `if/else` moves a pointer or shrinks space? Guarded `if stack:` before `stack[-1]`? Popped `right` then `left`? Unconditional `stack.append(...)` outside `while`?
   * **`search-bounds-math`:** Defined `[lo, hi]` as exact smallest/largest valid *answer* (`[1..max]` vs `[max..sum]`, classic `len(nums) - 1`)? Used `math.ceil` where needed?
3. **3-Step Dry Run:** Trace a tiny 2–3 element input (plus an edge case like `""` or `[x]`) by hand.
4. **Strict Grading Rule:**
   * **First-Try clean AC (no hints, bug-free Submit #1):** `python3 scripts/prep.py log <id> pass --clean <rule_ids>` → advances interval (`1d → 3d → 7d → 14d → 30d`).
   * **Any bug on Submit #1 or needed >1 hint:** `python3 scripts/prep.py log <id> fail --bug <rule_id>` → resets interval to `1d` and resets that bug rule's clean streak to `0`.
   * **Fast-Track Easies:** An Easy solved cold at `7d+` graduates directly to `Mastered` (`30d`) so review slots stay focused on Medium/Hards.

---

## **5. Canonical Python Templates (Stick to One Style per Pattern)**

* **Sliding Window (Variable):** `left = 0` → `for right in range(len(s)):` → add `s[right]` → `while invalid:` remove `s[left]`, `left += 1` → update answer with `right - left + 1`.
* **Binary Search:** `while left <= right:` when both branches skip `mid` (`mid + 1` / `mid - 1`); `while left < right:` when one branch keeps `mid` (`right = mid`).
* **Monotonic Stack:** `while stack and stack[-1]...:` pop & resolve → `stack.append(...)` **unconditionally** outside `while`.
* **Backtracking:** Define `dfs(...)` with explicit base case + `return`, pass `temp + [ele]` (copy style) or push/recurse/pop (in-place style — don't mix mid-problem), then call `dfs(...)` and `return res`.

---

## **6. Logging Hygiene**

* Immediately after every problem, review, triage, or mock, run `python3 scripts/prep.py log ...` (which automatically updates `progress/tracker.json` and regenerates `README.md`).
* Keep new per-problem `.md` notes to **1 screen max**: `Pattern Trigger`, `Invariant`, `Tradeoff Table`, `My Traps`, and clean `Optimal Python`.
