# Custom alerts

Alert on a service's own numbers and its own logs: its error rate, its latency, its memory, a query over the metrics it exposes, or a count of the lines it writes. Written in inframan.yaml, applied with each release, and sent to the alert group it names.

[Read on the web](https://getinframan.online/docs/monitor/custom-alerts/)

A service can have alerts of its own: a number it is measured by, or the lines it writes, and the threshold that makes it a problem. You write them under the service in `inframan.yaml`, and each release that serves applies them to the infrastructure's own Prometheus, or for a log alert its Loki. When one fires it shows in **Observability** → **Alerts** with **Start investigation** , which opens one investigation for the service however many of its pods or versions it fired on, and it's sent to the [alert group](https://getinframan.online/docs/monitor/notifications/) it names with `notify:`, or its application's.

There is nothing to install: every infrastructure has its [monitoring stack](https://getinframan.online/docs/monitor/monitoring-stack/).


    version: v1
    application: shop
    notify: shop-oncall               # the alert group of every alert below that names none
    services:
      api:
        port: 8080
        alerts:
          - name: high-error-rate
            metric: error_rate        # a metric of the catalogue below
            above: 5                  # in the metric's own unit: percent here
            for: 5m
            severity: critical
            notify: payments-oncall   # this alert's own group
          - name: slow
            metric: request_latency_p95
            above: 800                # milliseconds
          - name: panics
            logs: '|= "panic"'        # a LogQL filter over the service's own lines
            above: 0                  # fires on the first one
            window: 5m
            severity: critical
      worker:
        type: worker
        metrics: {}                   # scrape the worker's own /metrics on port 9464
        alerts:
          - name: queue-backlog
            query: sum(jobs_waiting)  # PromQL over the worker's own metrics
            above: 1000
            for: 10m
            severity: warning
            summary: Jobs are waiting longer than usual


[![A service's Alerts tab: the alerts its inframan.yaml declares — pod count, restarts, panics in its logs — each with its state and how it is evaluated](https://getinframan.online/assets/docs/custom-alerts.webp)](https://getinframan.online/assets/docs/custom-alerts.webp)A service's Alerts tab: the alerts its inframan.yaml declares — pod count, restarts, panics in its logs — each with its state and how it is evaluated

## Fields

Each entry of a service's `alerts:` is one alert.

**name · string**

The alert's name, and the `alertname` it fires as: lower-case letters, digits and hyphens, at most 40, starting and ending with a letter or digit. Two alerts of one service can't share a name; two services can.

**metric · string**

A metric of the [catalogue](https://getinframan.online/docs/monitor/custom-alerts/#metrics), read exactly as the service's chart reads it: the same query, the same window, and the same scope. Set one of `metric`, `query` and `logs`.

**query · string**

A [PromQL](https://prometheus.io/docs/prometheus/latest/querying/basics/) query that answers a number for each series, at most 2 KiB. See [Queries](https://getinframan.online/docs/monitor/custom-alerts/#queries).

**logs · string**

A LogQL filter over the service's own log lines, at most 2 KiB: the alert counts the lines that pass it. See [Log alerts](https://getinframan.online/docs/monitor/custom-alerts/#log-alerts).

**window · duration**

A log alert's: how far back its lines are counted, from 1 minute to 1 hour. Only a log alert takes it.

**above · number**

The alert fires while the value is above this, in the metric's own unit, or the query's; a log alert's is a count of lines. Set `above` or `below`, not both.

**below · number**

The alert fires while the value is below this.

**for · duration**

How long the condition must hold before the alert fires, written as Prometheus writes a duration: `1m`, `90s`, `1h30m`. From 1 minute to 24 hours; a log alert's from 0 to 24 hours. Until then the alert is **pending**.

**severity · string**

`critical`, `warning` or `info`, shown on the alert and its messages.

**notify · string**

The [alert group](https://getinframan.online/docs/monitor/notifications/#alert-groups) the alert is sent to when it fires, and when it resolves where the group sends resolves: a group of the instance's, or `none` for no one, even where the application names a group. Unset, it's the application's own `notify:`; an application that names none notifies no one. A group the instance doesn't have refuses the release (`ALERT_GROUP_NOT_FOUND`).

**summary · string**

What a person reads first, at most 300 characters, shown as you wrote it. Unset, Inframan writes one from the metric and the threshold, such as **api: Error Rate is above 5% for 5m** , or **api: log lines matching |= "panic" are above 0 in 5m**. The alert's description always says the value it fired at and the threshold.

A service has at most 20 alerts, and an application 200 across its services. Alerts are for web and worker services: a job runs to completion and is measured only while it runs.

### Who hears an alert

`notify:` beside an application's `services:` names the application's group: the default group of its alerts, sent each of them that names no group of its own, and nothing else. An alert's own `notify:` names its group, or `none`. A release's outcome reaches people through its pipeline's [notify steps](https://getinframan.online/docs/deploy/pipelines/#notify-people), not through this group. See [Notifications](https://getinframan.online/docs/monitor/notifications/) for the groups themselves.


    version: v1
    application: shop
    notify: shop-oncall
    services:
      api:
        port: 8080
        alerts:
          - name: errors
            metric: error_rate
            above: 5
            notify: payments-oncall   # payments-oncall
          - name: slow
            metric: request_latency_p95
            above: 1000               # shop-oncall, the application's
          - name: noisy
            logs: '|= "retry"'
            above: 100
            notify: none              # no one


### Per environment

An environment's `alerts:` replaces the service's list whole, so a staging environment can alert on less, or nothing:


    services:
      api:
        port: 8080
        alerts:
          - name: high-error-rate
            metric: error_rate
            above: 1
            severity: critical
        environments:
          nonprod:
            service:
              alerts: []              # no alerts on nonprod


## Metrics

A `metric:` is one of these, in the unit its threshold is written in. Request metrics count the requests that reach a web service: at the service's mesh sidecar on a zero-trust infrastructure, and at the ingress gateway otherwise, where calls between your services inside the cluster aren't seen.

Metric| Unit| What it reads| Services
---|---|---|---
`request_volume`| req/s| Requests per second, over 1 minute| Web
`error_rate`| %| The share of requests answered 5xx, over 5 minutes. A window with no requests has no value, so the alert can't fire on an idle service| Web
`request_latency_p50`, `request_latency_p95`, `request_latency_p99`| ms| Response time percentiles, over 5 minutes| Web
`concurrency`| requests| Requests in flight| Web, on Knative (`scaling.type: concurrency`)
`cold_start_p50`, `cold_start_p95`, `cold_start_p99`| s| How long a scaled-to-zero service takes to answer its first request| Web, on Knative
`cpu`| millicores| CPU used by the service's pods, sidecars included, over 5 minutes| Web and worker
`memory`| MB| Working-set memory of the service's pods, sidecars included| Web and worker
`network_rx`, `network_tx`| KB/s| Bytes received and sent, over 5 minutes| Web and worker
`pod_count`| pods| Running pods. Zero pods reads 0, so `below: 1` fires when none runs| Web and worker
`restarts`| restarts/s| Container restarts, over 5 minutes| Web and worker
`disk_read`, `disk_write`| KB/s| Filesystem throughput, over 5 minutes| Web and worker

`status_codes` answers a series for each status class rather than one number, so it isn't an alert's metric: alert on `error_rate`, or write a query.

## Queries

A `query:` is PromQL over the series of the application's namespace, usually the service's own metrics: a service that sets [`metrics:`](https://getinframan.online/docs/deploy/inframan-yaml/#metrics) is scraped every 30 seconds, and its samples carry `inframan_service` and `inframan_version`.

Inframan parses the query as the infrastructure's Prometheus parses it, and holds it to the application:

  * Every series selector is given `namespace="<the application's namespace>"`. Leave the namespace out; a selector that names another namespace, or matches namespaces with `!=`, `=~` or `!~`, is refused.
  * It reads at most a day back: an `offset` and a range together, never more than `24h`, and no `@` modifier, which would pin it to one moment.
  * It answers an instant vector, a number for each series. Wrap a scalar in `vector()`.
  * Experimental functions aren't available.



Inframan writes the comparison: the rule is `(<your query>) > 1000`, so a query can't hide another condition. Each series the query answers is an alert of its own, and fires on its own.


    services:
      worker:
        type: worker
        metrics: {}
        alerts:
          - name: jobs-failing
            query: sum(rate(jobs_failed_total[5m])) / sum(rate(jobs_done_total[5m]))
            above: 0.05
            for: 10m
            severity: critical
          - name: queue-stuck
            query: max by (queue) (time() - job_last_finished_timestamp_seconds)
            above: 900
            summary: A queue has finished no job for 15 minutes


## Log alerts

A log alert counts the lines a service writes that pass its filter, over its window, and fires when the count is above or below its threshold. It counts exactly the lines the [logs view](https://getinframan.online/docs/monitor/logs/) shows for the service: every version of it, every pod, the platform's sidecars left out.


    services:
      api:
        port: 8080
        alerts:
          - name: panics
            logs: '|= "panic" != "recovered"'
            above: 0                  # the first panic fires it
            severity: critical
          - name: server-errors
            logs: '| json | level="error" | status>=500'
            above: 20                 # more than 20 such lines in 10 minutes
            window: 10m
          - name: gone-quiet
            logs: '|= ""'             # every line
            below: 1                  # none in the last hour
            window: 1h
            for: 15m
            severity: info
      worker:
        type: worker
        alerts:
          - name: timeouts
            logs: '|~ "time(d)? ?out"'
            above: 5


A filter is [LogQL](https://grafana.com/docs/loki/latest/query/log_queries/), the part that comes after the stream selector:

  * **Line filters** first, any number: `|= "text"` (lines containing it), `!= "text"` (lines not containing it), `|~ "regex"` and `!~ "regex"`. `|= ""` passes every line. Strings are written in double quotes, where a backslash starts an escape (`"\\d+"`), or in back quotes, taken as written.
  * Then, optionally, **one parser** : `| json`, `| logfmt`, or `| regexp "(?P<level>\\w+) (?P<msg>.*)"` with at least one named capture.
  * Then **label filters** on what the parser read: `| level="error"`, `| level!="debug"`, `=~` and `!~` for a regex, and `==`, `!=`, `>`, `>=`, `<`, `<=` for a number, a duration (`| latency>250ms`) or a size (`| size>20MB`). Each filter takes a `|` of its own.



A line the parser can't read, such as a plain-text line under `| json`, isn't counted. A filter can't hold a stream selector (`{…}`), a function, a range or a comment: Inframan writes the selector of the service's lines and the count around them.


    (sum(count_over_time({namespace="shop", container=~"api(-v[0-9]+)?"} |= "panic" [5m])) or vector(0)) > 0


A service that writes no matching line counts 0, so `below: 1` fires when it writes none. The count can't be below 0: `above: -1` and `below: 0` are refused.

A line stays in the window for the whole window, so a log alert's `for:` defaults to 0, and the alert fires at the first evaluation that counts past the threshold. With `for: 5m` and a 5-minute window a single line would never fire it: give `for:` to an alert on a rate of lines that must last, such as `above: 20` over `10m`, `for: 10m`.

The infrastructure's Loki evaluates log alerts every minute, and sends them to the same AlertManager as Prometheus.

## In the console

A service's **Alerts** tab shows its alerts as the release that serves declared them:

  * each alert's condition in words, such as "Error rate above 5% for 5 minutes" or "Lines matching "panic" above 0 in 5 minutes", its severity, and its own summary where it has one;
  * who hears it: "Notifies `payments-oncall`", or "Notifies no one", and a warning where it names a group the instance no longer has. The tab's header says the application's own group;
  * its state, **OK** , **Pending** or **Firing** , with the value it reads now, read again every 30 seconds while the tab is open;
  * when it last fired and resolved, or that it hasn't fired;
  * **Start investigation** while it fires;
  * **How it is evaluated** : the expression Prometheus or Loki evaluates.



**Add alert** , **Edit** and **Remove** change the alerts the way every edit of a service is made: they're staged with the service's other edits and proposed as one config pull request of `inframan.yaml`, which you review and merge. For an application of published images they're saved as its manifest's next version, which is released. The form offers the metrics the service can be alerted on, each in its unit, a PromQL query, or a log filter, and **Notify** : one of the instance's alert groups, the application's group, or no one.

The change is made in the list the release reads on the application's infrastructure: the environment's own list where the file declares one, else the service's. The rest of the file isn't touched, and an alert added to the file since the release that serves read it is kept. The change is checked by the same rules as a release before a branch is cut, so a metric the service can't be alerted on, a query that doesn't parse or a filter that isn't one is refused in the form, naming what's wrong.

**Alert on this** , on each chart of the service's **Monitoring** tab whose metric the service can be alerted on (not **Status Codes**), opens **Add alert** with that metric chosen and the threshold at the chart's current value.

An infrastructure's **Observability** → **Alerts** lists every service's alerts on it under **Service alerts** , grouped by application and then by service, each as the service's **Alerts** tab shows it, firing ones first, read again every 30 seconds. The page's application and service filter narrows the list, and a service's name opens its **Alerts** tab, where you change them.

## When alerts are applied

A release reads its services' alerts before anything is built, and refuses one that can't be evaluated on the infrastructure, naming the service and the alert:

  * a metric the catalogue doesn't have, one the service's runtime has none of (such as `concurrency` on a Deployment service), or a request metric of a worker;
  * a request metric on an infrastructure that doesn't collect requests;
  * a query that doesn't parse, or reaches past the application's namespace, or further back than a day;
  * a log filter that isn't one, or a `window:` outside 1 minute to 1 hour;
  * both thresholds or neither, a `for:` outside its range, two alerts of one name;
  * a `notify:` naming an alert group the instance doesn't have, on an alert or the application (`ALERT_GROUP_NOT_FOUND`);
  * an infrastructure whose Monitoring stack isn't ready (`MONITORING_NOT_READY`);
  * a log alert on an infrastructure whose Loki doesn't evaluate log alerts yet (`LOG_ALERTS_NOT_READY`): an infrastructure set up before log alerts gets them once Inframan's update to its Monitoring stack has reached it. Its metric alerts aren't held back.



Once the release serves, Inframan applies the application's alerts in the infrastructure's `monitoring` namespace: its metric and query alerts as one Prometheus rule set, its log alerts as one set of Loki rules, one group per service in each, evaluated within a minute or two. A release found unchanged applies them too, so a push that changes only alerts changes nothing else: no service is rebuilt or restarted. A release that removes every alert of a kind removes that set. Deactivating or deleting the application removes both.

The alerts belong to the release that serves them. Moving traffic back to an older revision leaves the newest release's alerts in place.

Each alert carries labels that make it the service's: `namespace`, `inframan_application`, `inframan_service`, `severity` and `inframan_alert: custom`, and `inframan_notify` with the group it's sent to where it's sent to one. They're written over any label of the same name your query's series carry.

## Where an alert goes

Where| What you see
---|---
An infrastructure's **Observability** → **Alerts**|  Every service's alerts by application and service, whatever their state, narrowed by the page's application and service filter, with **Start investigation** while one fires. Only these: the platform's and Kubernetes' default rules aren't listed. See [Alerts](https://getinframan.online/docs/monitor/alerts/)
Its alert group| A message to each of the group's channels when it fires, and when it resolves where the group sends resolves: the alert's own group, else its application's. See [Notifications](https://getinframan.online/docs/monitor/notifications/)
**Start investigation**|  One investigation for the service: the same alert firing on another pod or the next release is the same issue. See [Investigations](https://getinframan.online/docs/monitor/investigations/)
The service's **Alerts** tab| Each alert, its state and value, when it last fired, and **Start investigation**. See [In the console](https://getinframan.online/docs/monitor/custom-alerts/#in-the-console)
An AI assistant| `get_service_alerts`: each alert as its release declared it, the expression Prometheus or Loki evaluates, whether it's inactive, pending or firing, with its value and since when, when it last fired, and the group it's sent to. `list_service_alerts`: the same of every service on an infrastructure, by application and service. `get_application` says how many each service has

**Note**

A chart application has no services, so it has no alerts of this kind.
