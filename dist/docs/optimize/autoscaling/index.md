# Autoscaling

How services add and remove replicas, and how node pools grow and shrink underneath them.

[Read on the web](https://getinframan.online/docs/optimize/autoscaling/)

Autoscaling happens at two levels. **Services** add and remove replicas with their load. **Node pools** add and remove nodes so there's room for those replicas, and no more.

## Services

Each web service chooses how it scales with `scaling.type` in [`inframan.yaml`](https://getinframan.online/docs/deploy/inframan-yaml/#scaling):

**Requests (concurrency)**

Scales on concurrent requests per replica. When replicas average more than `target` requests in flight, Knative adds one. Reacts within seconds, and on non-production infrastructures can scale to zero. Needs [Knative](https://getinframan.online/docs/provision/add-ons/knative/).


    scaling:
      type: concurrency
      min_replicas: 0
      max_replicas: 10
      target: 50


Best for: HTTP services whose cost is in handling requests.

**CPU and memory (hpa)**

A Horizontal Pod Autoscaler adds replicas when average CPU use is above `cpu` percent of the request, or memory above `memory` percent. Keeps at least one replica.


    scaling:
      type: hpa
      min_replicas: 2
      max_replicas: 8
      cpu: 70
      memory: 80


Best for: services whose load shows up as CPU, and any service on an infrastructure without Knative.

**Events (event)**

KEDA scales the service on any of its scalers: a queue's length, a consumer group's lag, a cron window, a Prometheus query. Each trigger is written as KEDA writes it, with its own threshold in its `metadata`. Needs [KEDA](https://getinframan.online/docs/provision/add-ons/overview/#whats-available) from the infrastructure's Apps tab.


    scaling:
      type: event
      min_replicas: 1
      max_replicas: 10
      triggers:
        - type: kafka
          metadata:
            bootstrapServers: kafka:9092
            consumerGroup: orders
            topic: orders
            lagThreshold: "50"
          auth:
            secrets:
              password: KAFKA_PASSWORD   # one of the service's own secrets


A `prometheus` trigger without a `serverAddress` reads the infrastructure's own Prometheus. Scalers that read a cloud provider's own services (`gcp-*`, `aws-*`, `azure-*`) aren't available yet. A worker can set `min_replicas: 0` here; a web service keeps at least one.

Best for: workers that consume a queue or a stream, and services whose load shows up somewhere other than CPU.

**Fixed (off)**

Runs exactly `min_replicas` replicas.


    scaling:
      type: "off"
      min_replicas: 2


Best for: workers, and services that must always run a set number of copies.

Without settings, a service runs between 1 and 5 replicas. `cpu` defaults to 70 and `target` to 100. A worker runs a fixed number of replicas, or scales with `event`.

**Tip**

Autoscaling on CPU percentage is relative to the CPU **request**. Set a realistic `cpu_request` under `resources`, or the autoscaler reacts too early or too late. See [Right-sizing](https://getinframan.online/docs/optimize/right-sizing/).

## Nodes

**Google Cloud**

GKE's autoscaler adds a node when pods can't be scheduled for lack of room, and removes one that has been underused for a while once its pods fit elsewhere.

  * On non-production infrastructures, Inframan also chooses the machines, as Karpenter does on AWS: it places the platform and your services on the cheapest pools of the right machine series that fit them, Spot or on-demand as each pool is, within each pool's vCPU limit, and empties a pool that's no longer worth its cost. See [How Inframan places your services](https://getinframan.online/docs/provision/node-pools/#how-inframan-places-your-services).
  * Application pools hold no node until a service needs one.
  * On non-production infrastructures the system pool starts as `system-pool`, with 1 to 5 nodes.
  * Inframan adds disruption budgets for a few `kube-system` components, so that the autoscaler is allowed to move them and remove nodes.



**AWS**

Karpenter launches nodes for pods waiting to run, choosing an instance from the sizes and families each pool allows, and removes nodes that are empty or underused.

  * Each pool is capped by its **vCPU limit** , the total vCPU it may run.
  * On non-production infrastructures, Karpenter consolidates empty and underused nodes after 1 minute.
  * Nodes are replaced after 30 days.
