# A lean infrastructure

What a new infrastructure runs before you deploy anything, and why it's kept that small.

[Read on the web](https://getinframan.online/docs/optimize/lean-infrastructure/)

A new infrastructure installs only what every application needs: ingress with TLS, builds and monitoring. Everything else, from Knative to databases, is an [add-on](https://getinframan.online/docs/provision/add-ons/overview/) you install when you need it, so an infrastructure that doesn't use a feature doesn't pay for it.

## What a new non-production infrastructure runs

On Google Cloud:

Pool| Nodes| Runs
---|---|---
System| One `e2-medium` Spot node, growing to 5 if needed| Istio ingress and `istiod`, cert-manager, the monitoring stack, and Kubernetes system components
Build| One warm node by default, Spot| Your builds. See [Builds](https://getinframan.online/docs/optimize/builds/) to scale it to zero.
Your application pools| None until a service needs one| Your services

The system pool starts as `system-pool`, which runs up to 110 pods per node. From there Inframan chooses the system pool's machines the way Karpenter does: it adds GKE node pools of other Spot e2 or n2d machines to it, moves the platform's components to whichever costs least wherever that saves enough to be worth a restart, and removes `system-pool` once nothing needs it. See [How Inframan places the platform](https://getinframan.online/docs/provision/node-pools/#how-inframan-places-the-platform).

On AWS, the system pool also holds the monitoring stack, and Karpenter launches only the nodes your pods need.

## The monitoring stack is small

What the monitoring stack requests on a new non-production infrastructure:

Component| CPU| Memory
---|---|---
Prometheus| 35m| 576Mi
Prometheus operator| 10m| 32Mi
AlertManager| 10m| 24Mi
Loki| 15m| 256Mi
Tempo| 10m| 48Mi
kube-state-metrics| 10m| 40Mi
**Total**| **about 90m**| **about 980Mi**
Alloy, on each node| 15m| 144Mi
node-exporter, on each node| 10m| 24Mi

Small sidecars come on top: a config reloader beside Prometheus and AlertManager (10m and 16Mi each), and a rules sidecar beside Loki (10m and 88Mi).

These are a starting point taken from what the stack uses. From there Inframan sizes each component itself: [self-healing](https://getinframan.online/docs/monitor/self-healing/) raises one that runs short, and the optimizer lowers what one reserves toward what it uses. See [Right-sizing](https://getinframan.online/docs/optimize/right-sizing/#the-platforms-own-components).

## Other savings built in

  * **One zone.** Non-production clusters on Google Cloud run in a single zone.
  * **No cloud monitoring bill.** Google Cloud's managed collection is switched off for your workloads, and nothing is sent to CloudWatch. Telemetry stays in the cluster.
  * **Nodes can be removed.** Inframan adds disruption budgets for `kube-system` components on Google Cloud, so the autoscaler can drain and remove nodes you no longer need.
  * **No idle revisions.** A revision's workloads are removed as soon as it has no traffic.
  * **No orphaned disks.** Destroying an infrastructure deletes every volume's disk. Deleting a GKE cluster on its own leaves them behind. See [Destroy an infrastructure](https://getinframan.online/docs/provision/destroy-infrastructure/).



## Zero trust has a cost

[Zero-trust security](https://getinframan.online/docs/secure/network/#zero-trust-security) adds an Istio sidecar to every application pod, about 100m of CPU each, and roughly one more system node. Choose it when you need it, at creation.
