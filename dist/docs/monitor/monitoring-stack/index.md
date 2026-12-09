# The monitoring stack

What runs in each infrastructure's monitoring stack, where it runs, how long it keeps data, and how to change retention.

[Read on the web](https://getinframan.online/docs/monitor/monitoring-stack/)

The monitoring stack is one of the three platform apps every infrastructure has. It's installed with the infrastructure, can't be uninstalled, and is deleted with it.

[![The Monitoring app: Prometheus, Loki and Tempo in the cluster, metrics retention, and each component's state](https://getinframan.online/assets/docs/monitoring-app.webp)](https://getinframan.online/assets/docs/monitoring-app.webp)The Monitoring app: Prometheus, Loki and Tempo in the cluster, metrics retention, and each component's state

## Components

Component| Role| Replicas
---|---|---
Prometheus, with the Prometheus operator| Stores metrics, scraped every 30 seconds, and evaluates alert rules. Each replica has a Thanos sidecar.| 2
Thanos Querier| Reads both Prometheus replicas as one, for every chart and query| 2
AlertManager| Receives the alerts Prometheus and Loki fire, and sends them to Inframan| 3, as a cluster
node-exporter| Node metrics| One per node
kube-state-metrics| The state of Kubernetes objects, such as replica counts| 1
Loki| Stores logs and Kubernetes events| 1
Tempo| Stores traces| 1
Alloy| Collects container logs and Kubernetes events, and receives OpenTelemetry traces| One per node

## Availability

Every infrastructure, production and non-production, runs the stack the same way. There's nothing to turn on.

  * **Prometheus** runs two replicas, and both scrape everything. The Thanos Querier merges what they hold and drops the duplicates, so the console's charts, an assistant's queries, Grafana and billing keep reading metrics while one replica restarts or its node goes. Both replicas evaluate the alert rules, and an alert they both fire reaches you once.
  * **AlertManager** runs three replicas that share what they've sent, so an alert is still sent while one is down.
  * The replicas of Prometheus, the querier and AlertManager are each spread over different nodes, and on production over different zones too, each with a disruption budget, so a node that's drained or reclaimed takes at most one of them.
  * **Loki, Tempo and kube-state-metrics** run one replica each. Logs and traces can't be read while Loki or Tempo restarts. On non-production Google Cloud they run on on-demand nodes, which a Spot reclaim never takes. See [Where it runs](https://getinframan.online/docs/monitor/monitoring-stack/#where-it-runs).
  * Inframan doesn't move a node that holds Prometheus, Loki, Tempo or AlertManager just to save money. See [How Inframan places the platform](https://getinframan.online/docs/provision/node-pools/#how-inframan-places-the-platform).



The ingress gateway in front of your services is highly available too. See [The landing zone](https://getinframan.online/docs/provision/landing-zone/#high-availability).

## Where it runs

  * **Google Cloud, non-production:** on the system pool, with the platform's other components. Inframan chooses the system pool's machines as Karpenter would: see [How Inframan places the platform](https://getinframan.online/docs/provision/node-pools/#how-inframan-places-the-platform). Loki, Tempo and kube-state-metrics run on its on-demand nodes, so a Spot reclaim never takes them, and so do at least one replica of Prometheus, one of AlertManager, and one each of the ingress gateway and `istiod`, their others on Spot. There's no monitoring pool.
  * **Google Cloud, production:** on its own `monitoring-pool` of on-demand `n2d-standard-2` nodes, tainted so your services don't land there.
  * **AWS:** on the system pool, with `gp3` volumes.



Google Cloud's and AWS's own monitoring services aren't used for your workloads. On GKE, only Google's system components report to Cloud Logging and Cloud Monitoring.

## Retention and storage

Store| Non-production| Production
---|---|---
Metrics| 3 days, 5 GiB| 15 days, 10 GiB
Logs| 72 hours, 5 GiB| 360 hours, 10 GiB
Traces| 24 hours, 5 GiB| 72 hours, 10 GiB

## Change retention

  1. Open the infrastructure's **Apps** tab and select **Monitoring** under **Platform components**.

[![The infrastructure's Apps tab with the Monitoring card under Platform components boxed](https://getinframan.online/assets/docs/steps/monitor-monitoring-stack-1.webp)](https://getinframan.online/assets/docs/steps/monitor-monitoring-stack-1.webp)The infrastructure's Apps tab with the Monitoring card under Platform components boxed
  2. Select the **Configuration** tab.

[![The Monitoring app's page with its Configuration tab boxed](https://getinframan.online/assets/docs/steps/monitor-monitoring-stack-2.webp)](https://getinframan.online/assets/docs/steps/monitor-monitoring-stack-2.webp)The Monitoring app's page with its Configuration tab boxed
  3. Under **Retention** , set **Logs** , **Traces** and **Metrics** in days, then click **Apply retention**.

[![The Retention card with Logs at 7, Traces at 3 and Metrics at 7 days and Apply retention, boxed](https://getinframan.online/assets/docs/steps/monitor-monitoring-stack-3.webp)](https://getinframan.online/assets/docs/steps/monitor-monitoring-stack-3.webp)The Retention card with Logs at 7, Traces at 3 and Metrics at 7 days and Apply retention, boxed



Each is from 1 to 90 days, and no longer than its disk holds at the rate it fills today: Inframan reads each store's disk, each Prometheus replica's, and refuses a retention that wouldn't fit, saying why. Where a disk can't be read, a retention can be lowered but not raised. Prometheus also keeps to 85% of its disk, so if traffic grows later, metrics are kept for less time rather than filling the disk.

Only the stores you changed are redeployed. A shorter retention deletes older data at the store's next compaction.

The **Overview** tab of the Monitoring app shows where metrics, logs and traces are stored.

## Footprint

The stack is sized small for non-production. Inframan raises a component's memory or CPU when it runs short, and lowers what it reserves toward what it uses. See [Self-healing](https://getinframan.online/docs/monitor/self-healing/), [Right-sizing](https://getinframan.online/docs/optimize/right-sizing/#the-platforms-own-components) and [A lean infrastructure](https://getinframan.online/docs/optimize/lean-infrastructure/).
