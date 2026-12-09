# What every infrastructure includes

The cluster, network, node pools and platform apps Inframan installs on every infrastructure, on Google Cloud and AWS.

[Read on the web](https://getinframan.online/docs/provision/landing-zone/)

Every infrastructure is a working platform from the moment it's ready, not an empty cluster. This page lists what's installed and where it runs, so you know what you're paying for in your cloud account.

## Platform apps

Three apps are installed on every infrastructure. They're part of what an infrastructure is, so they can't be uninstalled. You'll find them on the infrastructure's **Apps** tab under **Platform components**.

[![The Apps tab: the platform components every infrastructure has \(CI/CD, Gateway, Monitoring\) and the open-source apps installed beside them](https://getinframan.online/assets/docs/infra-apps.webp)](https://getinframan.online/assets/docs/infra-apps.webp)The Apps tab: the platform components every infrastructure has (CI/CD, Gateway, Monitoring) and the open-source apps installed beside them

Gateway

Your applications' public entry point.

  * **Istio** 1.30.7: the ingress gateway, and `istiod`, which programs it.
  * **cert-manager** v1.21.3 with a Let's Encrypt issuer, which gives every [custom domain](https://getinframan.online/docs/deploy/domains/) a free certificate that renews itself.
  * **Google Cloud:** a reserved static external IP address for the ingress.
  * **AWS:** the AWS Load Balancer Controller and an internet-facing Network Load Balancer with one Elastic IP per zone.



Inframan watches the gateway's own components and raises their memory or CPU when they run short. See [Self-healing](https://getinframan.online/docs/monitor/self-healing/).

[![The Gateway app: the infrastructure's public IP, gateway capacity scaled on load, automatic HTTPS certificates, routing between versions, and every domain it serves](https://getinframan.online/assets/docs/gateway-app.webp)](https://getinframan.online/assets/docs/gateway-app.webp)The Gateway app: the infrastructure's public IP, gateway capacity scaled on load, automatic HTTPS certificates, routing between versions, and every domain it servesCI/CD

Builds and stores your images.

  * A container registry in your account: **Artifact Registry** on Google Cloud, **Amazon ECR** on AWS.
  * Where builds run: a build node pool in the cluster (the default), or, when your control plane runs in your own Google Cloud project, short-lived builder machines. See [Builds](https://getinframan.online/docs/deploy/builds/).
  * A **Trivy** server in the cluster, which matches every release's image against its vulnerability database. See [Vulnerability scanning](https://getinframan.online/docs/secure/vulnerabilities/).
  * Default [pipelines](https://getinframan.online/docs/deploy/pipelines/) for the infrastructure.

Monitoring

Metrics, logs and traces, collected and stored inside the cluster.

  * **Prometheus** with its operator, **AlertManager** , **node-exporter** and **kube-state-metrics** for metrics and alerts.
  * **Loki** for logs and **Tempo** for traces.
  * **Alloy** on every node, collecting container logs and receiving OpenTelemetry traces.



Your services' metrics, logs and traces aren't sent to your cloud provider's monitoring service, so they add nothing to its bill. On Google Cloud, GKE still sends its own system components' metrics to Cloud Monitoring, and on production their logs to Cloud Logging. See [Monitor](https://getinframan.online/docs/monitor/overview/).

## High availability

The gateway and the monitoring stack run more than one replica on every infrastructure, production and non-production alike, so a node that's drained, upgraded or reclaimed doesn't take your domains or your monitoring down with it. There's no setting for it.

Component| Replicas
---|---
The ingress gateway| 2 or more: up to 3 on non-production and 5 on production, as load needs
`istiod`| 2 or more: up to 3 on non-production and 5 on production
cert-manager's webhook| 2
The AWS Load Balancer Controller (AWS only)| 2
Prometheus, read through the Thanos Querier| 2 of each
AlertManager| 3

The replicas of the ingress gateway, `istiod`, cert-manager's webhook, Prometheus, the querier and AlertManager are spread over different nodes, and each has a disruption budget, so a drain never stops all of a component's replicas at once. Loki, Tempo and kube-state-metrics run one replica each. See [Availability](https://getinframan.online/docs/monitor/monitoring-stack/#availability).

## Node pools

Pool| Google Cloud| AWS
---|---|---
**System**| `system-pool`. On non-production, `e2-medium` Spot, 1 to 5 nodes, for everything of the platform's but builds, the monitoring stack, PostgreSQL and Redis included. Inframan then chooses the system pool's machines as Karpenter does: it adds GKE node pools of other Spot `e2` or `n2d` machines, moves workloads to whichever costs least, and can remove `system-pool` once nothing needs it. On production, `n2d-standard-2` on-demand, 2 to 5 nodes in each of the cluster's three zones, for the platform but monitoring and builds. See [How Inframan places the platform](https://getinframan.online/docs/provision/node-pools/#how-inframan-places-the-platform).| Nodes launched by Karpenter. The Karpenter controller runs on Fargate. The monitoring stack, PostgreSQL and Redis run here too.
**Monitoring**|  Production only: `monitoring-pool`, `n2d-standard-2` on-demand, 1 to 3 nodes in each zone, for the monitoring stack, Grafana, LikeC4 and DbGate.| None: the monitoring stack runs on the system pool
**Build**| `ci-pool`, added when builds run in the cluster: Spot on non-production, on-demand on production. Keeps one warm node by default, one in each zone on production, so builds start fast.| `ci-pool`, added when builds run in the cluster
**Application**|  The pools you define. On non-production, Inframan places each pool's services as Karpenter does; on production, each pool keeps its machine type. See [Node pools](https://getinframan.online/docs/provision/node-pools/).| The pools you define, each a Karpenter node pool

On AWS, EKS also gets CoreDNS, the EKS Pod Identity Agent, the EBS CSI driver and metrics-server.

## Network

**Google Cloud**

  * A VPC with one subnet and secondary ranges for pods and services.
  * On non-production, a zonal cluster in the region's `-a` zone. On production, a regional cluster with nodes in three zones.
  * Private nodes: nodes have no public IP addresses.
  * Cloud NAT with a **static egress IP** , so every outbound connection from your services comes from one address you can allow-list. Your services receive it as `INFRAMAN_EGRESS_IP`.
  * A firewall that admits only Google's health checks from outside the network, beside the rules GKE adds for its load balancers.



**AWS**

  * A VPC at `10.0.0.0/16` with private subnets for nodes.
  * On non-production, nodes in one zone, with one NAT gateway. On production, nodes in three zones, with a NAT gateway in each.
  * Nodes require IMDSv2 and use encrypted `gp3` disks.



How the Kubernetes API is protected is covered in [Network security](https://getinframan.online/docs/secure/network/).

## Housekeeping you won't see

On Google Cloud, a small internal app adds disruption budgets for a few `kube-system` components, so that the cluster autoscaler can remove nodes you no longer need. Another, the optimizer, watches what the platform's components and your services use, to size them. See [Right-sizing](https://getinframan.online/docs/optimize/right-sizing/).

## When an infrastructure is ready

An infrastructure turns **Ready** once CI/CD is installed. The gateway and monitoring can still be finishing at that point. A deploy that starts early waits for the gateway, for up to 40 minutes, before it goes live.
