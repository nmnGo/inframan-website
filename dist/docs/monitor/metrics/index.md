# Metrics

Service, application, cluster and add-on metrics in the console, and the metric names an AI assistant can ask for.

[Read on the web](https://getinframan.online/docs/monitor/metrics/)

Inframan collects metrics for every service from Kubernetes, the ingress and Knative, with no exporters or agents for you to install.

## Application metrics

Open the infrastructure's **Observability** tab and select **Metrics**. Narrow the view with **All applications** , **All services** and the version picker, and choose a time range from **Last 5 minutes** to **Last 7 days**.

Panel| What it shows
---|---
**Request Volume**|  Requests per second reaching the service through its domain
**Request Latency**|  Response time at the 50th, 95th and 99th percentiles
**Error Rate**|  The share of requests answered with a 5xx. A window with no requests has no value, not zero.
**Status Codes**|  Requests per second by status class: 1xx to 5xx, and requests that got no response
**Actual Concurrency**|  Requests in flight, across the service's replicas. Services on Knative only.
**Cold Start Latency**|  How long a request waited for a replica to start from zero. Services on Knative only.
**CPU Usage** , **Memory Usage**|  Resource use across the service's replicas
**Network Received** , **Network Transmitted**|  Bytes in and out
**Pod Count**|  Running replicas over time, which shows autoscaling at work
**Container Restarts**|  Restarts, a sign of crashes or of a service running out of memory

The same charts are on each deployment's **Metrics** tab and each service's **Monitoring** tab.

[![A service's Monitoring tab: request volume and latency \(p50, p95, p99\), each chart with Alert on this](https://getinframan.online/assets/docs/service-metrics.webp)](https://getinframan.online/assets/docs/service-metrics.webp)A service's Monitoring tab: request volume and latency (p50, p95, p99), each chart with Alert on this **Note**

Without zero trust, request metrics are measured at the ingress gateway, so they cover traffic that arrives through your domains and automatic addresses, and calls between your services inside the cluster aren't counted. A Knative service is reached through Knative's activator there, so its request metrics stay empty. With zero trust they're measured at each service's sidecar, which counts calls between services too.

## Cluster capacity

Select **Cluster** on the infrastructure's **Observability** tab for the cluster as a whole: **CPU** and **Memory** , each shown as requested, used and allocatable, **Node disk** , used against capacity, and the number of ready **Nodes**. Comparing what's requested with what's used is the quickest way to spot over-sized services. See [Right-sizing](https://getinframan.online/docs/optimize/right-sizing/).

## Add-on metrics

Each PostgreSQL and Redis instance has a **Monitoring** tab, grouped into capacity, persistence, throughput, connections and resources, and health checks on its **Overview** tab. See [PostgreSQL](https://getinframan.online/docs/provision/add-ons/postgresql/#monitoring) and [Redis](https://getinframan.online/docs/provision/add-ons/redis/#monitoring).

## Metrics an AI assistant can ask for

A connected assistant asks for metrics by name and Inframan builds the query. For a service or application, over up to 7 days:

Name| Meaning
---|---
`request_volume`| Requests per second
`request_latency_p50`, `request_latency_p95`, `request_latency_p99`| Response time percentiles
`error_rate`| The share of requests answered 5xx
`status_codes`| Requests per second, one series per status class
`concurrency`| Requests in flight (Knative)
`cold_start_p50`, `cold_start_p95`, `cold_start_p99`| Cold-start time percentiles (Knative)
`cpu`, `memory`| Resource use
`network_rx`, `network_tx`| Bytes received and sent
`pod_count`| Running replicas
`restarts`| Container restarts
`disk_read`, `disk_write`| Disk throughput

It can group results by service or by application, and filter by version. For add-ons it can read 16 PostgreSQL and 22 Redis metrics by name.

## What's collected and kept

Each infrastructure's Prometheus keeps the metrics the console, self-healing, right-sizing and billing read, and the ones you reach for when you debug the cluster. Everything else the platform's exporters publish is dropped as it's scraped. This keeps a non-production Prometheus small: on one cluster it went from about 56,600 series to about 15,000.

Area| What's kept
---|---
Containers (cAdvisor)| CPU use and throttling, memory working set and RSS, limits, out-of-memory events, start time, disk and network bytes, dropped packets, and CPU, memory and I/O pressure
The kubelet| Volume usage, evictions, running pods and containers, runtime errors, and probe results
Kubernetes objects (kube-state-metrics)| Pods and their containers' state, requests, limits and owners; nodes; Deployments, StatefulSets and DaemonSets' replicas; HPAs; Jobs and CronJobs; volume claims
Nodes (node-exporter)| CPU, load, memory, pressure, out-of-memory kills, boot time, filesystem space and inodes, disk I/O, and network errors and drops
The edge| Requests and their latency at the ingress gateway or each service's sidecar, `istiod`'s configuration pushes and rejects, and cert-manager's certificates' expiry and readiness
Scaling| KEDA's own metrics, and Knative's
Databases| The PostgreSQL and Redis exporters, whole. Of PostgreSQL's settings, only `max_connections`, `shared_buffers`, `work_mem` and `max_wal_size` are kept.
The monitoring stack| AlertManager's notifications, the Prometheus operator's errors, what Loki and Tempo receive and discard, what Alloy sends and drops, and whether each target is up

Your services' own metrics are never filtered: everything a service's [`metrics:`](https://getinframan.online/docs/deploy/inframan-yaml/#metrics) exposes is kept, and so is everything a chart deployment's monitors scrape.

A connected AI assistant's `query_metrics` is told exactly which metric names each scrape job keeps, so it asks for ones that exist. If something you need isn't kept, contact the Inframan team.

## Your own metrics

The charts above are built from what the platform measures itself. A web or worker service that exposes Prometheus metrics of its own is scraped once it sets [`metrics:`](https://getinframan.online/docs/deploy/inframan-yaml/#metrics) in `inframan.yaml`, on port 9464 at `/metrics` unless it says otherwise, and its samples carry `inframan_service` and `inframan_version`. Read them with an assistant's `query_metrics`, or alert on them with a [custom alert](https://getinframan.online/docs/monitor/custom-alerts/#queries).

## Alert on a metric

Any metric above can be a service's own alert, with a threshold, in `inframan.yaml`. See [Custom alerts](https://getinframan.online/docs/monitor/custom-alerts/).
