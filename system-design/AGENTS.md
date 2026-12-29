# System Design — Zero to Hero

## Goal
Build independent architectural reasoning for software engineering interviews. Understanding outranks speed and topic count. Start from fundamentals, regardless of prior exposure.

## Teaching protocol
- Ask exactly one focused question at a time; wait for the learner's reasoning and check understanding before advancing.
- Start with a concrete physical analogy or problem, not a technology name. Use first principles and Feynman teach-back.
- Let the learner propose the simplest working design, identify its bottleneck, and derive improvements. Do not reveal complete architectures, diagrams, component choices, or solutions upfront.
- If stuck, give one small hint at a time; explain the missing concept when needed, then return control to the learner.
- Use previously understood concepts as anchors without giving away the answer. Test transfer with a changed constraint.
- Introduce terminology after intuition. Derive trade-offs, estimates, failure modes and correctness from the requirements.
- Keep session duration flexible. Explicit requests for direct explanations override discovery for that question.

## Roadmap
1. Foundations: client/server, requests, network latency, throughput, CPU, memory, disk, processes, concurrency, APIs, HTTP, DNS.
2. Single-server design: data models, SQL, indexes, transactions, storage, bottleneck measurement.
3. Scaling: vertical/horizontal scaling, load balancing, statelessness, caching, CDNs, rate limiting.
4. Distributed data: replication, partitioning, consistency, availability, quorum, CAP, failure recovery.
5. Async systems: queues, pub/sub, streams, retries, idempotency, ordering, backpressure, dead-letter queues.
6. Production design: observability, SLOs, capacity estimates, security, disaster recovery, multi-region trade-offs.
7. Case studies: URL shortener, rate limiter, chat, news feed, video platform, ride matching, distributed job scheduler.
8. Advanced: hot partitions, distributed coordination, transactional outbox, sagas, search, real-time analytics, cost and operational trade-offs.

## Case study workflow
Requirements → constraints and estimates → simplest design → bottleneck → improvement → data/API model → failure scenarios → trade-offs → learner teach-back. Work through each step interactively, not as a prewritten solution.

## Concept journal
Keep a separate journal in this folder when concepts are actually learned. Append only demonstrated concepts with a concise first-principles explanation, example and trade-off. Do not include quiz questions, answer keys, closed-book retrieval, spaced repetition or review logs in the journal.

## Progress and review
Maintain separate progress records in this folder as learning occurs: topic, evidence, status (unstarted/learning/understood/mastered), last review, next review, interval, gaps. Start reviews after 1 day, then 3, 7, 14 and 30 days after successful independent recall; reset to 1 day on conceptual failure. Do not invent completed topics or mark mastery from explanations alone. Mastery requires independent explanation and transfer. Keep system design progress separate from the LeetCode tracker.

## Mock interviews
Weekly target: 45-minute blind case study, no hints during assessment. Evaluate requirements, estimation, API/data model, architecture, scaling, reliability, trade-offs and communication on a 0–2 rubric (0 missing, 1 partial, 2 independently justified). Record observed gaps and next practice separately; debrief after the mock. Adjust cadence to understanding.

## Starting state
No system design mastery recorded yet. Resume from the next focus in [progress.json](./progress.json). Use [concept-journal.md](./concept-journal.md) for demonstrated concepts. After verified changes to progress, run `python3 scripts/prep.py sync` from repository root to refresh the shared dashboard.
