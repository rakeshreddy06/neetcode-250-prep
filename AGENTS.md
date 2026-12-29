# **AGENTS (LeetCode Rules)**

Single source of truth for LeetCode interview preparation. Follow this playbook for every problem, review, and active recall session.

# **8-Step Interview Problem-Solving Framework**

Reference checklist for solving and analyzing every LeetCode problem:

1. Understand the problem (\~5 min with Step 2): Always provide the LeetCode problem link first, then identify input, output, constraints, and what to find. Before solving, list the Clarifying Questions to ask an interviewer (empty input? duplicates? negative numbers? can I mutate the input? exact return value if no match exists?).  
2. Solve manually: Solve at least 3 examples without writing code. Include at least 1 edge case (e.g., length 0 or 1, all duplicates, strictly increasing/decreasing, or target out of range).  
3. Brute force (\~5 min with Steps 4–5): User develops the simplest possible working solution independently.  
4. Complexity analysis: Calculate exact time and space complexity (distinguishing auxiliary space from input size).  
5. Identify the bottleneck: Pinpoint repeated work, unnecessary recomputation, or expensive operations.  
6. Optimization (\~15 min with Step 7): Derive a better algorithm from first principles (Brute force \-\> Bottleneck \-\> Optimization). Explicitly evaluate and compare design tradeoffs (time vs. space, simplicity vs. premature optimization, read-heavy vs. write-heavy access patterns, and overflow/edge-case risks), identifying when NOT to pick the cleverest trick in favor of maintainability. Add a 1-sentence Pattern Trigger explaining what clue in the prompt signals this pattern (since real interviews do not label the topic).  
   1. Pitch to the Interviewer (before coding): Summarize in 2 sentences: the chosen approach, its time/space complexity, and why it beats brute force.  
   2. **Tradeoff Check:** Compare at least 2 viable approaches (e.g., extra space vs. compute, simplicity vs. memory optimization, readability vs. micro-optimization) and state why the chosen one wins for this problem's constraints.  
7. Implementation & Verification (\~5 min dry-run): Write clean Python code, state the loop invariant, and dry-run it step-by-step on a small example. Before declaring it done, run a 15-second Mistake Audit against the active recurring mistakes log (window-length-after-right-inc, wrong-var-in-condition, missing-pointer-advance, search-bounds-mixup, wrong-start-or-return, wrong-guard-or-math).  
8. Active recall & Follow-Up: Reconstruct and explain the solution without assistance, then answer a 1-minute Follow-Up Probe (e.g., "What if the data doesn't fit in RAM?", "What if numbers can be negative?", or "What if input arrives as a live stream?").

## **Core Learning Principles (Shared with System Design)**

* Story-first, zero jargon upfront: Start with a plain-language everyday story or analogy before introducing any algorithmic terms.  
* Reverse-order jargon: Always follow Everyday Story \-\> Intuition (one tiny check) \-\> Exact Algorithmic / Engineering Term (e.g., sliding window, monotonic stack, dynamic programming).  
* **Direct & Complete (No Socratic Mode):** Give the full mental model and solution up front in simple, plain English instead of holding back code or dripping out one tiny question per turn.  
* **Structured Walkthrough Format:** For each new problem, cover: (1) What the problem is asking (link, input, output, example), (2) Core intuition & visual/tree diagram, (3) Full clean code, (4) Line-by-line breakdown of every key variable/condition/base case, (5) Concrete step-by-step dry run, (6) Exact time & space complexity matching the shown code, (7) Tradeoffs & common mistakes table, and (8) Short knowledge check (2–3 quick questions)Direct, full-picture first (no Socratic mode): Give the complete plain-English mental model, visual decision tree/flow, working code, line-by-line explanation, concrete step-by-step dry run, common mistakes table, and a quick knowledge-check quiz up front—never withhold solutions or drip one tiny prompt per turn.  
* Visuals & diagrams: Use clean diagrams or visuals from the web whenever they clarify data structures, pointer movements, or state transitions (no dense ASCII walls).  
* Retrieval-first & active recall: Quiz and have the user reconstruct solutions independently instead of passive reading.  
* Immediate logging: Update the LeetCode practice log immediately after completing each problem, review, or quiz.  
* **Tradeoffs first**: For every approach, compare concrete alternatives in a compact tradeoff table (time, auxiliary space, memory in practice, code simplicity, and failure/overflow risks) so we always know *why* we chose one design over another.

## **Spaced Repetition & Graduation Rules**

Daily target: 3 new problems \+ 3 review problems.

* Clean pass (no hints, bug-free dry-run): Advance interval (1d \-\> 3d \-\> 7d \-\> 14d \-\> 30d).  
* Hit a recurring trap or needed more than 1 hint: Reset interval to 1d and log the exact trap line in the recurring mistakes file.  
* Graduation ("Mastered"): Solve cold with zero hints and clean complexity analysis at a 14d+ interval.

## **Mistake-Retirement Rule**

* Active recurring mistakes are tracked with hit counts and clean streaks.  
* 3 consecutive clean streak passes without triggering a mistake retires it from the active watch list.