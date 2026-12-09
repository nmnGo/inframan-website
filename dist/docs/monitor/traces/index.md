# Traces

Send OpenTelemetry traces to your infrastructure's built-in trace store and follow a request across services.

[Read on the web](https://getinframan.online/docs/monitor/traces/)

Every infrastructure has a trace store, Tempo, and an OpenTelemetry endpoint on every node, ready to receive. Your services send traces with the OpenTelemetry SDK for their language, and you read them in the console as a waterfall of spans.

## Send traces

Add `traces: {}` to the service in [`inframan.yaml`](https://getinframan.online/docs/deploy/inframan-yaml/#traces):


    services:
      api:
        port: 8080
        traces: {}


Each version of the service then gets the standard OpenTelemetry environment variables, which every official SDK reads:

  * `OTEL_SERVICE_NAME`, set to the service's name, which is how the console finds its traces.
  * The endpoint and protocol of the infrastructure's collector: OTLP over HTTP to port 4318 by default.
  * A sampler: every trace on a non-production infrastructure, one in ten on production.
  * The namespace, version and environment, as resource attributes.



Only traces are exported. The variables are set once the monitoring stack is ready.

Field| What it sets
---|---
`sample_ratio`| The share of traces kept, more than 0 and at most 1
`protocol`| `http`, the default, or `grpc`, to port 4317

A variable of the same name that the service sets itself, in `env`, an env group or a secret, wins. To set everything yourself instead, point your SDK at the in-cluster endpoint:

Protocol| Endpoint
---|---
OTLP over HTTP| `http://alloy.monitoring.svc.cluster.local:4318`
OTLP over gRPC| `http://alloy.monitoring.svc.cluster.local:4317`

**Warning**

If you set the service name yourself, set it to the service's name in `inframan.yaml`. Inframan finds a service's traces by matching it, so traces sent under another name won't show up for the service.

Then turn on tracing in your code. Automatic instrumentation covers HTTP servers and clients, database drivers and most popular frameworks:

**Node.js**


    npm install @opentelemetry/api @opentelemetry/auto-instrumentations-node


Start your app with the instrumentation loaded:


    services:
      api:
        start_command: node --require @opentelemetry/auto-instrumentations-node/register dist/server.js


**Python**


    pip install opentelemetry-distro opentelemetry-exporter-otlp
    opentelemetry-bootstrap -a install


Start your app through the instrumentation wrapper:


    services:
      api:
        start_command: opentelemetry-instrument gunicorn app:app --bind 0.0.0.0:8080


**Other languages**

Use your language's OpenTelemetry SDK with an OTLP exporter. The environment variables `traces:` sets are read by every official SDK. See the [OpenTelemetry documentation](https://opentelemetry.io/docs/languages/).

Tracing is opt-in on purpose. Inframan makes no spans itself, and the mesh records none: your code decides what's traced, and nothing is added to your services that you didn't choose.

## Read traces

Open the infrastructure's **Observability** tab and select **Traces**. **Traces** lists recent traces for the selected services. Select one to open its waterfall, under **Trace** :

  * The trace's **Trace ID** , total **Duration** , number of **Spans** and the **Services** it crossed.
  * One bar per span, sized by its duration relative to the whole trace, so the slow step stands out.

[![Observability → Traces: recent traces from services that export OpenTelemetry spans, each with its duration](https://getinframan.online/assets/docs/traces.webp)](https://getinframan.online/assets/docs/traces.webp)Observability → Traces: recent traces from services that export OpenTelemetry spans, each with its duration

A log line with a `trace_id` field opens its trace directly. See [Logs](https://getinframan.online/docs/monitor/logs/#jump-from-a-log-line-to-its-trace).

## How long traces are kept

24 hours on a non-production infrastructure, unless you change it. See [Change retention](https://getinframan.online/docs/monitor/monitoring-stack/#change-retention).

## Traces for an AI assistant

A connected assistant can search a service's recent traces, over up to 7 days, and open any trace by its ID. It gets the spans in order, with their HTTP, RPC, database and exception details, and the spans that failed, which makes it good at finding where a slow or failing request went wrong.
