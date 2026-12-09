# Monitor

Metrics, logs, traces and alerts for every application, collected and stored inside your own cluster, with nothing to set up.

[Read on the web](https://getinframan.online/docs/monitor/overview/)

Every infrastructure comes with its own observability stack, running inside its cluster: **Prometheus** for metrics, **Loki** for logs, **Tempo** for traces, **AlertManager** for alerts, and **Alloy** to collect from every node. It's installed with the infrastructure, so there's nothing to sign up for and nothing to configure before your first deploy.

Your telemetry never leaves your cloud account, and there's no per-gigabyte bill from a monitoring vendor. You pay only for the small nodes and disks the stack runs on.

**[Metrics](https://getinframan.online/docs/monitor/metrics/)**

CPU, memory, network, restarts and replicas for every service, plus request volume and latency.

**[Logs](https://getinframan.online/docs/monitor/logs/)**

Everything your containers write to stdout and stderr, collected automatically and searchable by service and version.

**[Traces](https://getinframan.online/docs/monitor/traces/)**

Send OpenTelemetry traces to the in-cluster endpoint and follow a request across services in a waterfall view.

**[Alerts](https://getinframan.online/docs/monitor/alerts/)**

Your services' own alerts, and the releases that failed.

## What's automatic

Signal| What you get without changing your code| What you add
---|---|---
Logs| Every line each container writes, from every pod| Write JSON with a `trace_id` to link log lines to traces
Metrics| Resource use, restarts and replica counts per service; request volume, latency, error rate and status codes| Set `metrics:` to have your service's own metrics scraped. See [Metrics](https://getinframan.online/docs/monitor/metrics/#your-own-metrics).
Traces| A trace store and viewer, ready to receive| Set `traces: {}` and instrument your code with OpenTelemetry. See [Traces](https://getinframan.online/docs/monitor/traces/).
Alerts| Rules for the failures that matter in Kubernetes, firing into Inframan|

## Where to look

  * An infrastructure's **Observability** tab: metrics, logs, traces and alerts across its applications, and a **Cluster** view of its capacity.
  * A deployment's **Metrics** and **Logs** tabs, and a service's **Monitoring** and **Logs** tabs.
  * An add-on's **Monitoring** tab, for PostgreSQL and Redis.
  * The instance's **Overview** , for what needs attention now across every infrastructure, and the notification bell, for a release that failed.
  * The instance's **Investigations** tab: the root cause of a failed release, an alert or a failure, found by the platform's investigator when you ask. See [Investigations](https://getinframan.online/docs/monitor/investigations/).
  * Your inbox or chat: your services' alerts, sent by email, Slack, Google Chat, Microsoft Teams or a webhook to the alert group your `inframan.yaml` names, and a release's outcome, sent by its pipeline's notify steps. See [Notifications](https://getinframan.online/docs/monitor/notifications/).
  * A connected AI assistant, which can fetch metrics, logs and traces by name, without writing PromQL or LogQL. See [Connect an AI assistant](https://getinframan.online/docs/get-started/ai-assistants/).

[![Observability for an infrastructure: request volume, latency, error rate and status codes per application over the last hour](https://getinframan.online/assets/docs/observability.webp)](https://getinframan.online/assets/docs/observability.webp)Observability for an infrastructure: request volume, latency, error rate and status codes per application over the last hour [![The Live view: node pools as frames, each node with its CPU, memory and pods, every pod a tile coloured by application, and what is worth a look](https://getinframan.online/assets/docs/live-view.webp)](https://getinframan.online/assets/docs/live-view.webp)The Live view: node pools as frames, each node with its CPU, memory and pods, every pod a tile coloured by application, and what is worth a look

## How long data is kept

On a non-production infrastructure:

Data| Kept for| Disk
---|---|---
Metrics| 3 days| 5 GiB
Logs| 72 hours| 5 GiB
Traces| 24 hours| 5 GiB

You can set how long each is kept, in days, from 1 to 90, as far as its disk holds. See [The monitoring stack](https://getinframan.online/docs/monitor/monitoring-stack/#change-retention).

## The platform watches itself

Inframan keeps its own components healthy. A watcher in Inframan's workers reads each cluster through its API and sees a failure as it happens: when the ingress, Knative or the monitoring stack runs out of memory or is starved of CPU, Inframan raises its limits, in place where it can, and escalates the failure only when that doesn't work. Your own services keep the resources you set. See [Self-healing](https://getinframan.online/docs/monitor/self-healing/).

## Private by design

Prometheus, Loki and Tempo have no public address. The console and AI assistants read them through Inframan, which checks your permissions on every request. Where Inframan has no private network path to the cluster, it reads through the infrastructure's own load balancer over mutual TLS, with a certificate authority that lives in your cloud account. See [Network security](https://getinframan.online/docs/secure/network/#how-inframan-reads-your-monitoring-data).
