# Logs

Every container's output, collected automatically and searchable by application, service and version.

[Read on the web](https://getinframan.online/docs/monitor/logs/)

Inframan collects everything your containers write to **stdout** and **stderr** , from every pod on every node, and stores it in the infrastructure's own Loki. You don't add a logging library or an agent. Write to standard output and it's collected.

## Read logs

Open the infrastructure's **Observability** tab and select **Logs**. Each application and service also has its own **Logs** tab.

A deployment's **Logs** tab shows its own services. When several deployments share a namespace, each one's tab leaves the others' services out. Its pipeline steps' logs then show only on the release's page.

Control| What it does
---|---
Application, service and **All versions**|  Narrow to one service or one version
Time range| From the last 5 minutes to the last 7 days
**Search loaded lines**|  Filters the lines already loaded
Level| **All levels** , **Error** , **Warning** , **Info** or **Debug**. See the note below.
**Refresh**|  Loads the latest lines. The view also refreshes itself every 30 seconds.

**Note**

Each line's level is read from the line itself: a JSON `level` in words or as [Pino](https://getpino.io)'s numbers (20 debug, 30 info, 40 warning, 50 error), Python's and OpenTelemetry's fields, `level=` in logfmt, and a level in capitals or brackets in plain text. A line whose level can't be read has no badge and shows under **All levels** only.

[![Observability → Logs: the newest lines across every application with their level, filtered by level, application and service](https://getinframan.online/assets/docs/logs.webp)](https://getinframan.online/assets/docs/logs.webp)Observability → Logs: the newest lines across every application with their level, filtered by level, application and service

## Investigate a line

Any line, at any level, can be investigated. Point at a line, or move to it with the keyboard, and click **Start investigation** : the platform's [investigator](https://getinframan.online/docs/monitor/investigations/) reads the logs, metrics and releases around it and reports the root cause. Click a line, or its arrow, to open its details: the line whole, when to the nanosecond, its namespace and container, and the same button. On a phone the button is in the details.

[![A log line opened: its time, level, application, namespace and container, with Start investigation](https://getinframan.online/assets/docs/log-line.webp)](https://getinframan.online/assets/docs/log-line.webp)A log line opened: its time, level, application, namespace and container, with Start investigation

A line whose issue already has an investigation shows it on the line at all times, so no one starts a second: **Investigation queued** , **Investigation running · 3m** , **View findings** or **Investigation failed** with **Retry**. Lines that say the same thing with another number, request ID, time or pod are one issue. Live keeps following new lines while you do this.

## Jump from a log line to its trace

When a JSON log line has a `trace_id` or `traceId` field, the line has a button that opens that request's trace beside the logs. Most OpenTelemetry logging integrations add the field for you.


    {"level":50,"time":1767225600000,"msg":"payment failed","trace_id":"4bf92f3577b34da6a3ce929d0e0e4736"}


See [Traces](https://getinframan.online/docs/monitor/traces/).

## Kubernetes events

The cluster's events, such as a pod that couldn't be scheduled, an image that couldn't be pulled, a probe that failed, an eviction or a node that went not ready, are collected into Loki too. Kubernetes forgets an event after about an hour; Loki keeps it for as long as it keeps logs.

Events aren't mixed into a deployment's or a service's logs. A connected AI assistant reads them with `query_logs`, one stream per namespace:


    {namespace="shop", job="kubernetes-events"} | logfmt | kind="Pod", reason="BackOff"


Each line names the object and what happened, as `name=`, `kind=`, `reason=`, `type=`, `count=` and `msg=`. Events about objects outside any namespace, such as nodes, are under `{job="kubernetes-events"}` alone. One collector sends each event, and another takes over if it goes.

## What isn't kept

  * **`kube-system`'s info and debug lines.** These are the cloud's own components talking to themselves. Their warnings and errors are kept, and so is every line whose level can't be read. No other namespace's lines are dropped.
  * **Most of the mesh's access log** , the ingress gateway's and, with zero trust, each sidecar's. It records only requests answered with a 4xx or 5xx, requests that took longer than a second, and requests Envoy flagged, such as an upstream that refused, reset or timed out. Request charts don't come from it, so they still count every request.
  * **The monitoring stack's own chatter.** Loki logs at warning level, so its own queries aren't logged.



Everything your services write is kept.

## Tips for useful logs

  * Log one JSON object per line, with a numeric `level`.
  * Include the `trace_id` whenever you have one.
  * Don't log secrets. Anyone who can read the application's logs, including Viewers, can read them.



## How long logs are kept

72 hours on a non-production infrastructure, unless you change it. See [Change retention](https://getinframan.online/docs/monitor/monitoring-stack/#change-retention). Logs are stored on a disk in your cluster, not sent to Cloud Logging or CloudWatch.

## Logs for an AI assistant

A connected assistant can fetch an application's or a service's logs, filter them with a regular expression, and look back up to 7 days or read the minutes either side of a moment, returning up to 1,000 lines at a time.

## Build and release logs

Logs from building and releasing, such as your `Dockerfile` output and pre-deploy steps, are on the release's page rather than here. See [Releases and activity](https://getinframan.online/docs/monitor/releases-and-activity/). Their lines can be investigated the same way.
