# System Design Concept Journal

Only concepts demonstrated in tutoring are included. These notes consolidate understanding, not mastery or completed mock interviews.

## Resource limits and scaling

- **Storage capacity:** A device can only hold a finite amount of data. YouTube's video collection exceeds what a phone can store, motivating remote storage. Storage capacity alone does not determine how quickly data can be served.
- **Processing capacity:** A server has finite resources for completing work, even with unlimited storage. Like one chef with unlimited ingredients, its ability to serve requests remains limited.
- **Throughput and backlog:** Throughput is work completed per unit time. Backlog is waiting work. If 150 requests arrive each second and 100 complete, the queue grows by 50 per second (500 in 10 seconds), assuming no drops and constant rates. The limiting resource is the bottleneck; sustained overload increases waiting time.
- **Horizontal scaling:** Adding servers can increase capacity when requests can be distributed and shared dependencies do not become bottlenecks. Two independent 100-request/s servers can ideally handle 200 requests/s.

## Traffic distribution

- **Round Robin:** Send requests to servers in turn, like alternating odd and even requests between two servers. It is simple but equal request counts need not mean equal utilization.
- **Weighted Round Robin:** Allocate requests according to relative capacity. With capacity weights 1:3, the shares are 25% and 75%. This assumes comparable request costs and capacity estimates that reflect reality. Static weights do not detect failures.

## Reliability

- **Health checks:** Periodic probes help detect unavailable backends. Excessively frequent checks consume CPU and bandwidth, so failure-detection speed trades off against monitoring overhead. A transient failed probe is not proof of a crash.
- **Single point of failure:** A sole load balancer can make an otherwise healthy backend fleet unreachable. Service availability depends on critical dependencies, not simply the count of healthy servers.
- **Redundancy:** A backup load balancer provides another possible path if the primary fails. Redundant hardware is insufficient by itself: traffic must be able to reach the backup. Routing/failover remains the next concept to investigate.

## Retries and distributed coordination

- **Idempotency keys:** A retry can repeat a successful operation whose response was lost. Reuse a client-generated payment ID for retries, and use a new ID for a new payment. Persist the result so a completed retry can return it without charging again. Retaining keys consumes storage; retention must cover the retry window.
- **Race conditions and locking:** Two servers can both observe an absent payment ID before either writes it. A shared lock can serialize conflicting work. A global lock limits throughput; at 10 ms per operation it permits only 100 operations/s, so 10,000 arrivals/s create a backlog of 9,900/s.
- **Fine-grained locking:** Independent payment IDs can progress concurrently, like separate hotel rooms. Only conflicting operations need serialization; shared account balances may require additional protection.
- **Distributed coordination:** Local RAM locks are invisible to other servers. A shared database can coordinate ownership using a unique payment ID and atomic insertion. Concurrent duplicate inserts cannot both commit; a contender may wait for the first transaction. Lock acquisition alone does not guarantee exactly-once external payment execution.
- **Lock TTL (lease):** A committed lock record can survive its owner's crash. An expiration timestamp and atomic conditional takeover allow recovery rather than indefinite blocking. Expiration alone is not a correctness guarantee; safe recovery requires additional safeguards. Lease-overlap reasoning remains to be explored.

## Asynchronous processing and payment reliability — 2027-01-02

- **Durable message queues and decoupling:** Separate order acceptance from processing, like a waiter leaving tickets for a chef. With 1,000 arrivals/s and 600 completions/s, 4,000 orders accumulate in 10 seconds. A queue that durably accepts messages can preserve pending work through a consumer restart; a volatile in-memory backlog cannot. Queues buffer temporary overload, but finite capacity requires managing sustained overload.
- **Consumer scaling:** Two independent 600 orders/s consumers provide ideal aggregate capacity of 1,200 orders/s. With 1,000 new arrivals/s and an initial backlog of 4,000, the learner derived 4,000 + 1,000n = 1,200n; the backlog drains in 20 seconds if rates remain constant and shared dependencies do not bottleneck.
- **Acknowledgment and redelivery:** A consumer acknowledges only after successful processing (or confirming the required effect already happened). An acknowledgment-based queue can then remove the message. Missing acknowledgments can lead to redelivery; this favors reliability over avoiding duplicate attempts.
- **Idempotent payments:** The same intended payment operation must reuse one key for every attempt; different intended payments need distinct keys. A saved PAID result can let a duplicate delivery be acknowledged without charging again. A crash between an external charge and local database update means local status alone is insufficient; the provider must enforce stable keys reliably.
- **Race conditions and atomic reservations:** Separate read-then-write operations allow concurrent consumers to both see a missing record and act. A unique primary key and atomic INSERT of PROCESSING allow only one committed reservation for a payment ID. A second consumer seeing PROCESSING should not charge. This prevents concurrent reservation, but a committed reservation can outlive its owner, and reservation alone does not guarantee exactly-once external effects.
