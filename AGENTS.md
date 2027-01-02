# **AGENTS (LeetCode Sprint Playbook)**

Single source of truth for how every LeetCode problem, review, mock, and retro is run.
LeetCode state lives strictly in `progress/tracker.json` (managed via `scripts/prep.py`); the shared `README.md` is auto-generated via `python3 scripts/prep.py sync`.

For system design and AI, follow the more specific [system-design/AGENTS.md](./system-design/AGENTS.md) and [ai-learning/AGENTS.md](./ai-learning/AGENTS.md). Each track owns its own concept journal and progress file. Do not write system design or AI outcomes into the LeetCode tracker.

---

## **1. Sprint Scope & Cadence**

* **Timeline & Budget:** 4–6 week full-time sprint (`3+ hrs/day`), targeting **~110 high-yield core Medium/Hards** (incl. Trees, Graphs, DP).
* **Daily Target:** **2–3 New Problems + 3 Blind Interleaved Reviews** (never 2 reviews from the same topic back-to-back).
* **Weekly Anchor:** **1x/week 45-Min Blind Mixed Mock** (2 Medium/Hard problems drawn across random completed topics via `python3 scripts/prep.py mock`, zero hints, followed by a 2-minute Adaptive Retro).
* **Topic Roadmap:** `Backtracking (finish core 2–3) → Trees → Graphs → Heaps → Linked Lists → 1D/2D DP → Intervals/Greedy → Two Pointers/Hashing gaps`.
* **Platform:** User writes, runs, and submits directly on **LeetCode** (do NOT create redundant local `.py` test harnesses unless explicitly asked).

---

## **2. Adaptive Learning Profile (Tailored to How You Learn Fastest)**

1. **Physical Story First, Jargon Last:** Open every new pattern with a short everyday metaphor that frames the problem without revealing the key insight. Introduce technical terms after the learner understands the underlying idea.
2. **"Exact Twin" Mapping:** Ask the learner to identify similarities and differences with a previously solved problem. Offer a twin as a hint only when useful, without giving away the decisive insight. Pair core Mediums with harder twins to reinforce transfer.
3. **Guided Discovery and Step-by-Step Mastery (Primary Teaching Rule):** The goal is independent problem-solving intuition, not reading or memorizing solutions. Never do thinking the learner can reasonably do independently.
   * Ask exactly one focused question at a time and wait for the learner's response. Do not bundle future steps, reveal answers prematurely, or advance before checking understanding.
   * Follow the discovery sequence: understand inputs, outputs, constraints and edge cases → manually solve a small example → derive brute force → identify the bottleneck → discover an improvement and explain its invariant → write Python independently → dry-run and derive time/space complexity.
   * Use first-principles reasoning and Feynman-style teach-back: ask the learner to explain why each step works in simple words, not just repeat terminology. Check transfer with a small changed example when needed.
   * If the learner struggles, diagnose the specific gap, offer one small non-revealing hint at a time, and wait for another attempt. Explain only the missing concept if needed; then return control to the learner. Do not withhold useful explanations when explicitly requested.
   * Do not provide canonical code, a complete decision tree, the optimized invariant, or a full worked solution upfront. After the learner has derived the approach and attempted implementation (or explicitly requests the solution), review the code and summarize the canonical solution and tradeoffs.
   * Understanding takes priority over pace and first-try acceptance. Session times and daily targets are planning guides, not reasons to rush or skip a conceptual gap. Preserve strict submission and review grading rules; never claim mastery or acceptance without evidence.
   * Blind reviews and mocks retain their existing no-pattern-hint and grading protocols; guided teaching does not turn a blind assessment into a coached pass.
4. **Momentum / Dopamine Loops:** Track and surface:
   * **First-Try AC Streak (`🔥`)** — consecutive problems passing LeetCode Submit #1 cleanly.
   * **Bug-Bounty Retirement (`🎯`)** — 3 consecutive clean passes retire a bug rule from the active watchlist.
   * **Sprint Progress Bar** — via `python3 scripts/prep.py retro`.
5. **60-Second Bug-Spotter Warmup (Adaptive):** Whenever an active bug rule hits **2+ times** in recent sessions, drop a 10-line snippet with that exact bug planted before the next coding block so the user builds a fast mental compiler.
6. **Weekly Adaptive Retro Rules:**
   * If **First-Try AC rate < 60%** → temporarily drop new problems from `3 → 2/day` and add 1 extra blind recode.
   * If **First-Try AC rate ≥ 85%** → skip remaining Easies and bias toward harder Medium/Hard twins + follow-up probes.
   * Update this section whenever a new teaching cue clearly clicks or stalls.


7. **Prerequisite-First Discovery:** Before a target problem, identify the smallest set of relevant prerequisite problems and order them by conceptual difficulty. Verify mastery with a small retrieval question or independent attempt; teach only missing foundations. Do not unnecessarily repeat mastered prerequisites. For reviews, select problems from the actual tracker rather than guessing what the learner has solved.
8. **Separate Requirements from Invented Algorithmic Rules:** Explicitly distinguish what the problem requires from what the algorithm chooses to enforce for efficiency or correctness. Start from the simplest valid brute-force approach, expose the redundant work or failure through a concrete example, then derive an optimization as a deliberate design choice. Explain why it preserves all valid answers and what would happen without it. Introduce the technical name (e.g., symmetry breaking) only after the idea clicks.
9. **State-First Visual Dry Runs for Recursion:** Before asking the learner to reason about a recursive condition, establish the execution model using a tiny example. Reveal one branch or level at a time; do not disclose the full optimized decision tree upfront.
   * Label recursion depth, current path, local loop index, candidate value, and the exact state of relevant collections (e.g., `visited`, `subset`, or `start`). Clearly distinguish indices from values, and a current branch from sibling branches.
   * Show state before choosing, after choosing and entering the next call, and after returning and undoing the choice. Explain when the loop restarts, when it resumes, and whether a collection is shared or copied.
   * Compare the same candidate at two different recursion states. Ask the learner to predict one decision, then use that prediction to derive each Boolean condition. Separate independent skip reasons before combining them with `or`; explain why each part of a compound `and` is necessary.
   * **Teaching cue from LC 47 — Permutations II (2026-12-31):** The breakthrough came when recursion levels and restored state were made explicit and the ordering of identical indices was identified as an artificial symmetry-breaking convention, not a requirement that all permutation values follow sorted order. With sorted `[1, 1, 2]`, after exploring index 0 and returning to depth 0, `visited` is empty; starting with index 1 would duplicate the earlier branch. At depth 1 on the branch that selected index 0, `visited = {0}`; index 1 is a valid remaining occurrence and must be allowed. This contrast explains the previous-index membership check. Use this as a reference for coaching, not a solution to reveal before discovery.
10. **Diagnose Confusion Rather Than Repeat:** If an explanation does not land, stop rephrasing it or asking more questions about the same abstraction. Identify whether the missing prerequisite is execution state, data representation, index vs. value, control flow, Boolean logic, problem semantics, or the purpose of a design choice. Ask one atomic diagnostic question, use a minimal contrasting example or visual trace, then return to the original problem once that gap is resolved. Avoid prolonged sequences of trivial leading questions when a direct explanation of the missing mental model would help.
11. **Evidence of Understanding and Transfer:** Ask the learner to reconstruct the reasoning, predict the result of removing or changing a condition, and apply the idea to a small changed case as needed. Accept an adequate explanation; use at most one targeted follow-up for a material misconception before providing the missing explanation. Derive complexity from recursion levels, operation counts, and stored state; distinguish auxiliary space from output space. Preserve the existing independent implementation, strict submission, blind review, and spaced-repetition protocols. The learning goal is reconstructing an algorithm independently, not memorizing a particular condition.

---

## **3. Three Session Modes**

| Mode | Time | Workflow |
| --- | :-: | --- |
| **A. Deep New Problem** | 25–30 min (flexible) | Guided discovery, one question at a time: problem understanding → manual example → brute force → bottleneck → optimized invariant → learner-written code → dry run and complexity → Strict First-Try LeetCode Submit → Concise **1-screen `.md` card** (`Pattern Trigger`, `Invariant`, `Tradeoff Table`, `My Traps`, `Optimal Python`) after learning → Log in `tracker.json`. |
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

These are reference templates for feedback and post-discovery consolidation, not solutions to reveal upfront during new-problem training.

* **Sliding Window (Variable):** `left = 0` → `for right in range(len(s)):` → add `s[right]` → `while invalid:` remove `s[left]`, `left += 1` → update answer with `right - left + 1`.
* **Binary Search:** `while left <= right:` when both branches skip `mid` (`mid + 1` / `mid - 1`); `while left < right:` when one branch keeps `mid` (`right = mid`).
* **Monotonic Stack:** `while stack and stack[-1]...:` pop & resolve → `stack.append(...)` **unconditionally** outside `while`.
* **Backtracking:** Define `dfs(...)` with explicit base case + `return`, pass `temp + [ele]` (copy style) or push/recurse/pop (in-place style — don't mix mid-problem), then call `dfs(...)` and `return res`.

---

## **6. Logging Hygiene**

Record only observed learning outcomes and actual user-reported or verified LeetCode submissions. Do not mark a problem solved or mastered merely because an explanation or code was shown.

* Immediately after every problem, review, triage, or mock, run `python3 scripts/prep.py log ...` (which automatically updates `progress/tracker.json` and regenerates `README.md`).
* Keep new per-problem `.md` notes to **1 screen max**: `Pattern Trigger`, `Invariant`, `Tradeoff Table`, `My Traps`, and clean `Optimal Python`.

### Review reconciliation and durable logging

* At session start and before each review selection, check the current GitHub tracker and the recent learning conversations, including other chats. Reconcile confirmed missing outcomes by LeetCode ID and actual session date (user's local timezone). Prefer evidence over assumptions; never invent acceptance, hints, completion, or dates.
* Use `python3 scripts/prep.py log <id> practice --date YYYY-MM-DD --evidence "..."` for coached, partial-but-meaningful, or user-confirmed practice without verified submission grading. This records dated evidence, does not modify first-try statistics, does not promote status or increase intervals, and prevents another automatic review that day. Mark newly learned problems `Learned` until the existing grading requirements are met.
* For a genuinely graded review, keep the existing submission and triage rules. Do not let an ungraded practice event overwrite a later graded session or count it twice. When evidence is unclear, flag it rather than assign a grade.
* Immediately persist the outcome and regenerated dashboard in GitHub before moving to another problem. When GitHub is unavailable, explicitly report the pending sync; on reconnection, reconcile before selecting new reviews. Read back the committed tracker to verify the update.
* Exclude problems already practiced or reviewed on the same local calendar day from automatic review and flash queues, unless the learner explicitly requests an intentional repeat. Maintain blind interleaving and do not disclose topic labels. Do not treat a stale tracker as proof that today's practice did not occur.
