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
