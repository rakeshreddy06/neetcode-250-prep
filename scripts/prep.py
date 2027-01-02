#!/usr/bin/env python3
"""NeetCode sprint tracker & blind review scheduler.

Commands:
  python3 scripts/prep.py today              # Show 3 blind interleaved reviews for today
  python3 scripts/prep.py flash [N]          # Show N blind overdue problems for 5-min flash triage
  python3 scripts/prep.py mock               # Draw 2 blind problems from different topics
  python3 scripts/prep.py log <id> <result>  # result: pass | fail | easy-grad | triage-ok | triage-fail | practice
                                             #   optional: --bug <rule_id> --clean <rule_id,...> --date YYYY-MM-DD
  python3 scripts/prep.py retro              # Show sprint stats, first-try AC rate, and active bug focus
  python3 scripts/prep.py sync               # Regenerate README.md from all three progress files
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TRACKER_PATH = ROOT / "progress" / "tracker.json"
README_PATH = ROOT / "README.md"

INTERVALS = [1, 3, 7, 14, 30]
TOPIC_LABELS = {
    "01-sliding-window": "Sliding Window",
    "02-binary-search": "Binary Search",
    "03-stack": "Stack",
    "04-backtracking": "Backtracking",
    "05-trees": "Trees",
    "06-graphs": "Graphs",
    "07-heaps": "Heaps",
    "08-linked-lists": "Linked Lists",
    "09-dp": "Dynamic Programming",
    "10-intervals-greedy": "Intervals / Greedy",
    "11-two-pointers-hashing": "Two Pointers / Hashing",
}


def load_data() -> dict:
    return json.loads(TRACKER_PATH.read_text(encoding="utf-8"))


def save_data(data: dict) -> None:
    TRACKER_PATH.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def parse_date(s: str | None) -> dt.date:
    if not s:
        return dt.date.today()
    return dt.date.fromisoformat(s)


def lc_url(slug: str) -> str:
    return f"https://leetcode.com/problems/{slug}/"


def next_interval(curr: int, difficulty: str, fast_track_easy: bool = True) -> tuple[int, bool]:
    """Return (new_interval_days, graduated_to_mastered)."""
    if fast_track_easy and difficulty == "Easy" and curr >= 7:
        return 30, True
    for step in INTERVALS:
        if step > curr:
            return step, step >= 14
    return 30, True


def pick_interleaved(candidates: list[dict], count: int) -> list[dict]:
    """Pick up to `count` problems, maximizing distinct topics."""
    # Sort: Medium/Hard first, then most overdue / smallest interval
    ordered = sorted(
        candidates,
        key=lambda p: (
            0 if p["difficulty"] in ("Medium", "Hard") else 1,
            p["next_review"],
            p["interval"],
            p["id"],
        ),
    )
    picked: list[dict] = []
    used_topics: set[str] = set()

    # Pass 1: one per distinct topic
    for p in ordered:
        if len(picked) >= count:
            break
        if p["topic"] not in used_topics:
            picked.append(p)
            used_topics.add(p["topic"])

    # Pass 2: fill remaining slots if fewer distinct topics exist
    if len(picked) < count:
        picked_ids = {p["id"] for p in picked}
        for p in ordered:
            if len(picked) >= count:
                break
            if p["id"] not in picked_ids:
                picked.append(p)
                picked_ids.add(p["id"])

    return picked


def reviewed_on(p: dict, day: str) -> bool:
    return p.get("last_reviewed") == day or any(
        item["date"] == day for item in p.get("practice_history", [])
    )


def cmd_today(args: argparse.Namespace) -> None:
    data = load_data()
    today = parse_date(args.date)
    due = [
        p for p in data["problems"]
        if p["status"] != "Mastered" and not reviewed_on(p, today.isoformat()) and p["next_review"] <= today.isoformat()
    ]
    print(f"=== Blind Review Queue ({today.isoformat()}) ===")
    print(f"Due/overdue pool: {len(due)} problems\n")
    if not due:
        print("All caught up! Focus on 2-3 new problems today.")
        return

    count = data["meta"]["daily_review_target"]
    queue = pick_interleaved(due, count)
    for idx, p in enumerate(queue, 1):
        print(f"{idx}. LC #{p['id']} — {p['title']}")
        print(f"   Link: {lc_url(p['slug'])}  |  Next Review was: {p['next_review']}")
    print("\n(Topics & patterns intentionally hidden for blind recall.)")


def cmd_flash(args: argparse.Namespace) -> None:
    data = load_data()
    today = parse_date(args.date)
    overdue = [
        p for p in data["problems"]
        if p["status"] != "Mastered" and not reviewed_on(p, today.isoformat()) and p["next_review"] < today.isoformat()
    ]
    # Include due today if overdue pool is smaller than N
    if len(overdue) < args.n:
        due_today = [
            p for p in data["problems"]
            if p["status"] != "Mastered" and not reviewed_on(p, today.isoformat()) and p["next_review"] == today.isoformat()
        ]
        overdue.extend(due_today)

    print(f"=== 5-Min Blind Flash Triage ({today.isoformat()}) ===")
    print(f"Overdue pool: {len(overdue)} problems — showing {min(args.n, len(overdue))}\n")
    if not overdue:
        print("No overdue problems!")
        return

    batch = pick_interleaved(overdue, args.n)
    for idx, p in enumerate(batch, 1):
        print(f"{idx}. LC #{p['id']} — {p['title']}  ({p['difficulty']})")
        print(f"   {lc_url(p['slug'])}")
    print("\nFor each, answer in <60s: (a) Pattern trigger, (b) Core invariant, (c) #1 edge case, (d) Time/Space.")


def cmd_mock(args: argparse.Namespace) -> None:
    data = load_data()
    pool = [p for p in data["problems"] if p["difficulty"] in ("Medium", "Hard")]
    random.shuffle(pool)
    picked: list[dict] = []
    seen_topics: set[str] = set()
    for p in pool:
        if p["topic"] not in seen_topics:
            picked.append(p)
            seen_topics.add(p["topic"])
        if len(picked) == 2:
            break
    print("=== Weekly 45-Min Blind Mixed Mock ===")
    for idx, p in enumerate(picked, 1):
        print(f"{idx}. LC #{p['id']} — {p['title']}")
        print(f"   {lc_url(p['slug'])}")
    print("\nRules: Zero hints. Pitch approach -> 5-Point Pre-Submit Audit -> First-Try LeetCode Submit -> Follow-up probe.")


def cmd_log(args: argparse.Namespace) -> None:
    data = load_data()
    today = parse_date(args.date)
    prob = next((p for p in data["problems"] if p["id"] == args.id), None)
    if not prob:
        sys.exit(f"Problem LC #{args.id} not found in tracker.json")

    result = args.result
    if result == "practice":
        # A coached/user-confirmed session is not a graded submission.
        day = today.isoformat()
        history = prob.setdefault("practice_history", [])
        if not any(item["date"] == day for item in history):
            history.append({"date": day, "evidence": args.evidence or "Ungraded learning/review"})
            history.sort(key=lambda item: item["date"])
        if day >= prob["last_reviewed"]:
            prob["last_reviewed"] = day
            # Prevent same-day repetition; do not award an interval increase.
            prob["next_review"] = max(prob["next_review"], (today + dt.timedelta(days=1)).isoformat())
        save_data(data)
        render_readme(data, today)
        print(f"Logged LC #{prob['id']} ungraded practice on {day}; next_review={prob['next_review']}")
        return

    prob["last_reviewed"] = today.isoformat()

    if result == "pass":
        new_int, mastered = next_interval(prob["interval"], prob["difficulty"])
        prob["interval"] = new_int
        prob["next_review"] = (today + dt.timedelta(days=new_int)).isoformat()
        prob["status"] = "Mastered" if mastered else "Solved"
        prob["first_try_history"].append(True)
        data["meta"]["first_try_ac_streak"] += 1
        data["meta"]["first_try_ac_total"] += 1
        data["meta"]["first_try_attempts"] += 1
    elif result == "fail":
        prob["interval"] = 1
        prob["next_review"] = (today + dt.timedelta(days=1)).isoformat()
        prob["status"] = "Review"
        prob["first_try_history"].append(False)
        data["meta"]["first_try_ac_streak"] = 0
        data["meta"]["first_try_attempts"] += 1
    elif result == "easy-grad":
        prob["interval"] = 30
        prob["next_review"] = (today + dt.timedelta(days=30)).isoformat()
        prob["status"] = "Mastered"
    elif result == "triage-ok":
        # Push overdue problems cleanly forward without counting as full first-try code submit
        new_int = max(prob["interval"], 7 if prob["difficulty"] == "Easy" else 3)
        prob["interval"] = new_int
        prob["next_review"] = (today + dt.timedelta(days=new_int)).isoformat()
        if prob["status"] == "Learned":
            prob["status"] = "Solved"
    elif result == "triage-fail":
        prob["interval"] = 1
        prob["next_review"] = (today + dt.timedelta(days=1)).isoformat()
        prob["status"] = "Review"
    else:
        sys.exit(f"Unknown result: {result}")

    # Update bug rule streaks
    hit_bugs = {b.strip() for b in (args.bug or "").split(",") if b.strip()}
    clean_bugs = {b.strip() for b in (args.clean or "").split(",") if b.strip()}
    for rule in data["bug_rules"]:
        rid = rule["id"]
        if rid in hit_bugs:
            rule["hits"] += 1
            rule["clean_streak"] = 0
            rule["retired"] = False
            if prob["id"] not in rule["seen_in"]:
                rule["seen_in"].append(prob["id"])
        elif rid in clean_bugs and not rule["retired"]:
            rule["clean_streak"] += 1
            if rule["clean_streak"] >= 3:
                rule["retired"] = True

    save_data(data)
    render_readme(data, today)
    print(
        f"Logged LC #{prob['id']} ({result}) -> status={prob['status']}, "
        f"interval={prob['interval']}d, next_review={prob['next_review']}"
    )


def cmd_retro(args: argparse.Namespace) -> None:
    data = load_data()
    meta = data["meta"]
    probs = data["problems"]
    total = len(probs)
    goal = meta["sprint_goal"]
    pct = min(100, round(total * 100 / goal))
    bar = "█" * (pct // 5) + "░" * (20 - pct // 5)

    attempts = meta["first_try_attempts"]
    ac = meta["first_try_ac_total"]
    rate = f"{round(ac * 100 / attempts)}% ({ac}/{attempts})" if attempts else "N/A (starts next submit)"

    print("=== Sprint Retro ===")
    print(f"Progress: [{bar}] {total}/{goal} ({pct}%)")
    print(f"First-Try AC Streak: {meta['first_try_ac_streak']}  |  Rate: {rate}")

    active_bugs = sorted(
        [r for r in data["bug_rules"] if not r["retired"]],
        key=lambda r: (-r["hits"], r["clean_streak"]),
    )
    print("\nTop Active Bug Rules (need 3 clean streak to retire):")
    for r in active_bugs:
        print(f"  - [{r['id']}] {r['label']}: {r['hits']} hits | streak {r['clean_streak']}/3")


def render_learning_tracks(today: dt.date) -> str:
    """Summarize independent tracks without changing the LeetCode tracker."""
    lines = [
        "## 🧭 Learning Tracks",
        "",
        "| Track | Learning instructions | Notes | Progress |",
        "| --- | --- | --- | --- |",
        "| LeetCode | [Playbook](./AGENTS.md) | Problem notes below | [Tracker](./progress/tracker.json) |",
    ]
    for folder, label in (("system-design", "System design"), ("ai-learning", "AI")):
        path = ROOT / folder / "progress.json"
        links = (
            f"| {label} | [Playbook](./{folder}/AGENTS.md) | "
            f"[Concept journal](./{folder}/concept-journal.md) | "
        )
        try:
            topics = json.loads(path.read_text(encoding="utf-8"))["topics"]
            understood = sum(t["status"] in ("understood", "mastered") for t in topics)
            mastered = sum(t["status"] == "mastered" for t in topics)
            due = sum(bool(t.get("next_review")) and t["next_review"] <= today.isoformat() for t in topics)
            summary = f"{understood} understood ({mastered} mastered), {due} reviews due"
        except (OSError, ValueError, KeyError, TypeError):
            summary = "Tracker unavailable"
        lines.append(links + f"[{summary}](./{folder}/progress.json) |")
    lines.extend(["", "Progress is evidence-based; tracks have independent review schedules."])
    return "\n".join(lines)


def render_readme(data: dict, today: dt.date | None = None) -> None:
    today = today or dt.date.today()
    probs = data["problems"]
    meta = data["meta"]

    total = len(probs)
    goal = meta["sprint_goal"]
    easy = sum(1 for p in probs if p["difficulty"] == "Easy")
    med = sum(1 for p in probs if p["difficulty"] == "Medium")
    hard = sum(1 for p in probs if p["difficulty"] == "Hard")
    mastered = sum(1 for p in probs if p["status"] == "Mastered")
    med_hard_pct = round((med + hard) * 100 / total) if total else 0
    overdue = sum(1 for p in probs if p["status"] != "Mastered" and not reviewed_on(p, today.isoformat()) and p["next_review"] < today.isoformat())
    due_today = sum(1 for p in probs if p["status"] != "Mastered" and not reviewed_on(p, today.isoformat()) and p["next_review"] == today.isoformat())

    attempts = meta["first_try_attempts"]
    ac = meta["first_try_ac_total"]
    ac_rate = f"{round(ac * 100 / attempts)}% ({ac}/{attempts})" if attempts else "Tracking started"

    status_icon = {
        "Mastered": "🏆 Mastered",
        "Solved": "✅ Solved",
        "Learned": "🟨 Learned",
        "Review": "🔁 Review",
    }

    rows = []
    for idx, p in enumerate(probs, 1):
        link = f"./{p['note']}" if p["note"] else lc_url(p["slug"])
        rows.append(
            f"| {idx} | [LC #{p['id']} — {p['title']}]({link}) | {p['pattern']} | "
            f"{p['difficulty']} | {status_icon.get(p['status'], p['status'])} | "
            f"{p['interval']}d | {p['last_reviewed']} | {p['next_review']} |"
        )

    bug_rows = []
    for r in data["bug_rules"]:
        seen = ", ".join(f"#{x}" for x in r["seen_in"])
        state = "🏆 Retired" if r["retired"] else f"{r['clean_streak']}/3"
        bug_rows.append(
            f"| `{r['id']}` | {r['label']} | {r['hits']} | {state} | {r['check']} | {seen} |"
        )

    # Topic summary
    topic_counts: dict[str, int] = {}
    for p in probs:
        topic_counts[p["topic"]] = topic_counts.get(p["topic"], 0) + 1

    topic_lines = [
        f"* [01 — Sliding Window](./01-sliding-window/README.md) ({topic_counts.get('01-sliding-window', 0)} solved)",
        f"* [02 — Binary Search](./02-binary-search/README.md) ({topic_counts.get('02-binary-search', 0)} solved)",
        f"* [03 — Stack](./03-stack/README.md) ({topic_counts.get('03-stack', 0)} solved)",
        f"* [04 — Backtracking](./04-backtracking/README.md) ({topic_counts.get('04-backtracking', 0)} solved)",
    ]

    content = f"""# 🎯 Engineering Learning — Interview Prep Dashboard

> Auto-generated from the independent track progress files via `python3 scripts/prep.py sync`. Do not hand-edit tables here.

{render_learning_tracks(today)}

## 💻 LeetCode Sprint

**Sprint Mode:** 4–6 Week Full-Time Sprint · **{meta['daily_new_target']} New + {meta['daily_review_target']} Blind Interleaved Reviews / Day** + **1x/Week 45-Min Blind Mock ({meta['weekly_mock_day']})**  
**Roadmap:** `Backtracking (finish core) → Trees → Graphs → Heaps → Linked Lists → 1D/2D DP → Intervals/Greedy → Two Pointers/Hashing`  
**Progress:** **{total} / {goal}** sprint target (`{easy}` Easy · `{med}` Medium · `{hard}` Hard — **{med_hard_pct}% Med/Hard** · **{mastered}** Mastered)  
**Queue ({today.isoformat()}):** **{due_today}** due today · **{overdue}** overdue  
**First-Try AC Streak:** 🔥 **{meta['first_try_ac_streak']}** · **Rate:** {ac_rate}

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
{chr(10).join(rows)}

---

## 🧭 Pattern Guides

{chr(10).join(topic_lines)}

---

## 🎯 5-Point Pre-Submit Bug Bounty (3 Clean Streak Retires a Rule)

| ID | Rule | Hits | Streak | Check BEFORE Clicking Run/Submit | Seen In |
| --- | --- | :-: | :-: | --- | --- |
{chr(10).join(bug_rows)}
"""
    README_PATH.write_text(content, encoding="utf-8")


def cmd_sync(args: argparse.Namespace) -> None:
    data = load_data()
    render_readme(data, parse_date(args.date))
    print(f"Synced README.md with {len(data['problems'])} problems.")


def main() -> None:
    parser = argparse.ArgumentParser(description="NeetCode sprint tracker")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_today = sub.add_parser("today")
    p_today.add_argument("--date", help="YYYY-MM-DD override")
    p_today.set_defaults(func=cmd_today)

    p_flash = sub.add_parser("flash")
    p_flash.add_argument("n", nargs="?", type=int, default=5)
    p_flash.add_argument("--date", help="YYYY-MM-DD override")
    p_flash.set_defaults(func=cmd_flash)

    p_mock = sub.add_parser("mock")
    p_mock.set_defaults(func=cmd_mock)

    p_log = sub.add_parser("log")
    p_log.add_argument("id", type=int)
    p_log.add_argument("result", choices=["pass", "fail", "easy-grad", "triage-ok", "triage-fail", "practice"])
    p_log.add_argument("--bug", help="Comma-separated bug rule IDs hit")
    p_log.add_argument("--clean", help="Comma-separated bug rule IDs passed cleanly")
    p_log.add_argument("--date", help="YYYY-MM-DD override")
    p_log.add_argument("--evidence", help="Evidence note for ungraded practice")
    p_log.set_defaults(func=cmd_log)

    p_retro = sub.add_parser("retro")
    p_retro.set_defaults(func=cmd_retro)

    p_sync = sub.add_parser("sync")
    p_sync.add_argument("--date", help="YYYY-MM-DD override")
    p_sync.set_defaults(func=cmd_sync)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
