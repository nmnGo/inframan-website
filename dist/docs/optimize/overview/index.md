# Optimize

Pay for what your applications use: lean infrastructures, Spot nodes, autoscaling down to zero, sleep schedules and builds that skip themselves.

[Read on the web](https://getinframan.online/docs/optimize/overview/)

Inframan runs in your cloud account, so you pay your cloud provider directly, with no markup on compute. The levers below decide how much of it you use. Several are on by default.

## On by default

Lever| What it saves
---|---
[A lean infrastructure](https://getinframan.online/docs/optimize/lean-infrastructure/)| A new infrastructure installs only what every application needs. Extras such as Knative are add-ons you choose.
[Spot nodes](https://getinframan.online/docs/optimize/spot/)| Non-production platform and build nodes run on Spot capacity, builder machines are Spot, and new application pools default to Spot.
Zonal clusters| Non-production clusters on Google Cloud run in one zone instead of three.
[Node autoscaling](https://getinframan.online/docs/optimize/autoscaling/#nodes)| Pools grow with demand and shrink when it drops, to zero for application pools that allow it.
[Node placement](https://getinframan.online/docs/provision/node-pools/#how-inframan-places-your-services)| On non-production Google Cloud, Inframan packs the platform and your services onto the cheapest machines that fit them.
[A platform that sizes itself](https://getinframan.online/docs/optimize/right-sizing/#the-platforms-own-components)| On Google Cloud, Inframan lowers what its own components reserve toward what they use.
[Builds that skip themselves](https://getinframan.online/docs/optimize/builds/)| A push rebuilds only the services that changed.
No monitoring bill| Metrics, logs and traces are stored in the cluster, not in a paid cloud monitoring service.
Idle revisions cost nothing| A revision's workloads are removed as soon as it has no traffic.
[Teardown without leftovers](https://getinframan.online/docs/provision/destroy-infrastructure/)| Destroying an infrastructure deletes its disks and volumes too.

[![A Karpenter change: draining a node onto its pool's other nodes, which saves $38.85 a month and frees one node](https://getinframan.online/assets/docs/karpenter-finding.webp)](https://getinframan.online/assets/docs/karpenter-finding.webp)A Karpenter change: draining a node onto its pool's other nodes, which saves $38.85 a month and frees one node

## Yours to turn on

**[Scale to zero](https://getinframan.online/docs/optimize/scale-to-zero/)**

Let web services on non-production infrastructures stop entirely when nobody is using them, and start on the next request.

**[Business hours](https://getinframan.online/docs/optimize/business-hours/)**

Put a non-production infrastructure to sleep at night and at weekends, or straight away when nobody needs it.

**[Right-size services](https://getinframan.online/docs/optimize/right-sizing/)**

Get a request recommendation for each service, and apply them with one pull request per application.

**[Tune builds](https://getinframan.online/docs/optimize/builds/)**

Choose build machine sizes, and whether a warm build machine waits between builds.

## Where your money goes

The cost of an infrastructure is mostly its nodes. The **Cluster** view of an infrastructure's **Observability** tab shows CPU and memory as requested, used and allocatable across the cluster. A large gap between requested and used means nodes you pay for but don't use. See [Right-sizing](https://getinframan.online/docs/optimize/right-sizing/).

[![Incidents & actions: requested against used memory and CPU, with a line for each thing the actor, Karpenter or the optimizer did, and a table of what was done and what waits for you](https://getinframan.online/assets/docs/incidents.webp)](https://getinframan.online/assets/docs/incidents.webp)Incidents & actions: requested against used memory and CPU, with a line for each thing the actor, Karpenter or the optimizer did, and a table of what was done and what waits for you

Your cloud provider's billing console is the source of truth for what you pay. Every resource Inframan creates is in your own account.
