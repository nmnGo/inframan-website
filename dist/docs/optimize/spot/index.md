# Spot nodes

Where Inframan uses Spot capacity, how to choose it for your own pools, and what happens when a node is reclaimed.

[Read on the web](https://getinframan.online/docs/optimize/spot/)

Spot capacity is spare cloud capacity sold at a steep discount. The trade-off: your cloud provider can reclaim a Spot node at short notice. Inframan uses Spot wherever a short interruption is acceptable, and lets you choose for your own pools.

## Where Inframan uses Spot

Nodes| Non-production| Production
---|---|---
The platform's: the system pool, and on production Google Cloud the monitoring pool| Spot, but for Loki, Tempo, kube-state-metrics and at least one replica each of the ingress gateway, `istiod`, Prometheus and AlertManager, on Google Cloud| On-demand
Builds in the cluster| Spot| On-demand
Builder machines (Google Cloud)| Spot by default| Spot by default
PostgreSQL and Redis, on the system pool| Spot| Non-production only
Your application pools| Your choice| Your choice

Builder machines on Google Cloud are Spot unless you choose otherwise with **Server pricing** in CI/CD's **Configuration**. Where a zone has no Spot capacity, or the region no Spot quota, Inframan makes an on-demand machine instead. A build on a machine Google takes back starts again on another one, once.

## Choose Spot for an application pool

  * **Google Cloud:** **Spot** or **On-demand** on each pool. It's Spot by default in the console. On a non-production infrastructure you can change it later under the infrastructure's **Settings** → **Node pools** : Inframan replaces the pool's nodes, new ones first. See [Change pools after creation](https://getinframan.online/docs/provision/node-pools/#change-pools-after-creation).
  * **AWS:** **Spot** or **On-demand** on each pool. It's Spot by default, and you can change it any time under the infrastructure's **Settings** → **Node pools**.

**Note**

An AI assistant that creates an infrastructure turns Spot **off** unless it's asked for it.

## When a node is reclaimed

  * Kubernetes reschedules the node's pods onto other nodes, and the pool replaces the node.
  * On AWS, Inframan listens for interruption notices and drains the node before it's reclaimed, so pods move first.
  * On non-production Google Cloud, Inframan acts on Google's 30-second notice: where the node's pods fit on the pool's other nodes, it drains the node onto them; otherwise it asks for the replacement node at once, so the pods wait as little as they can.
  * Services with more than one replica keep serving while one is moved. So does the platform's edge, and its monitoring: the ingress gateway, `istiod`, Prometheus and AlertManager run two replicas or more on every infrastructure, and on non-production Google Cloud at least one of each is on an on-demand node. See [High availability](https://getinframan.online/docs/provision/landing-zone/#high-availability).



## When to use on-demand

  * Services that can't tolerate a restart at an arbitrary moment, such as long-running jobs without checkpoints.
  * Services that run a single replica and must stay up.



For most web services that run two or more replicas, Spot is the right default.
