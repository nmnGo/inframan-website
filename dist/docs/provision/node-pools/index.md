# Node pools

The node pools an infrastructure has on each cloud, production and non-production, how a service chooses one, and how to change pools after an infrastructure is created.

[Read on the web](https://getinframan.online/docs/provision/node-pools/)

Nodes in an infrastructure are grouped into **node pools**. Inframan keeps the platform's own pools, and you define **application pools** for your services. Keeping them apart means a busy application can't starve the ingress or the monitoring stack, and the other way round.

## Pools on each infrastructure

Which pools the platform keeps depends on the cloud and on the infrastructure's tag, non-production or production. On every infrastructure, nodes are added and removed within each pool's bounds as its workloads need them: by GKE's autoscaler on Google Cloud, by Karpenter on AWS.

### Non-production Google Cloud

Pool| What runs there
---|---
System| Everything of the platform's: the ingress gateway, `istiod`, cert-manager, the image scanner, the monitoring stack, Grafana, LikeC4 and DbGate, and your PostgreSQL and Redis instances.
Build| Build jobs, when builds run in the cluster. Spot nodes.
Application| Your services. You create these.

The system pool starts as one GKE node pool, `system-pool`: `e2-medium` Spot nodes, 1 to 5 of them. From there Inframan chooses the system pool's machines the way Karpenter does: it adds GKE node pools of other Spot `e2` or `n2d` machines for it, moves each workload to whichever costs least, and removes `system-pool` once nothing needs it. These are all nodes of the system pool, not another kind of pool. See [How Inframan places the platform](https://getinframan.online/docs/provision/node-pools/#how-inframan-places-the-platform).

### Production Google Cloud

Pool| What runs there
---|---
System (`system-pool`)| The ingress gateway, `istiod`, cert-manager and the platform's other components. `n2d-standard-2` on-demand nodes, 2 to 5 in each of the cluster's three zones.
Monitoring (`monitoring-pool`)| The monitoring stack, and Grafana, LikeC4, DbGate and the image scanner beside it. `n2d-standard-2` on-demand nodes, 1 to 3 in each zone, tainted so nothing else lands there.
Build (`ci-pool`)| Build jobs, when builds run in the cluster. On-demand nodes.
Application| Your services. You create these.

On a production infrastructure every pool keeps the machine type it was created with: Inframan doesn't move workloads between pools.

### AWS

Every pool is a Karpenter NodePool: Karpenter launches the cheapest instance that fits what is waiting, from the sizes and families the pool allows.

Pool| What runs there
---|---
System| Everything of the platform's, the monitoring stack among it, and on a non-production infrastructure your PostgreSQL and Redis instances.
Build| Build jobs. Builds on AWS always run in the cluster.
Application| Your services. You create these.

A non-production infrastructure runs its nodes in one zone, a production one in three.

**Note**

PostgreSQL and Redis are for non-production infrastructures. See [Add-ons](https://getinframan.online/docs/provision/add-ons/overview/).

Each application pool is labelled and tainted `inframan.cloud/pool-type=<pool-name>:NoSchedule`, so only services that ask for the pool are scheduled on it.

## Choose a pool for a service

A service names its pool with `node_pool` in [`inframan.yaml`](https://getinframan.online/docs/deploy/inframan-yaml/):


    services:
      web:
        port: 8080
        node_pool: application-pool


Application pools on the infrastructure| What you need to do
---|---
One| Nothing. Inframan fills in `node_pool` at deploy time.
Several| Set `node_pool` on every service. Inframan refuses to create an application whose `inframan.yaml` leaves it out, and a deploy without it fails with `NODE_POOL_ERROR`.
None| Add a pool first. A service has nowhere to run, so its release fails.

A platform pool, such as `system-pool`, isn't accepted as a `node_pool`.

**Tip**

To see the pools on an infrastructure, open its **Settings** and select **Node pools**.

## Change pools after creation

**AWS**

  1. Open the infrastructure's **Settings** and select **Node pools**.
  2. Click **Change pools** , then add, edit or remove pools.
  3. Click **Apply changes**.



Karpenter replaces nodes to match the new pools, moving pods off old nodes as it goes. You can't remove a pool that a service still runs on: move the service to another pool with `node_pool` and deploy it first.

**Google Cloud**

On a non-production infrastructure:

  1. Open the infrastructure's **Settings** and select **Node pools**.
  2. Click **Change pools** , then add, edit or remove pools. Everything but a pool's name can change: its machine series, Spot or on-demand, its vCPU limit and its nodes' disk.
  3. Click **Apply changes**.


  * A new machine series, Spot setting or disk replaces the pool's nodes: nodes of the new shape come up first, then the old ones are drained onto them one at a time. A service with two replicas or more keeps serving; one with a single replica restarts once.
  * A lower limit removes no running node. Inframan only adds none past it.
  * You can't remove a pool that a service still runs on: move the service to another pool with `node_pool` and deploy it first.



On a production infrastructure, application pools keep the machine type and size they were created with.

Changing pools is only possible in the console. A connected AI assistant can't do it.

## Pods per node

Kubernetes limits how many pods each node can run.

  * **Google Cloud:** every pod takes an IP address from the infrastructure's pod range, and GKE reserves twice the per-node pod limit for each node. Inframan works out the largest limit your pod range can support for your pools at their maximum size, and rounds it down to one GKE allows: 110, 64, 32, 16 or 8 pods per node. The system pool runs 110. On non-production, the pools Inframan makes come in 16, 32, 64, 110 and 256 pods per node, and of two that cost the same it picks the one that takes fewer addresses.
  * **AWS:** every node runs up to 110 pods. The VPC CNI hands out addresses in prefixes, so the pod limit doesn't depend on the instance size.



## Node classes on non-production Google Cloud

GKE has no Karpenter, so Inframan does its job: on a non-production Google Cloud infrastructure, it chooses the machines your workloads run on, rather than leaving each pool at the one machine type it was made with. It makes the GKE node pools it needs as it needs them, places each workload on the one that costs least, and empties a node pool once its workloads fit somewhere cheaper. GKE's own autoscaler still adds and removes the nodes of each node pool.

### How Inframan places the platform

Everything of the platform's starts on `system-pool`. Inframan moves it onto Spot node pools of `e2` machines, or `n2d` where they cost less and your project's quota allows, wherever that lowers the bill, and once GKE's own pods have moved too, `system-pool` goes. All of these node pools make up the system pool, which holds at most 16 vCPU and 64 GiB. A move must save enough to be worth the restarts it causes, and what moved isn't moved again to save money for an hour. A new PostgreSQL or Redis instance is placed on these node pools before it first starts; only one they can't hold gets a node pool of its own.

On non-production, the system pool isn't Spot alone. Loki, Tempo and kube-state-metrics, and at least one replica each of the ingress gateway, `istiod`, Prometheus and AlertManager, run on on-demand nodes, so a Spot reclaim can't take the edge or the monitoring down: their other replicas stay on Spot. Inframan picks the cheapest on-demand machine that holds them, within the system pool's limits and your project's on-demand quota, and makes its node pool only when it's needed. Those nodes cost more than Spot nodes would, at on-demand list prices. Each node carries the label `inframan.cloud/capacity-type`, `spot` or `on-demand`. Where your project's quota has no room for them, those workloads stay on Spot nodes until it does, and the infrastructure's [Quotas](https://getinframan.online/docs/provision/quotas/) say which quota holds them back and how to ask for more.

Inframan never packs onto one node replicas that are meant to run apart, such as GKE's two `kube-dns` replicas, so one node going never takes all of them. And it doesn't drain or empty a node that holds Prometheus, Loki, Tempo or AlertManager just to save money: each move restarts the store, so it leaves them where they run, and a node it would otherwise have drained is listed on the infrastructure's **Incidents & actions** tab for someone to apply. It still moves them when it must, such as when they've outgrown their node. In the infrastructure's [maintenance window](https://getinframan.online/docs/optimize/maintenance-window/) it moves them to save money too, and once a window is set, every move made only to save money waits for it.

### How Inframan places your services

Each application pool is a class: a machine series, Spot or on-demand, a limit of vCPU in total, and each node's disk. Inframan places the pool's services on the cheapest machine of that series that fits them, of any size, within the limit. When the services outgrow the machines they're on, it moves them to larger ones, and when they would fit on cheaper ones, it moves them there. A move drains one node at a time, so a service with two replicas or more keeps serving.

[![Settings → Node pools: an application pool as a Karpenter class — Spot e2 machines up to 10 vCPU and 20 GiB, the pools Karpenter made, and where new services land](https://getinframan.online/assets/docs/node-pools.webp)](https://getinframan.online/assets/docs/node-pools.webp)Settings → Node pools: an application pool as a Karpenter class — Spot e2 machines up to 10 vCPU and 20 GiB, the pools Karpenter made, and where new services land

Every move, and what it saved, is listed on the infrastructure's **Incidents & actions** tab.

[![A Karpenter change: draining a node onto its pool's other nodes, which saves $38.85 a month and frees one node](https://getinframan.online/assets/docs/karpenter-finding.webp)](https://getinframan.online/assets/docs/karpenter-finding.webp)A Karpenter change: draining a node onto its pool's other nodes, which saves $38.85 a month and frees one node

## Spot and on-demand

Spot nodes cost a fraction of on-demand nodes, but your cloud provider can reclaim them at short notice. You choose per application pool, **Spot** or **On-demand** , on both clouds. The console turns Spot on by default for new pools. A node that's about to be reclaimed is drained first where Inframan can, so its pods move before it goes. See [Spot nodes](https://getinframan.online/docs/optimize/spot/).
